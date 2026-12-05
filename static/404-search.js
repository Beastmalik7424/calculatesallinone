(function () {
  "use strict";

  var input = document.getElementById("calculator-search");
  var results = document.getElementById("calculator-search-results");
  var status = document.getElementById("calculator-search-status");
  if (!input || !results || !status) return;

  var items = Array.prototype.slice.call(results.querySelectorAll("[data-calculator-item]"));

  function filterCalculators() {
    var query = input.value.trim().toLowerCase();
    var visible = 0;

    items.forEach(function (item) {
      var haystack = (item.getAttribute("data-search") || item.textContent).toLowerCase();
      var match = !query || haystack.indexOf(query) !== -1;
      item.hidden = !match;
      if (match) visible += 1;
    });

    status.textContent = query
      ? (visible === 1 ? "1 matching calculator" : visible + " matching calculators")
      : items.length + " calculators available";

    if (query && visible === 0) {
      status.textContent = "No matching calculators. Try another search or browse the categories below.";
    }
  }

  input.addEventListener("input", filterCalculators);
})();
