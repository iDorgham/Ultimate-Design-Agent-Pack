import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INSTALLER = ROOT / 'scripts' / 'install.py'


class InstallerTests(unittest.TestCase):
    def run_installer(self, target, *args):
        return subprocess.run([sys.executable, str(INSTALLER), '--dir', str(target), '--no-skills', *args], capture_output=True, text=True)

    def test_dry_run_install_skip_and_backup(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp)
            preview = self.run_installer(target, '--dry-run')
            self.assertEqual(preview.returncode, 0, preview.stderr)
            self.assertEqual(list(target.iterdir()), [])
            result = self.run_installer(target)
            self.assertEqual(result.returncode, 0, result.stderr)
            manifest = json.loads((ROOT / 'MANIFEST.json').read_text(encoding='utf-8'))
            for group, info in manifest['directories'].items():
                for name in info['files']:
                    self.assertEqual((target / info['target'] / name).read_bytes(), (ROOT / group / name).read_bytes())
            dest = target / '.commands' / 'brand-master.md'
            dest.write_text('existing', encoding='utf-8')
            self.assertEqual(self.run_installer(target).returncode, 0)
            self.assertEqual(dest.read_text(encoding='utf-8'), 'existing')
            self.assertEqual(self.run_installer(target, '--force').returncode, 0)
            backups = list(dest.parent.glob(dest.name + '.bak.*'))
            self.assertEqual(len(backups), 1)
            self.assertEqual(backups[0].read_text(encoding='utf-8'), 'existing')

    def test_missing_destination_fails(self):
        with tempfile.TemporaryDirectory() as temp:
            result = self.run_installer(Path(temp) / 'missing')
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('does not exist', result.stderr)

    def test_codex_project_install_and_portable_references(self):
        with tempfile.TemporaryDirectory(prefix='design pack ') as temp:
            target = Path(temp)
            command = [sys.executable, str(INSTALLER), '--client', 'codex', '--scope', 'project', '--project-root', str(target), '--no-skills']
            preview = subprocess.run(command + ['--dry-run'], capture_output=True, text=True)
            self.assertEqual(preview.returncode, 0, preview.stderr)
            self.assertEqual(list(target.iterdir()), [])
            result = subprocess.run(command, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            skills = target / '.agents' / 'skills'
            manifest = json.loads((ROOT / 'MANIFEST.json').read_text(encoding='utf-8'))
            for name in manifest['directories']['skills']['files']:
                installed = skills / Path(name).parent.name
                self.assertTrue((installed / 'SKILL.md').is_file(), name)
                self.assertTrue((installed / 'references' / 'knowledge-base-codex-tool-routing.md').is_file(), name)
            studio = skills / 'design-studio'
            text = (studio / 'SKILL.md').read_text(encoding='utf-8')
            self.assertIn('references/knowledge-base-art-direction.md', text)
            self.assertTrue((studio / 'references' / 'knowledge-base-art-direction.md').is_file())
            route = studio / 'references' / 'workflows-production-routing.md'
            self.assertTrue(route.is_file())
            for workflow in ('brand-dna-pipeline', 'complete-branding-project', 'logo-design-leon-lin', 'ui-ux-professional', 'website-redesign', 'social-media-automation'):
                self.assertTrue((studio / 'references' / f'workflows-{workflow}.md').is_file(), workflow)
            route_text = route.read_text(encoding='utf-8')
            self.assertIn('references/templates-project-record.md', route_text)
            self.assertTrue((studio / 'references' / 'templates-project-record.md').is_file())
            self.assertIn('Pipeline guide', text)
            self.assertIn('delegation is authorized', text)
            self.assertIn('Pipeline guide', route_text)
            self.assertTrue((skills / 'brand-master' / 'SKILL.md').is_file())
            for name in manifest['directories']['commands']['files']:
                installed = skills / Path(name).stem
                content = (installed / 'SKILL.md').read_text(encoding='utf-8')
                self.assertIn('references/knowledge-base-command-routing.md', content, name)
                self.assertTrue((installed / 'references' / 'knowledge-base-command-routing.md').is_file(), name)
                self.assertIn('references/knowledge-base-codex-tool-routing.md', content, name)
                self.assertTrue((installed / 'references' / 'knowledge-base-codex-tool-routing.md').is_file(), name)
            logo = skills / 'logo-pro'
            self.assertTrue((logo / 'references' / 'commands-logo-pro-concepts.md').is_file())
            self.assertTrue((logo / 'references' / 'commands-logo-pro-stress-test.md').is_file())
            self.assertTrue((skills / 'ui-design' / 'references' / 'commands-ui-flow.md').is_file())
            skill = studio / 'SKILL.md'
            skill.write_text('existing', encoding='utf-8')
            self.assertEqual(subprocess.run(command, capture_output=True).returncode, 0)
            self.assertEqual(skill.read_text(encoding='utf-8'), 'existing')
            self.assertEqual(subprocess.run(command + ['--force'], capture_output=True).returncode, 0)
            self.assertEqual(list(skill.parent.glob('SKILL.md.bak.*'))[0].read_text(encoding='utf-8'), 'existing')

    def test_native_options_are_explicit(self):
        for arguments in (['--client', 'codex'], ['--scope', 'project'], ['--client', 'codex', '--scope', 'project', '--project-root', '.', '--dir', '.'], ['--client', 't3', '--scope', 'project', '--project-root', '.'], ['--provider', 'claude']):
            result = subprocess.run([sys.executable, str(INSTALLER), *arguments], capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)

    def test_native_adapter_discovery_paths(self):
        for client, provider, relative in (('claude', None, '.claude/skills'), ('codex', None, '.agents/skills'), ('hermes', None, '.agents/skills'), ('opencode', None, '.agents/skills'), ('t3', 'claude', '.claude/skills'), ('t3', 'codex', '.agents/skills'), ('t3', 'opencode', '.agents/skills')):
            with self.subTest(client=client, provider=provider), tempfile.TemporaryDirectory(prefix='pack adapter ') as temp:
                target = Path(temp)
                command = [sys.executable, str(INSTALLER), '--client', client, '--scope', 'project', '--project-root', str(target), '--no-skills']
                if provider:
                    command.extend(['--provider', provider])
                preview = subprocess.run(command + ['--dry-run'], capture_output=True, text=True)
                self.assertEqual(preview.returncode, 0, preview.stderr)
                self.assertEqual(list(target.iterdir()), [])
                result = subprocess.run(command, capture_output=True, text=True)
                self.assertEqual(result.returncode, 0, result.stderr)
                root = target / relative
                self.assertTrue((root / 'design-studio' / 'SKILL.md').is_file())
                self.assertTrue((root / 'brand-master' / 'SKILL.md').is_file())
                self.assertTrue((root / 'logo-pro' / 'SKILL.md').is_file())
                command = (root / 'brand-master' / 'SKILL.md').read_text(encoding='utf-8')
                self.assertTrue(command.startswith('---\nname: brand-master\n'))
                self.assertIn('Arguments: [brand name]', command)
                self.assertIn('invocation syntax documented by the selected client', command)
                self.assertNotIn('Trigger: /brand-master', command)


if __name__ == '__main__':
    unittest.main()
