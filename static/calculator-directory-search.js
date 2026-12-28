(function () {
  "use strict";

  var input = document.getElementById("calculator-directory-search");
  var status = document.getElementById("calculator-directory-search-status");
  var results = document.getElementById("calculator-directory-results");

  if (!input || !status || !results) return;

  var rows = Array.prototype.slice.call(results.querySelectorAll("tr"));

  function updateResults() {
    var query = input.value.trim().toLocaleLowerCase();
    var visibleCount = 0;

    rows.forEach(function (row) {
      var matches = !query || row.textContent.toLocaleLowerCase().indexOf(query) !== -1;
      row.hidden = !matches;
      if (matches) visibleCount += 1;
    });

    if (visibleCount === 0) {
      status.textContent = "No calculators match your search.";
      return;
    }

    status.textContent = visibleCount + " calculator" + (visibleCount === 1 ? "" : "s") + " available.";
  }

  input.addEventListener("input", updateResults);
  updateResults();
})();
