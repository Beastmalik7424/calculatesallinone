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

      nav.addEventListener("focusin", function (event) {
        if (!keyboardMode) {
          keyboardMode = true;
          duplicate.hidden = true;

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

      nav.addEventListener("focusout", function () {
        // Some browsers report a null relatedTarget while moving between controls.
        // Defer the boundary check until the next focus target is established.
        window.setTimeout(function () {
          if (!keyboardMode || nav.contains(document.activeElement)) return;

          keyboardMode = false;
          duplicate.hidden = false;
          track.style.animation = "";
          track.style.transform = "";
          carousel.scrollLeft = 0;
        }, 0);
      });
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initializeCalculatorCarouselKeyboardAccess);
  } else {
    initializeCalculatorCarouselKeyboardAccess();
  }
})();
