import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
import check_project_record as cpr  # noqa: E402

GOOD = """## Brief

- Goal and primary audience or task: Book weekday lunches for a Cairo restaurant.
- Existing assets, constraints, target formats, languages and owner: Logo and menu; Arabic and English; owner Dorgham.
- Success criteria and scope: Ten bookings a week from one Reel.
- Known facts, assumptions and unresolved questions: Assumes the menu is current.

## Research and direction

| Source, creator, URL, access date | Directly inspected? | Observation | Interpretation and confidence | Rights or reuse limits |
|---|---|---|---|---|
| Restaurant menu PDF, 2026-11-28 | yes | Lunch items at 3 price points | High | Owner-supplied |

| Direction | Central idea and visual choices | Benefits and risks | Decision and decision owner |
|---|---|---|---|
| Warm kitchen | Hands and steam | Familiar; risks generic | Chosen, Dorgham |

## Review and verification

| Finding and location | Defect, risk or preference | Severity and impact | Evidence and environment | Revision | Retest and result |
|---|---|---|---|---|---|

## Delivery

- Source of truth and actual artifact paths: docs/examples/restaurant-launch
- Formats, dependencies, usage rights and recipient: 1080x1350 PNG; owner
- Checks performed and evidence; checks not performed: Brief read; render not checked
- Open issues, owners, next actions and acceptance decision: Render check, Dorgham
"""


class ProjectRecordTests(unittest.TestCase):
    def test_complete_record_passes(self):
        self.assertEqual(cpr.check(GOOD), [])

    def test_empty_required_field_fails(self):
        bad = GOOD.replace('Ten bookings a week from one Reel.', '')
        errors = cpr.check(bad)
        self.assertTrue(any('empty field "Success criteria and scope"' in e for e in errors))

    def test_inspected_row_without_observation_fails(self):
        bad = GOOD.replace('| yes | Lunch items at 3 price points |', '| yes |  |')
        errors = cpr.check(bad)
        self.assertTrue(any('no observation' in e for e in errors))

    def test_missing_section_fails(self):
        bad = GOOD.replace('## Delivery', '## Shipping')
        errors = cpr.check(bad)
        self.assertIn('missing section: ## Delivery', errors)

    def test_missing_source_rows_fails(self):
        bad = GOOD.replace('| Restaurant menu PDF, 2026-11-28 | yes | Lunch items at 3 price points | High | Owner-supplied |\n', '')
        errors = cpr.check(bad)
        self.assertTrue(any('no source rows' in e for e in errors))


if __name__ == '__main__':
    unittest.main()
