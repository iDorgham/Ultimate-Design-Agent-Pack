import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCENARIOS = json.loads((Path(__file__).parent / 'scenarios.json').read_text(encoding='utf-8'))


def normalize(text):
    text = re.sub(r'[^a-z0-9]+', ' ', text.casefold())
    return re.sub(r'\btradeoff\b', 'trade offs', text).strip()


class PackQualityTests(unittest.TestCase):
    def test_every_skill_and_command_has_a_scenario(self):
        for kind, directory, pattern in [('skills', ROOT / 'skills', '*/SKILL.md'), ('commands', ROOT / 'commands', '*.md')]:
            actual = {p.parent.name if kind == 'skills' else p.stem for p in directory.glob(pattern)}
            self.assertEqual(actual, set(SCENARIOS[kind]), f'{kind} scenario coverage differs')

    def test_scenario_contracts_are_present(self):
        for kind, entries in SCENARIOS.items():
            for name, case in entries.items():
                path = ROOT / kind / name / 'SKILL.md' if kind == 'skills' else ROOT / kind / f'{name}.md'
                content = normalize(path.read_text(encoding='utf-8'))
                for phrase in case.get('source_checks', []):
                    self.assertIn(normalize(phrase), content, f'{path}: missing source requirement {phrase!r}')

    def test_all_commands_support_natural_language_context_reuse(self):
        for path in (ROOT / 'commands').glob('*.md'):
            content = normalize(path.read_text(encoding='utf-8'))
            self.assertTrue('natural language routing' in content or 'never require slash command syntax' in content,
                            f'{path}: missing natural-language routing guidance')
            self.assertIn('project snapshot', content, f'{path}: missing context-reuse guidance')
            self.assertIn('workspace memory', content, f'{path}: missing optional workspace memory guidance')

    def test_workspace_memory_is_compact_and_layered(self):
        workspace_memory = (ROOT / 'templates' / 'workspace-memory.md').read_text(encoding='utf-8').casefold()
        self.assertIn('100–150 words', workspace_memory)
        self.assertIn('do not save full conversations', workspace_memory)
        studio = (ROOT / 'skills' / 'design-studio' / 'SKILL.md').read_text(encoding='utf-8').casefold()
        for layer in ('workspace index', 'conversation recap', 'project snapshot', 'evidence log', 'source artifacts'):
            self.assertIn(layer, studio)

    def test_specialist_skills_reuse_context_and_route(self):
        for path in (ROOT / 'skills').glob('*/SKILL.md'):
            if path.parent.name == 'design-studio':
                continue  # The orchestrator has its own dedicated routing and memory contract.
            content = normalize(path.read_text(encoding='utf-8'))
            self.assertIn('context reuse', content, f'{path}: missing context-reuse guidance')
            self.assertIn('project record', content, f'{path}: missing handoff guidance')

    def test_all_entries_have_nonempty_scenarios(self):
        for kind, entries in SCENARIOS.items():
            for name, case in entries.items():
                self.assertTrue(case['trigger'].strip(), name)
                self.assertTrue(case.get('must'), name)
                self.assertTrue(case['must_not'], name)
                self.assertTrue(case['rubric'], name)

    def test_scenario_rubrics_have_pass_and_fail_criteria(self):
        for kind, entries in SCENARIOS.items():
            for name, case in entries.items():
                self.assertTrue(case['rubric']['pass'], f'{kind}/{name}: no pass criteria')
                self.assertTrue(case['rubric']['fail'], f'{kind}/{name}: no fail criteria')

    def test_coordinator_scenarios_cover_routes_and_changes(self):
        examples = (ROOT / 'examples' / 'production-journeys.md').read_text(encoding='utf-8').casefold()
        for scenario in ('critique this checkout', 'mobile booking flow', 'identity for my repair shop', 'skip research and return to concepts'):
            self.assertIn(scenario, examples)
        self.assertIn('without both conditions', examples)
        self.assertIn('not claims of completed agent runs', examples)

    def test_coordinator_keeps_pipeline_and_delegation_honest(self):
        studio = (ROOT / 'skills' / 'design-studio' / 'SKILL.md').read_text(encoding='utf-8').casefold()
        for requirement in ('current stage', 'completed stages', 'pending stages', 'skipped or blocked',
                            'delegation is authorized', 'sequentially in the current agent',
                            'do not mark a stage complete without evidence'):
            self.assertIn(requirement, studio)
        self.assertIn('when the brief changes', studio)

    def test_command_menus_match_readme_and_routing_contract(self):
        readme = (ROOT / 'README.md').read_text(encoding='utf-8')
        routing = (ROOT / 'knowledge-base' / 'command-routing.md').read_text(encoding='utf-8').casefold()
        for phrase in ('when no subcommand is provided', 'unsupported operation',
                       'run dependent operations in order', 'does not guarantee activation'):
            self.assertIn(phrase, routing)
        for path in (ROOT / 'commands').glob('*.md'):
            content = path.read_text(encoding='utf-8')
            menu = content.split('## Subcommands', 1)[1].split('\n## ', 1)[0]
            operations = re.findall(r'^- `(/[-a-z]+)`', menu, re.M)
            self.assertGreaterEqual(len(operations), 2, path.name)
            self.assertIn('`/help`', menu)
            self.assertIn('`knowledge-base/command-routing.md`', menu)
            row = next(line for line in readme.splitlines() if line.startswith(f'| `/{path.stem}` |'))
            for operation in operations:
                self.assertIn(f'`{operation}`', row, path.name)


if __name__ == '__main__':
    unittest.main()
