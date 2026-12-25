import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
CSS = (ROOT / "static" / "site.css").read_text(encoding="utf-8")
JS = (ROOT / "static" / "app.js").read_text(encoding="utf-8")
BUILD = (ROOT / "build.py").read_text(encoding="utf-8")


def rule_body(selector):
    match = re.search(re.escape(selector) + r"\{([^}]*)\}", CSS)
    return match.group(1) if match else ""


class ZakatResultLayoutUnitTests(unittest.TestCase):
    def test_formatter_emits_head_and_grid_classes(self):
        self.assertIn("zakat-card-head", JS)
        self.assertIn("zakat-card-grid", JS)

    def test_card_head_rule_exists(self):
        self.assertTrue(rule_body(".zakat-card-head"))

    def test_card_head_is_bold_and_large(self):
        body = rule_body(".zakat-card-head")
        self.assertIn("font-weight:700", body)
        self.assertRegex(body, r"font-size:(1\.[5-9]|[2-9])")

    def test_card_grid_rule_exists(self):
        self.assertTrue(rule_body(".zakat-card-grid"))

    def test_result_panel_is_not_hidden_by_css(self):
        self.assertNotIn("display:none", rule_body("#zakat-result{"))


class ZakatResultLayoutIntegrationTests(unittest.TestCase):
    def test_result_panel_follows_calculate_button_in_build(self):
        self.assertLess(BUILD.index('id="zakat-submit"') if 'id="zakat-submit"' in BUILD else BUILD.index("zakat-submit"),
                        BUILD.index('result("zakat-result"'))


if __name__ == "__main__":
    unittest.main()
