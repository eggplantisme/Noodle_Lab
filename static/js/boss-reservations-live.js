(function () {
  var root = document.getElementById("reservations-live");
  if (!root) return;

  var feedUrl = root.getAttribute("data-feed-url");
  var pendingUrl = root.getAttribute("data-pending-url") || "";
  var csrf = root.getAttribute("data-csrf") || "";
  var tbody = root.querySelector("[data-live-body]");
  var toasts = root.querySelector("[data-live-toasts]");
  var liveLabel = root.querySelector("[data-live-label]");
  var pendingCountEl = root.querySelector("[data-pending-count]");
  var enableBtn = root.querySelector("[data-enable-alerts]");
  var baseTitle = document.title;

  var knownPendingIds = null;
  var lastSnapshot = "";
  var audioCtx = null;
  var pollTimer = null;

  function intervalMs() {
    return document.hidden ? 8000 : 4000;
  }

  function unlockAudio() {
    try {
      var Ctx = window.AudioContext || window.webkitAudioContext;
      if (!Ctx) return;
      if (!audioCtx) audioCtx = new Ctx();
      if (audioCtx.state === "suspended") audioCtx.resume();
    } catch (err) {}
  }

  function beep() {
    unlockAudio();
    if (!audioCtx) return;
    var now = audioCtx.currentTime;
    [0, 0.22].forEach(function (offset, i) {
      var osc = audioCtx.createOscillator();
      var gain = audioCtx.createGain();
      osc.type = "sine";
      osc.frequency.value = i === 0 ? 880 : 1174;
      gain.gain.setValueAtTime(0.0001, now + offset);
      gain.gain.exponentialRampToValueAtTime(0.18, now + offset + 0.02);
      gain.gain.exponentialRampToValueAtTime(0.0001, now + offset + 0.18);
      osc.connect(gain);
      gain.connect(audioCtx.destination);
      osc.start(now + offset);
      osc.stop(now + offset + 0.2);
    });
  }

  function notifyDesktop(item) {
    if (!("Notification" in window) || Notification.permission !== "granted") return;
    var guests = item.guests === 1 ? "1 guest" : item.guests + " guests";
    try {
      new Notification("QinChuan · New reservation", {
        body: item.name + " · " + item.date + " " + item.time + " · " + guests,
        tag: "qinchuan-res-" + item.id,
        requireInteraction: true,
      });
    } catch (err) {}
  }

  function showToast(item) {
    if (!toasts) return;
    var toast = document.createElement("div");
    toast.className = "boss-live-toast";
    var title = document.createElement("strong");
    title.textContent = "New reservation";
    var detail = document.createElement("span");
    detail.textContent =
      item.name +
      " · " +
      item.date +
      " " +
      item.time +
      " · " +
      item.guests +
      " guest" +
      (item.guests === 1 ? "" : "s") +
      " · " +
      item.tel;
    toast.appendChild(title);
    toast.appendChild(detail);
    if (pendingUrl) {
      var link = document.createElement("a");
      link.href = pendingUrl;
      link.textContent = "Open pending";
      toast.appendChild(link);
    }
    toasts.prepend(toast);
    window.setTimeout(function () {
      toast.classList.add("is-leaving");
      window.setTimeout(function () {
        toast.remove();
      }, 280);
    }, 12000);
  }

  function badgeClass(status) {
    if (status === "pending") return "badge badge--pending";
    if (status === "confirmed") return "badge badge--confirmed";
    if (status === "seated") return "badge badge--seated";
    if (status === "expired") return "badge badge--expired";
    return "badge badge--cancelled";
  }

  function addCell(tr, text, className) {
    var td = document.createElement("td");
    if (className) td.className = className;
    td.textContent = text;
    tr.appendChild(td);
    return td;
  }

  function hiddenCsrf() {
    var input = document.createElement("input");
    input.type = "hidden";
    input.name = "csrfmiddlewaretoken";
    input.value = csrf;
    return input;
  }

  function actionForm(url, label, extraClass) {
    var form = document.createElement("form");
    form.method = "post";
    form.action = url;
    form.style.display = "inline";
    if (extraClass) form.style.marginLeft = "0.25rem";
    form.appendChild(hiddenCsrf());
    var btn = document.createElement("button");
    btn.type = "submit";
    btn.className = extraClass || "btn btn--primary";
    btn.style.padding = "0.35rem 0.65rem";
    btn.style.fontSize = "0.75rem";
    btn.textContent = label;
    form.appendChild(btn);
    return form;
  }

  function renderRow(item, isNew) {
    var tr = document.createElement("tr");
    tr.setAttribute("data-row-id", item.id);
    if (isNew) tr.className = "is-new-reservation";

    var statusTd = document.createElement("td");
    var badge = document.createElement("span");
    badge.className = badgeClass(item.status);
    badge.textContent = item.status_label;
    statusTd.appendChild(badge);
    tr.appendChild(statusTd);

    addCell(tr, item.date + " " + item.time, "mono");
    addCell(tr, item.name);
    addCell(tr, item.tel, "mono");
    addCell(tr, String(item.guests));
    addCell(tr, item.created_at, "mono");

    var actions = document.createElement("td");
    if (item.status === "pending") {
      actions.appendChild(actionForm(item.confirm_url, "Confirm"));
      var decline = actionForm(
        item.decline_url,
        "Decline",
        "btn btn--ghost"
      );
      decline.querySelector("button").style.color = "var(--danger)";
      decline.querySelector("button").style.borderColor = "rgba(232,90,90,0.35)";
      actions.appendChild(decline);
    } else {
      var dash = document.createElement("span");
      dash.style.color = "var(--ink-muted)";
      dash.style.fontSize = "0.8rem";
      dash.textContent = "—";
      actions.appendChild(dash);
    }
    tr.appendChild(actions);
    return tr;
  }

  function snapshotOf(items) {
    return items
      .map(function (item) {
        return item.id + ":" + item.status;
      })
      .join("|");
  }

  function renderTable(items, newIds) {
    if (!tbody) return;
    tbody.replaceChildren();
    if (!items.length) {
      var empty = document.createElement("tr");
      var td = document.createElement("td");
      td.colSpan = 7;
      td.style.color = "var(--ink-muted)";
      td.textContent = "No reservations match this filter.";
      empty.appendChild(td);
      tbody.appendChild(empty);
      return;
    }
    items.forEach(function (item) {
      tbody.appendChild(renderRow(item, newIds && newIds[item.id]));
    });
  }

  function updateTitle(pendingCount) {
    document.title = pendingCount
      ? "(" + pendingCount + ") " + baseTitle
      : baseTitle;
  }

  function updateEnableButton() {
    if (!enableBtn) return;
    var notifyOk = !("Notification" in window) || Notification.permission === "granted";
    var audioOk = audioCtx && audioCtx.state === "running";
    if (notifyOk && audioOk) {
      enableBtn.textContent = "Alerts on";
      enableBtn.disabled = true;
    } else if ("Notification" in window && Notification.permission === "denied") {
      enableBtn.textContent = "Desktop alerts blocked — click for sound";
      enableBtn.disabled = false;
    } else {
      enableBtn.disabled = false;
    }
  }

  function alertNew(item) {
    beep();
    notifyDesktop(item);
    showToast(item);
  }

  function applyFeed(data, newcomers) {
    if (pendingCountEl) {
      pendingCountEl.textContent =
        data.pending_count === 1
          ? "1 pending"
          : data.pending_count + " pending";
    }
    updateTitle(data.pending_count);
    var snap = snapshotOf(data.items || []);
    var newIds = {};
    newcomers.forEach(function (item) {
      newIds[item.id] = true;
    });
    var busy = tbody && tbody.contains(document.activeElement);
    if (snap !== lastSnapshot && (!busy || newcomers.length)) {
      renderTable(data.items || [], newIds);
      lastSnapshot = snap;
    }
    if (liveLabel) liveLabel.textContent = "Live";
    root.classList.toggle("is-live-error", false);
  }

  function poll() {
    window.clearTimeout(pollTimer);
    fetch(feedUrl, {
      credentials: "same-origin",
      headers: { Accept: "application/json", "X-Requested-With": "XMLHttpRequest" },
      cache: "no-store",
    })
      .then(function (res) {
        var type = res.headers.get("content-type") || "";
        if (!res.ok || type.indexOf("application/json") === -1) {
          throw new Error("auth");
        }
        return res.json();
      })
      .then(function (data) {
        var pending = data.pending || [];
        var newcomers = [];
        if (knownPendingIds === null) {
          knownPendingIds = {};
          pending.forEach(function (item) {
            knownPendingIds[item.id] = true;
          });
        } else {
          pending.forEach(function (item) {
            if (!knownPendingIds[item.id]) {
              knownPendingIds[item.id] = true;
              newcomers.push(item);
            }
          });
        }
        newcomers.forEach(alertNew);
        applyFeed(data, newcomers);
      })
      .catch(function () {
        if (liveLabel) liveLabel.textContent = "Reconnecting…";
        root.classList.toggle("is-live-error", true);
      })
      .finally(function () {
        pollTimer = window.setTimeout(poll, intervalMs());
      });
  }

  if (enableBtn) {
    enableBtn.addEventListener("click", function () {
      unlockAudio();
      beep();
      if ("Notification" in window && Notification.permission === "default") {
        Notification.requestPermission().then(updateEnableButton);
      } else {
        updateEnableButton();
      }
    });
  }

  document.addEventListener("click", unlockAudio, { once: true });
  document.addEventListener("visibilitychange", function () {
    if (!document.hidden) poll();
  });

  updateEnableButton();
  poll();
})();
