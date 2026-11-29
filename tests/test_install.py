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
                self.assertTrue((skills / name).is_file(), name)
            studio = skills / 'design-studio'
            text = (studio / 'SKILL.md').read_text(encoding='utf-8')
            self.assertIn('references/art-direction.md', text)
            self.assertTrue((studio / 'references' / 'art-direction.md').is_file())
            self.assertTrue((studio / 'references' / 'production-routing.md').is_file())
            skill = studio / 'SKILL.md'
            skill.write_text('existing', encoding='utf-8')
            self.assertEqual(subprocess.run(command, capture_output=True).returncode, 0)
            self.assertEqual(skill.read_text(encoding='utf-8'), 'existing')
            self.assertEqual(subprocess.run(command + ['--force'], capture_output=True).returncode, 0)
            self.assertEqual(list(skill.parent.glob('SKILL.md.bak.*'))[0].read_text(encoding='utf-8'), 'existing')

    def test_native_options_are_explicit(self):
        for arguments in (['--client', 'codex'], ['--scope', 'project'], ['--client', 'codex', '--scope', 'project', '--project-root', '.', '--dir', '.']):
            result = subprocess.run([sys.executable, str(INSTALLER), *arguments], capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)


if __name__ == '__main__':
    unittest.main()
