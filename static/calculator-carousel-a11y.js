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

      // The repeated copy exists only to make the visual marquee loop seamlessly.
      // It must never create duplicate keyboard or screen-reader stops.
      duplicate.inert = true;
      duplicate.setAttribute("aria-hidden", "true");

      nav.addEventListener("focusin", function (event) {
        if (!keyboardMode) {
          keyboardMode = true;

          // Freeze and reset the moving track once, before keyboard focus reaches its links.
          track.style.animation = "none";
          track.style.transform = "none";
          carousel.scrollLeft = 0;
        }

        // Reveal each horizontally clipped shortcut as keyboard focus advances.
        var focusedLink = event.target && event.target.closest
          ? event.target.closest('.ca-calculator-group[data-tool-set="primary"] a[href]')
          : null;
        if (focusedLink && carousel.contains(focusedLink)) {
          focusedLink.scrollIntoView({ block: "nearest", inline: "nearest" });
        }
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
