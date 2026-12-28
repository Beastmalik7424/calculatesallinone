"""Inject progressive client-side search into the generated calculator directory page.

This runs after the normal page generator and never changes routes, calculator UI,
or source-owned calculator markup.
"""
from pathlib import Path


TABLE_MARKER = (
    '<div class="mt-4 overflow-x-auto"><table class="w-full border-collapse text-sm">'
    '<caption class="mb-2 text-left font-semibold text-stone-900 dark:text-stone-100">'
    'All free calculators on CalculatesAll</caption>'
)

SEARCH_PANEL = (
    '<div class="mt-4 max-w-xl">'
    '<label class="block text-sm font-medium text-stone-800 dark:text-stone-200 mb-1" '
    'for="calculator-directory-search">Search calculators</label>'
    '<input id="calculator-directory-search" type="search" '
    'aria-controls="calculator-directory-results" '
    'aria-describedby="calculator-directory-search-status" '
    'class="w-full rounded-lg border border-stone-400 dark:border-stone-400 bg-white dark:bg-stone-900 '
    'px-3 py-3 text-base min-h-[44px] focus-visible:outline focus-visible:outline-2 '
    'focus-visible:outline-offset-2 focus-visible:outline-sky-800" '
    'placeholder="Search by calculator, category or task" autocomplete="off">'
    '<p id="calculator-directory-search-status" '
    'class="mt-2 text-sm text-stone-700 dark:text-stone-300" role="status" aria-live="polite">'
    '19 calculators available.</p></div>'
)


def inject_directory_search(output_root):
    page = Path(output_root) / "free-online-calculators" / "index.html"
    if not page.is_file():
        raise SystemExit("Generated calculator directory page is missing")

    content = page.read_text(encoding="utf-8")
    script_tag = '<script src="/assets/calculator-directory-search.js" defer></script>'
    if 'id="calculator-directory-search"' in content:
        if script_tag in content and 'id="calculator-directory-results"' in content:
            return
        raise SystemExit("Calculator directory search markup is partially present")

    if content.count(TABLE_MARKER) != 1:
        raise SystemExit("Expected exactly one calculator directory table marker")

    replacement = (
        SEARCH_PANEL
        + '<div class="mt-4 overflow-x-auto"><table id="calculator-directory-table" '
        'class="w-full border-collapse text-sm">'
        '<caption class="mb-2 text-left font-semibold text-stone-900 dark:text-stone-100">'
        'All free calculators on CalculatesAll</caption>'
    )
    content = content.replace(TABLE_MARKER, replacement, 1)

    table_start = content.index('<table id="calculator-directory-table"')
    tbody_start = content.find("<tbody>", table_start)
    if tbody_start < 0:
        raise SystemExit("Calculator directory table has no tbody")
    content = content[:tbody_start] + '<tbody id="calculator-directory-results">' + content[tbody_start + len("<tbody>"):]

    if content.count("</body>") != 1:
        raise SystemExit("Expected exactly one closing body tag")
    content = content.replace("</body>", script_tag + "\n</body>", 1)
    page.write_text(content, encoding="utf-8")
