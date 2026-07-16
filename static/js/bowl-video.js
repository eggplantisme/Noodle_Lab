(function () {
  function needsBlackKnockout(video) {
    var ua = navigator.userAgent || "";
    var isIOS =
      /iPhone|iPad|iPod/i.test(ua) ||
      (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
    var isAndroid = /Android/i.test(ua);
    var webm =
      video.canPlayType('video/webm; codecs="vp9"') ||
      video.canPlayType('video/webm; codecs="vp8"') ||
      video.canPlayType("video/webm");

    /* Safari / iOS Chrome (WebKit): no reliable WebM alpha */
    if (isIOS || /^((?!chrome|android).)*safari/i.test(ua)) {
      return true;
    }
    /* Many Android browsers play WebM but ignore alpha */
    if (isAndroid) {
      return true;
    }
    /* Desktop Safari etc. that claim no WebM */
    if (!webm) {
      return true;
    }
    return false;
  }

  function init() {
    document.querySelectorAll(".hero__bowl-video").forEach(function (video) {
      if (needsBlackKnockout(video)) {
        video.classList.add("hero__bowl-video--knockout");
      }
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
