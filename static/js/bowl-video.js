(function () {
  function isAppleMobile() {
    var ua = navigator.userAgent || "";
    return (
      /iPhone|iPad|iPod/i.test(ua) ||
      (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1)
    );
  }

  function isAndroid() {
    return /Android/i.test(navigator.userAgent || "");
  }

  function prefersMov(video) {
    /* Safari / iOS: use HEVC alpha MOV, skip WebM */
    if (isAppleMobile()) {
      return true;
    }
    var safari = /^((?!chrome|android).)*safari/i.test(navigator.userAgent || "");
    if (safari) {
      return true;
    }
    var hevc =
      video.canPlayType('video/mp4; codecs="hvc1"') ||
      video.canPlayType("video/quicktime");
    var webm =
      video.canPlayType('video/webm; codecs="vp9"') ||
      video.canPlayType("video/webm");
    /* Prefer MOV when WebM is unavailable but HEVC is available */
    return !webm && !!hevc;
  }

  function needsBlackKnockout(video) {
    var src = video.currentSrc || "";
    /* MOV with alpha should be fine on Safari — no CSS knockout */
    if (/\.mov($|\?)/i.test(src)) {
      return false;
    }
    /* WebM alpha is unreliable on Android */
    if (isAndroid() && /\.webm($|\?)/i.test(src)) {
      return true;
    }
    return false;
  }

  function pickSources(video) {
    var sources = Array.prototype.slice.call(video.querySelectorAll("source"));
    if (!sources.length) {
      return;
    }

    if (prefersMov(video)) {
      sources.forEach(function (source) {
        var type = (source.getAttribute("type") || "").toLowerCase();
        var src = source.getAttribute("src") || "";
        if (type.indexOf("webm") !== -1 || /\.webm($|\?)/i.test(src)) {
          source.remove();
        }
      });
    }

    video.load();
  }

  function applyKnockout(video) {
    if (needsBlackKnockout(video)) {
      video.classList.add("hero__bowl-video--knockout");
    } else {
      video.classList.remove("hero__bowl-video--knockout");
    }
  }

  function initVideo(video) {
    pickSources(video);

    var onReady = function () {
      applyKnockout(video);
      var playPromise = video.play();
      if (playPromise && typeof playPromise.catch === "function") {
        playPromise.catch(function () {});
      }
    };

    if (video.readyState >= 2) {
      onReady();
    } else {
      video.addEventListener("loadeddata", onReady, { once: true });
    }
  }

  function init() {
    document.querySelectorAll(".hero__bowl-video").forEach(initVideo);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
