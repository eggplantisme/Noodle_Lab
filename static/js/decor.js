(function () {
  function setHeaderHeight() {
    var header = document.querySelector(".site-header");
    if (header) {
      document.documentElement.style.setProperty("--header-h", header.offsetHeight + "px");
    }
  }

  function positionBrand() {
    var opening = document.querySelector(".page-bg__bowl-rim__opening");
    var brand = document.querySelector(".page-bg__bowl-brand-img");
    var decor = document.querySelector(".page-bg-decor");
    var bowl = document.querySelector(".page-bg__bowl");
    if (!opening || !brand || !decor || !bowl) {
      return;
    }

    var openingRect = opening.getBoundingClientRect();
    var decorRect = decor.getBoundingClientRect();
    var bowlRect = bowl.getBoundingClientRect();
    var brandHeight = brand.offsetHeight || 20;
    var desiredTop = openingRect.top - decorRect.top - brandHeight - 4;
    var minTop = bowlRect.top - decorRect.top + 2;
    var maxTop = bowlRect.bottom - decorRect.top - brandHeight - 2;

    brand.style.left = openingRect.left - decorRect.left + openingRect.width / 2 + "px";
    brand.style.top = Math.min(Math.max(desiredTop, minTop), maxTop) + "px";
    brand.style.transform = "translateX(-50%)";
  }

  function init() {
    setHeaderHeight();
    positionBrand();

    var brand = document.querySelector(".page-bg__bowl-brand-img");
    if (brand && !brand.complete) {
      brand.addEventListener("load", positionBrand);
    }

    window.addEventListener("resize", function () {
      setHeaderHeight();
      positionBrand();
    });

    var bowl = document.querySelector(".page-bg__bowl");
    if (bowl && window.ResizeObserver) {
      var observer = new ResizeObserver(positionBrand);
      observer.observe(bowl);
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
