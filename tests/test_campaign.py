import copy
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
PLANNER_PATH = ROOT / "templates" / "plan-campaign.py"
FIXTURE_PATH = ROOT / "examples" / "restaurant-campaign.json"
RENDERER_PATH = ROOT / "templates" / "render-production.py"


def load_module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


planner = load_module(PLANNER_PATH, "plan_campaign")
renderer = load_module(RENDERER_PATH, "render_production")


class CampaignPlannerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = json.loads(FIXTURE_PATH.read_text(encoding="utf-8"))

    def campaign(self):
        return copy.deepcopy(self.source)

    def test_fixture_validates_and_has_acceptance_counts(self):
        self.assertEqual(planner.validate_campaign(self.source), [])
        selected = planner.select_placements(self.source)
        self.assertEqual(len(selected), 24)
        workload = planner._workload(self.source, selected, planner._selected_assets(self.source, selected))
        self.assertEqual(workload["placements_by_format"], {"carousel": 4, "image": 8, "reel": 4, "story": 8})
        self.assertEqual(workload["still_image_uses"], 44)
        self.assertEqual(workload["finished_video_uses"], 4)
        self.assertEqual(workload["unique_image_assets"], 8)
        self.assertEqual(workload["unique_video_assets"], 4)
        self.assertEqual(workload["localized_still_artboard_uses"], 88)

    def test_asset_estimates_are_deduplicated_and_session_is_grouped(self):
        selected = planner.select_placements(self.source)
        assets = planner._selected_assets(self.source, selected)
        workload = planner._workload(self.source, selected, assets)
        self.assertEqual(workload["capture_minutes"], 238)
        self.assertEqual(workload["design_minutes"], 326)
        self.assertEqual(len(workload["session_allocation"]), 1)
        self.assertEqual(workload["session_allocation"][0]["id"], "S01")
        self.assertEqual(workload["session_allocation"][0]["estimated_capture_minutes"], 238)
        self.assertEqual(workload["capacity_warnings"], [])
        self.assertIn("estimated_only", workload["feasibility"])

    def test_intersecting_filters_and_order(self):
        result = planner.select_placements(self.source, format_name="reel", language="ar", status="approved")
        self.assertEqual([item["id"] for item in result], ["P13", "P16"])
        result = planner.select_placements(self.source, ids=["p16", "P13"], format_name="reel")
        self.assertEqual([item["id"] for item in result], ["P13", "P16"])

    def test_unknown_id_is_an_error(self):
        with self.assertRaises(planner.SelectionError):
            planner.select_placements(self.source, ids=["P99"])

    def test_empty_selection_writes_nothing(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "empty"
            count, warnings = planner.plan_campaign(FIXTURE_PATH, output, format_name="image", status="blocked")
            self.assertEqual(count, 0)
            self.assertTrue(isinstance(warnings, list))
            self.assertFalse(output.exists())

    def test_export_is_atomic_and_contains_expected_files(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "campaign"
            count, _ = planner.plan_campaign(FIXTURE_PATH, output, changed_dependency="offer-price")
            self.assertEqual(count, 24)
            expected = {
                "campaign.json", "00-campaign-brief.md", "01-calendar.csv",
                "02-placement-briefs.md", "03-workload.json", "03-workload.md",
                "04-impact.json", "04-impact.md", "exports/production.json",
                "exports/handoff.md",
            }
            self.assertEqual({path.relative_to(output).as_posix() for path in output.rglob("*") if path.is_file()}, expected)
            self.assertEqual(json.loads((output / "campaign.json").read_text(encoding="utf-8")), self.source)

    def test_existing_output_is_preserved(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "existing"
            output.mkdir()
            sentinel = output / "sentinel.txt"
            sentinel.write_text("keep", encoding="utf-8")
            with self.assertRaises(planner.CampaignError):
                planner.plan_campaign(FIXTURE_PATH, output)
            self.assertEqual(sentinel.read_text(encoding="utf-8"), "keep")
            self.assertEqual(list(output.iterdir()), [sentinel])

    def test_dates_and_duplicate_scheduled_dates(self):
        campaign = self.campaign()
        campaign["placements"][1]["date"] = campaign["placements"][0]["date"]
        self.assertEqual(planner.validate_campaign(campaign), [])
        campaign["placements"][1]["date"] = "2027-01-01"
        errors = planner.validate_campaign(campaign)
        self.assertTrue(any("outside the campaign window" in error for error in errors))

    def test_video_duration_validation(self):
        campaign = self.campaign()
        campaign["assets"][8]["shots"][0]["seconds"] = 3
        errors = planner.validate_campaign(campaign)
        self.assertTrue(any("seconds contradicts" in error for error in errors))
        campaign = self.campaign()
        campaign["assets"][8]["shots"][0]["seconds"] = float("inf")
        errors = planner.validate_campaign(campaign)
        self.assertTrue(any("seconds must be finite" in error for error in errors))

    def test_dangling_asset_reference_session_and_reference_ids(self):
        campaign = self.campaign()
        campaign["placements"][0]["asset_ids"] = ["NOPE"]
        campaign["assets"][0]["session_id"] = "NOSESSION"
        campaign["assets"][1]["shots"][0]["refs"] = ["NOREF"]
        errors = planner.validate_campaign(campaign)
        self.assertTrue(any("Dangling asset ID" in error for error in errors))
        self.assertTrue(any("session_id dangles" in error for error in errors))
        self.assertTrue(any("Dangling reference ID" in error for error in errors))

    def test_unsafe_ids_and_case_insensitive_duplicates(self):
        campaign = self.campaign()
        campaign["placements"][0]["id"] = "P01"
        campaign["placements"][1]["id"] = "p01"
        campaign["assets"][0]["capture_minutes"] = -1
        errors = planner.validate_campaign(campaign)
        self.assertTrue(any("Duplicate placements ID" in error for error in errors))
        self.assertTrue(any("non-negative" in error for error in errors))
        campaign["placements"][0]["id"] = "../P01"
        errors = planner.validate_campaign(campaign)
        self.assertTrue(any("portable identifier" in error or "path traversal" in error for error in errors))

    def test_nonfinite_effort_and_malformed_array_entries(self):
        campaign = self.campaign()
        campaign["assets"][0]["design_minutes"] = float("nan")
        campaign["assets"].append([])
        campaign["placements"].append("bad")
        errors = planner.validate_campaign(campaign)
        self.assertTrue(any("design_minutes must be finite" in error for error in errors))
        self.assertTrue(any("assets[12] must be an object" in error for error in errors))
        self.assertTrue(any("placements[24] must be an object" in error for error in errors))

    def test_capacity_warning_does_not_claim_feasibility(self):
        campaign = self.campaign()
        campaign["campaign"]["capacity"]["shoot_minutes"] = 1
        campaign["campaign"]["capacity"]["sessions"][0]["minutes"] = 1
        selected = planner.select_placements(campaign)
        workload = planner._workload(campaign, selected, planner._selected_assets(campaign, selected))
        self.assertGreaterEqual(len(workload["capacity_warnings"]), 2)
        self.assertIn("estimated_only", workload["feasibility"])
        self.assertNotIn("feasible", workload["feasibility"].lower())

    def test_dependency_impact_preserves_approvals_and_propagates_languages(self):
        selected = planner.select_placements(self.source)
        impact = planner._impact(self.source, selected, "offer-price")
        self.assertEqual(impact["approval_mutations"], [])
        self.assertIn("P01", impact["affected_placement_ids"])
        self.assertIn("P09", impact["affected_placement_ids"])
        self.assertIn("ar", impact["affected_languages"])
        self.assertTrue(impact["approvals_needing_re_review"])
        self.assertIn("I01", impact["affected_asset_ids"])
        self.assertNotIn("P02", impact["affected_placement_ids"])

    def test_missing_localization_is_reported_not_filled(self):
        selected = planner.select_placements(self.source, language="ar")
        self.assertEqual(len(selected), 24)
        gaps = planner._workload(self.source, selected, planner._selected_assets(self.source, selected))["missing_localization"]
        self.assertEqual(len(gaps), 24)
        self.assertTrue(all(item["languages"] == ["ar"] for item in gaps))

    def test_production_export_matches_unchanged_renderer_contract(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "campaign"
            planner.plan_campaign(FIXTURE_PATH, output)
            production = json.loads((output / "exports/production.json").read_text(encoding="utf-8"))
            self.assertEqual(set(production), {"brief", "direction", "references", "deliverables", "counts", "handoff"})
            self.assertEqual(production["counts"], {"image": 8, "video": 4})
            rendered = Path(directory) / "rendered"
            renderer.render(production, rendered)
            self.assertTrue((rendered / "production.json").exists())
            self.assertTrue((rendered / "exports/prompt-batch.json").exists())
            self.assertEqual(len(list((rendered / "images").iterdir())), 8)
            self.assertEqual(len(list((rendered / "videos").iterdir())), 4)

    def test_selected_export_only_contains_selected_unique_assets(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "selected"
            count, _ = planner.plan_campaign(FIXTURE_PATH, output, ids=["P13", "P16"], language="ar")
            self.assertEqual(count, 2)
            production = json.loads((output / "exports/production.json").read_text(encoding="utf-8"))
            self.assertEqual([asset["id"] for asset in production["deliverables"]], ["V01", "V04"])
            self.assertEqual(production["counts"], {"image": 0, "video": 2})

    def test_cli_empty_selection_is_explicit_and_does_not_write(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "none"
            result = subprocess.run(
                [sys.executable, str(PLANNER_PATH), str(FIXTURE_PATH), str(output), "--ids", "P01", "--status", "blocked"],
                cwd=ROOT,
                text=True,
                capture_output=True,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("Matched placements: 0; no files written.", result.stdout)
            self.assertFalse(output.exists())

    def test_reserved_or_unknown_changed_dependency_is_rejected(self):
        with self.assertRaises(planner.SelectionError):
            planner.plan_campaign(FIXTURE_PATH, Path(tempfile.gettempdir()) / "never-written", changed_dependency="CON")
        with self.assertRaises(planner.SelectionError):
            planner.plan_campaign(FIXTURE_PATH, Path(tempfile.gettempdir()) / "never-written", changed_dependency="../price")

    def test_complete_brief_needs_no_invented_assumptions(self):
        source = self.campaign()
        source["campaign"]["assumptions"] = []
        self.assertEqual(planner.validate_campaign(source), [])

    def test_windows_database_present_rejects_unknown_timezone(self):
        source = self.campaign()
        source["campaign"]["timezone"] = "Invalid/Timezone"
        with patch.object(planner.sys, 'platform', 'win32'), \
                patch.object(planner, 'available_timezones', return_value={'UTC'}), \
                patch.object(planner, 'ZoneInfo', side_effect=planner.ZoneInfoNotFoundError):
            self.assertTrue(any('recognized named timezone' in error for error in planner.validate_campaign(source)))

    def test_windows_database_absent_discloses_validation_gap(self):
        with patch.object(planner.sys, 'platform', 'win32'), \
                patch.object(planner, 'available_timezones', return_value=set()), \
                patch.object(planner, 'ZoneInfo', side_effect=planner.ZoneInfoNotFoundError):
            self.assertEqual(planner.validate_campaign(self.source), [])
            self.assertIn('validation unavailable', planner.timezone_validation_notice('Africa/Cairo'))

    def test_invalid_timezone_path_is_reported_without_a_crash(self):
        source = self.campaign()
        source["campaign"]["timezone"] = "../outside"
        self.assertTrue(any('recognized named timezone' in error for error in planner.validate_campaign(source)))


if __name__ == "__main__":
    unittest.main()
