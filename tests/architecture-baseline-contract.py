#!/usr/bin/env python3
"""Unit and integration guards for the approved pre-refactor route/build baseline."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASELINE = ROOT / "docs" / "architecture" / "baseline" / "routes.json"


def parse_routes_text(content, *, trailing_slash=True):
    routes = [line.strip() for line in content.splitlines() if line.strip()]
    if len(routes) != len(set(routes)):
        raise ValueError("duplicate route")
    for route in routes:
        if not route.startswith("/") or route.startswith("//") or "?" in route or "#" in route:
            raise ValueError("invalid route: " + route)
        if trailing_slash and route != "/" and not route.endswith("/"):
            raise ValueError("route must end with slash: " + route)
        if not trailing_slash and route.endswith("/"):
            raise ValueError("exception route must not end with slash: " + route)
    return routes


def validate_route_groups(indexable, noindex, no_slash):
    if set(indexable) & set(noindex):
        raise ValueError("indexable and noindex routes overlap")
    if len(no_slash) != len(set(no_slash)):
        raise ValueError("duplicate no-slash exception")
    canonical_paths = set(indexable) | set(noindex)
    for route in no_slash:
        if route + "/" not in canonical_paths:
            raise ValueError("no-slash exception has no canonical route: " + route)


def validate_indexable_snapshot(indexable, expected):
    """Compare generated routes without depending on their output order."""
    if len(indexable) != len(set(indexable)):
        raise ValueError("generated indexable manifest contains duplicate routes")
    if sorted(indexable) != expected:
        raise ValueError("generated indexable routes differ from approved snapshot")


class RouteManifestUnitTests(unittest.TestCase):
    def test_indexable_snapshot_ignores_output_order(self):
        validate_indexable_snapshot(["/z/", "/a/"], ["/a/", "/z/"])

    def test_indexable_snapshot_rejects_duplicate_generated_routes(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            validate_indexable_snapshot(["/a/", "/a/"], ["/a/"])

    def test_indexable_snapshot_rejects_membership_drift(self):
        with self.assertRaisesRegex(ValueError, "differ"):
            validate_indexable_snapshot(["/a/", "/b/"], ["/a/", "/c/"])

    def test_accepts_canonical_root_and_nested_routes(self):
        self.assertEqual(parse_routes_text("/\n/about/\n/ur/bmi-calculator/\n"), ["/", "/about/", "/ur/bmi-calculator/"])
    def test_rejects_duplicate_routes(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            parse_routes_text("/about/\n/about/\n")

    def test_rejects_noncanonical_indexable_route(self):
        with self.assertRaisesRegex(ValueError, "must end with slash"):
            parse_routes_text("/about\n")

    def test_rejects_invalid_route_syntax(self):
        with self.assertRaisesRegex(ValueError, "invalid route"):
            parse_routes_text("//outside/\n")

    def test_rejects_overlapping_index_and_noindex_groups(self):
        with self.assertRaisesRegex(ValueError, "overlap"):
            validate_route_groups(["/about/"], ["/about/"], [])
    def test_rejects_orphaned_no_slash_exception(self):
        with self.assertRaisesRegex(ValueError, "no canonical route"):
            validate_route_groups(["/about/"], [], ["/missing"])


class RepositoryBaselineIntegrationTests(unittest.TestCase):
    def test_route_manifests_match_approved_snapshot(self):
        self.assertTrue(BASELINE.is_file(), "approved route baseline is missing; add the reviewed snapshot after observing this expected RED result")
        snapshot = json.loads(BASELINE.read_text(encoding="utf-8"))
        indexable = parse_routes_text((ROOT / "indexable.txt").read_text(encoding="utf-8"))
        noindex = parse_routes_text((ROOT / "noindex.txt").read_text(encoding="utf-8"))
        no_slash = parse_routes_text((ROOT / "no-slash.txt").read_text(encoding="utf-8"), trailing_slash=False)
        validate_route_groups(indexable, noindex, no_slash)
        validate_indexable_snapshot(indexable, snapshot["indexable"])
        self.assertEqual(noindex, snapshot["noindex"])
        self.assertEqual(no_slash, snapshot["no_slash"])

    def test_ci_checks_architecture_baseline_before_and_after_build(self):
        workflow = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
        pre_build_step = workflow.index("name: Test architecture baseline contracts")
        build_step = workflow.index("name: Build the site")
        post_build_step = workflow.index("name: Recheck architecture baseline after fresh build")
        self.assertLess(pre_build_step, build_step)
        self.assertGreater(post_build_step, build_step)
        self.assertIn("python3 tests/architecture-baseline-contract.py", workflow[pre_build_step:build_step])
        self.assertIn("python3 tests/architecture-baseline-contract.py", workflow[post_build_step:])

    def test_approved_indexable_snapshot_has_deterministic_sorted_order(self):
        self.assertTrue(BASELINE.is_file(), "approved route baseline is missing")
        snapshot = json.loads(BASELINE.read_text(encoding="utf-8"))
        routes = snapshot["indexable"]
        self.assertEqual(len(routes), len(set(routes)), "approved route baseline contains duplicates")
        self.assertEqual(routes, sorted(routes), "approved route baseline must use deterministic sorted order")

    def test_cloudflare_static_output_contract_matches_worker_config(self):
        wrangler = json.loads((ROOT / "wrangler.jsonc").read_text(encoding="utf-8"))
        self.assertEqual(wrangler.get("name"), "calculators")
        self.assertIs(wrangler.get("workers_dev"), True)
        self.assertEqual(wrangler.get("assets", {}).get("directory"), "./public")
        config = json.loads((ROOT / "cloudflare-site.json").read_text(encoding="utf-8"))
        self.assertTrue(config.get("headers"), "Cloudflare security headers must remain configured")
        self.assertTrue(config.get("routes"), "Cloudflare redirect rules must remain configured")

    def test_site_origin_defaults_match_the_active_cloudflare_hostname(self):
        expected = "https://calculators.malikadeelbhatti.workers.dev"
        for relative in ("build.py", "seo_finalize.py", "video_aeo_finalize.py"):
            content = (ROOT / relative).read_text(encoding="utf-8")
            self.assertIn(expected, content, relative + " must default to the active production hostname")
            self.assertNotIn("calculators.ma.workers.dev", content,
                             relative + " must not retain the rejected hostname")


if __name__ == "__main__":
    unittest.main(verbosity=2)