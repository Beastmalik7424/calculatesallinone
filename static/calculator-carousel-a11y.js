(function () {
  "use strict";

  function initializeCalculatorCarouselKeyboardAccess() {
    var navs = document.querySelectorAll("nav.ca-site-nav");

    navs.forEach(function (nav) {
      var carousel = nav.querySelector(".ca-calculator-carousel");
      var track = carousel && carousel.querySelector(".ca-calculator-track");
      var duplicate = track && track.querySelector('.ca-calculator-group[data-tool-set="duplicate"]');

      if (!carousel || !track || !duplicate) return;

      // The duplicated marquee group is visual-only. Keep its links out of the
      // accessibility tree and sequential keyboard navigation at all times.
      duplicate.setAttribute("aria-hidden", "true");
      duplicate.inert = true;

      var keyboardMode = false;

      nav.addEventListener("focusin", function () {
        if (keyboardMode) return;
        keyboardMode = true;

        // Freeze and reset the moving track once, before keyboard focus reaches its links.
        // Do not reset scrollLeft on every focusin: that would prevent Tab from revealing
        // later links inside the horizontally scrollable carousel.
        duplicate.hidden = true;
        track.style.animation = "none";
        track.style.transform = "none";
        carousel.scrollLeft = 0;
      });

      nav.addEventListener("focusout", function (event) {
        if (event.relatedTarget && nav.contains(event.relatedTarget)) return;
        if (!keyboardMode) return;

        keyboardMode = false;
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
