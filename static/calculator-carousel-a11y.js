(function () {
  "use strict";

  function initializeCalculatorCarouselKeyboardAccess() {
    var navs = document.querySelectorAll("nav.ca-site-nav");

    navs.forEach(function (nav) {
      var carousel = nav.querySelector(".ca-calculator-carousel");
      var track = carousel && carousel.querySelector(".ca-calculator-track");
      var duplicate = track && track.querySelector('.ca-calculator-group[data-tool-set="duplicate"]');

      if (!carousel || !track || !duplicate) return;

      nav.addEventListener("focusin", function () {
        // Freeze and reset the moving track before keyboard focus reaches its links.
        // The duplicate group is decorative and already aria-hidden in the source markup.
        duplicate.hidden = true;
        track.style.animation = "none";
        track.style.transform = "none";
        carousel.scrollLeft = 0;
      });

      nav.addEventListener("focusout", function (event) {
        if (event.relatedTarget && nav.contains(event.relatedTarget)) return;

        duplicate.hidden = false;
        track.style.animation = "";
        track.style.transform = "";
        carousel.scrollLeft = 0;
      });
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initializeCalculatorCarouselKeyboardAccess);
  } else {
    initializeCalculatorCarouselKeyboardAccess();
  }
})();
