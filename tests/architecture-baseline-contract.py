[stdout cut: the last 4000 of 6187 bytes]
, "/a/"], ["/a/"])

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

    def test_vercel_static_output_contract_matches_snapshot(self):
        self.assertTrue(BASELINE.is_file(), "approved build baseline is missing")
        snapshot = json.loads(BASELINE.read_text(encoding="utf-8"))
        vercel = json.loads((ROOT / "vercel.json").read_text(encoding="utf-8"))
        self.assertEqual(vercel.get("installCommand"), snapshot["vercel"]["installCommand"])
        self.assertEqual(vercel.get("buildCommand"), snapshot["vercel"]["buildCommand"])
        self.assertEqual(vercel.get("outputDirectory"), snapshot["vercel"]["outputDirectory"])


if __name__ == "__main__":
    unittest.main(verbosity=2)