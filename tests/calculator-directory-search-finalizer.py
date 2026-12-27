import sys
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from calculator_directory_search_finalize import inject_directory_search


SCRIPT = '<script src="/assets/calculator-directory-search.js" defer></script>'
SEARCH_ID = 'id="calculator-directory-search"'
RESULTS_ID = 'id="calculator-directory-results"'


def make_page(root, content):
    page = Path(root) / "free-online-calculators" / "index.html"
    page.parent.mkdir(parents=True, exist_ok=True)
    page.write_text(content, encoding="utf-8")
    return page


with TemporaryDirectory() as tmp:
    source = (
        '<!doctype html><html><body>'
        '<div class="mt-4 overflow-x-auto"><table class="w-full border-collapse text-sm">'
        '<caption class="mb-2 text-left font-semibold text-stone-900 dark:text-stone-100">'
        'All free calculators on CalculatesAll</caption>'
        '<tbody><tr><td>Example</td></tr></tbody></table></div>'
        '</body></html>'
    )
    page = make_page(tmp, source)
    inject_directory_search(tmp)
    generated = page.read_text(encoding="utf-8")

    assert generated.count(SEARCH_ID) == 1
    assert generated.count(RESULTS_ID) == 1
    assert generated.count(SCRIPT) == 1
    assert '<tbody id="calculator-directory-results">' in generated

    inject_directory_search(tmp)
    assert page.read_text(encoding="utf-8") == generated, "finalizer must be idempotent"

with TemporaryDirectory() as tmp:
    page = make_page(tmp, "<html><body><p>No directory table</p></body></html>")
    original = page.read_text(encoding="utf-8")
    try:
        inject_directory_search(tmp)
    except SystemExit:
        pass
    else:
        raise AssertionError("finalizer must fail closed when the expected table is missing")
    assert page.read_text(encoding="utf-8") == original, "failed injection must not alter the generated page"

print("PASS: calculator directory finalizer injects once, is idempotent, and fails closed")
