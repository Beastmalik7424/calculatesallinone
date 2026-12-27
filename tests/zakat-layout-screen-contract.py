import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
CSS = (ROOT / "static" / "site.css").read_text(encoding="utf-8")
FIX_CSS = (ROOT / "static" / "zakat-ticker-fix.css").read_text(encoding="utf-8")
CAROUSEL_JS = (ROOT / "static" / "calculator-carousel-a11y.js").read_text(encoding="utf-8")
BUILD = (ROOT / "build.py").read_text(encoding="utf-8")
TRACK = "body:has(#main .ca-tool-zakat-calculator) .ca-calculator-track"
LINK = "body:has(#main .ca-tool-zakat-calculator) .ca-calculator-link"


def base_rules(selector):
    # Keep only normal rules. Reduced-motion overrides use !important and are intentionally kept.
    bodies = [m.group(1) for m in re.finditer(re.escape(selector) + r"\{([^}]*)\}", CSS)]
    return [b for b in bodies if "!important" not in b]


class ZakatTickerCssTests(unittest.TestCase):
    def test_track_base_rule_is_not_frozen(self):
        rules = base_rules(TRACK)
        self.assertEqual(len(rules), 1)
        self.assertNotIn("animation:none", rules[0])

    def test_link_base_rule_shows_text(self):
        rules = base_rules(LINK)
        self.assertEqual(len(rules), 1)
        self.assertNotIn("font-size:0", rules[0])

    def test_keyboard_focus_stops_zakat_shortcut_motion(self):
        self.assertRegex(
            FIX_CSS,
            r"\.ca-calculator-carousel:focus-within \.ca-calculator-track\{[^}]*animation:none!important"
        )

    def test_narrow_phone_ticker_is_stationary_without_reordering_links(self):
        self.assertIn("@media(max-width:600px)", FIX_CSS)
        self.assertRegex(
            FIX_CSS,
            r"@media\(max-width:600px\)\{[^}]*\.ca-calculator-track\{animation:none!important"
        )
        self.assertNotIn("order:-1", FIX_CSS)

    def test_narrow_phone_scrolls_current_zakat_shortcut_into_view(self):
        self.assertIn('#main .ca-tool-zakat-calculator', CAROUSEL_JS)
        self.assertIn('window.matchMedia("(max-width: 600px)")', CAROUSEL_JS)
        self.assertIn('a[aria-current="page"]', CAROUSEL_JS)
        self.assertIn('carousel.scrollLeft = Math.max(0, carousel.scrollLeft + activeBounds.left - carouselBounds.left);', CAROUSEL_JS)


class ZakatTickerBuildTests(unittest.TestCase):
    def test_extra_zakat_chips_are_removed_from_build(self):
        self.assertNotIn('class="zakat-ticker"', BUILD)

    def test_fix_css_is_linked_only_on_zakat_page(self):
        self.assertIn("zakat-ticker-fix.css", BUILD)
        self.assertIn("path == '/zakat-calculator/'", BUILD)

    def test_result_is_built_right_after_calculate_button(self):
        self.assertLess(BUILD.index('id="zakat-submit"'), BUILD.index('result("zakat-result"'))


if __name__ == "__main__":
    unittest.main()
