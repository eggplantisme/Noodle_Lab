(function () {
  var EASE = "transform 0.55s cubic-bezier(0.22, 1, 0.36, 1)";
  var frozen = false;
  var active = null;
  var snapshot = [];
  var restoreTimer = 0;

  function prefersReducedMotion() {
    return window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  }

  function rotationDeg(transform) {
    if (!transform || transform === "none") {
      return 0;
    }
    var m = new DOMMatrix(transform);
    return Math.atan2(m.b, m.a) * (180 / Math.PI);
  }

  function scaleOf(transform) {
    if (!transform || transform === "none") {
      return 1;
    }
    var m = new DOMMatrix(transform);
    return Math.hypot(m.a, m.b);
  }

  function animationTimes(el) {
    if (!el.getAnimations) {
      return [];
    }
    return el.getAnimations().map(function (anim) {
      return { name: anim.animationName, time: anim.currentTime };
    });
  }

  function freezeElement(el) {
    var times = animationTimes(el);
    var computed = getComputedStyle(el);
    var transform = computed.transform;
    var offsetDistance = computed.offsetDistance;

    if (el.getAnimations) {
      el.getAnimations().forEach(function (anim) {
        try {
          anim.pause();
          if (anim.commitStyles) {
            anim.commitStyles();
          }
        } catch (err) {}
      });
    }

    el.style.animation = "none";
    el.style.transform = transform;
    if (offsetDistance && offsetDistance !== "auto") {
      el.style.offsetDistance = offsetDistance;
    }

    if (el.getAnimations) {
      el.getAnimations().forEach(function (anim) {
        try {
          anim.cancel();
        } catch (err) {}
      });
    }

    return {
      times: times,
      transform: el.style.transform || transform,
      offsetDistance: el.style.offsetDistance || offsetDistance,
    };
  }

  function restoreElement(el, record) {
    el.style.transition = "none";
    el.style.removeProperty("transform");
    el.style.removeProperty("offset-distance");
    el.style.removeProperty("animation");

    if (!el.getAnimations || !record || !record.times) {
      return;
    }

    el.getAnimations().forEach(function (anim) {
      var saved = record.times.find(function (item) {
        return item.name === anim.animationName;
      });
      if (saved && saved.time != null) {
        anim.currentTime = saved.time;
      }
    });
  }

  function freezeAll(bowls) {
    if (frozen) {
      return;
    }
    frozen = true;
    snapshot = bowls.map(function (bowl) {
      var img = bowl.querySelector("img");
      var bowlState = freezeElement(bowl);
      var imgState = freezeElement(img);
      return {
        bowl: bowl,
        img: img,
        bowlState: bowlState,
        imgState: imgState,
        bowlScale: scaleOf(bowlState.transform),
        imgDeg: rotationDeg(imgState.transform),
      };
    });
  }

  function findSnap(bowl) {
    return snapshot.find(function (item) {
      return item.bowl === bowl;
    });
  }

  function settle(bowl) {
    var snap = findSnap(bowl);
    if (!snap) {
      return;
    }

    bowlsClass(bowl, true);

    snap.img.style.transition = "none";
    snap.img.style.transform = "rotate(" + snap.imgDeg + "deg)";
    snap.bowl.style.transition = "none";
    snap.bowl.style.transform = "scale(" + snap.bowlScale + ")";
    snap.img.offsetWidth;

    snap.img.style.transition = EASE;
    snap.bowl.style.transition = EASE;
    snap.img.style.transform = "rotate(0deg)";
    snap.bowl.style.transform = "scale(1)";
  }

  function unsettle(bowl) {
    var snap = findSnap(bowl);
    if (!snap) {
      return;
    }
    bowlsClass(bowl, false);
    snap.img.style.transition = EASE;
    snap.bowl.style.transition = EASE;
    snap.img.style.transform = "rotate(" + snap.imgDeg + "deg)";
    snap.bowl.style.transform = "scale(" + snap.bowlScale + ")";
  }

  function bowlsClass(bowl, on) {
    bowl.classList.toggle("is-hovered", on);
  }

  function restoreAll() {
    if (!frozen) {
      return;
    }
    window.clearTimeout(restoreTimer);

    snapshot.forEach(function (snap) {
      unsettle(snap.bowl);
    });

    restoreTimer = window.setTimeout(function () {
      snapshot.forEach(function (snap) {
        restoreElement(snap.img, snap.imgState);
        restoreElement(snap.bowl, snap.bowlState);
        bowlsClass(snap.bowl, false);
      });
      snapshot = [];
      frozen = false;
      active = null;
    }, 560);
  }

  function init() {
    var stage = document.querySelector(".hero__orbit-stage");
    if (!stage || prefersReducedMotion()) {
      return;
    }

    var bowls = Array.prototype.slice.call(stage.querySelectorAll(".hero-bowl"));
    if (!bowls.length) {
      return;
    }

    bowls.forEach(function (bowl) {
      bowl.addEventListener("pointerenter", function () {
        window.clearTimeout(restoreTimer);
        freezeAll(bowls);
        if (active && active !== bowl) {
          unsettle(active);
        }
        active = bowl;
        settle(bowl);
      });
    });

    stage.addEventListener("pointerleave", function () {
      restoreAll();
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
