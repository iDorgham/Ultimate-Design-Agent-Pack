import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INSTALLER = ROOT / 'scripts' / 'install.py'
OWNERSHIP = '.hermes-pack-owned.json'


def run_native(target, *args):
    command = [sys.executable, str(INSTALLER), '--client', 'codex', '--scope', 'project', '--project-root', str(target), '--no-skills', *args]
    return subprocess.run(command, capture_output=True, text=True)


class OwnershipTests(unittest.TestCase):
    def test_install_writes_ownership_manifest(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp)
            self.assertEqual(run_native(target).returncode, 0)
            skills = target / '.agents' / 'skills'
            data = json.loads((skills / OWNERSHIP).read_text(encoding='utf-8'))
            self.assertEqual(set(data), {'pack_version', 'files', 'backups'})
            self.assertEqual(data['pack_version'], json.loads((ROOT / 'MANIFEST.json').read_text(encoding='utf-8'))['version'])
            self.assertEqual(data['backups'], [])
            self.assertIn('brand-master/SKILL.md', data['files'])
            self.assertNotIn(OWNERSHIP, data['files'])
            for relative, digest in data['files'].items():
                self.assertEqual(hashlib.sha256((skills / relative).read_bytes()).hexdigest(), digest, relative)
            installed = {p.relative_to(skills).as_posix() for p in skills.rglob('*') if p.is_file()} - {OWNERSHIP}
            self.assertEqual(installed, set(data['files']))

    def test_unowned_same_name_skill_is_conflict_not_overwritten(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp)
            mine = target / '.agents' / 'skills' / 'brand-master' / 'SKILL.md'
            mine.parent.mkdir(parents=True)
            mine.write_text('mine', encoding='utf-8')
            result = run_native(target)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(mine.read_text(encoding='utf-8'), 'mine')
            self.assertIn(f'CONFLICT {mine}', result.stdout)
            data = json.loads((target / '.agents' / 'skills' / OWNERSHIP).read_text(encoding='utf-8'))
            self.assertNotIn('brand-master/SKILL.md', data['files'])
            self.assertIn('skipped: 1', result.stdout)

    def test_dry_run_reports_conflict_and_writes_nothing(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp)
            mine = target / '.agents' / 'skills' / 'brand-master' / 'SKILL.md'
            mine.parent.mkdir(parents=True)
            mine.write_text('mine', encoding='utf-8')
            result = run_native(target, '--dry-run')
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn('CONFLICT', result.stdout)
            self.assertFalse((target / '.agents' / 'skills' / OWNERSHIP).exists())
            self.assertEqual([p for p in (target / '.agents').rglob('*') if p.is_file()], [mine])

    def test_force_backs_up_unowned_skill(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp)
            mine = target / '.agents' / 'skills' / 'brand-master' / 'SKILL.md'
            mine.parent.mkdir(parents=True)
            mine.write_text('mine', encoding='utf-8')
            result = run_native(target, '--force')
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertNotEqual(mine.read_text(encoding='utf-8'), 'mine')
            backups = list(mine.parent.glob('SKILL.md.bak.*'))
            self.assertEqual(len(backups), 1)
            self.assertEqual(backups[0].read_text(encoding='utf-8'), 'mine')
            data = json.loads((target / '.agents' / 'skills' / OWNERSHIP).read_text(encoding='utf-8'))
            self.assertIn(backups[0].relative_to(target / '.agents' / 'skills').as_posix(), data['backups'])
            self.assertIn('brand-master/SKILL.md', data['files'])

    def test_repeated_force_keeps_every_backup(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp)
            mine = target / '.agents' / 'skills' / 'brand-master' / 'SKILL.md'
            mine.parent.mkdir(parents=True)
            mine.write_text('mine', encoding='utf-8')
            self.assertEqual(run_native(target, '--force').returncode, 0)
            self.assertEqual(run_native(target, '--force').returncode, 0)
            backups = list(mine.parent.glob('SKILL.md.bak.*'))
            self.assertEqual(len(backups), 2)
            data = json.loads((target / '.agents' / 'skills' / OWNERSHIP).read_text(encoding='utf-8'))
            self.assertEqual(len([b for b in data['backups'] if b.startswith('brand-master/SKILL.md.bak.')]), 2)

    def test_second_install_skips_owned_files_without_conflict(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp)
            self.assertEqual(run_native(target).returncode, 0)
            second = run_native(target)
            self.assertEqual(second.returncode, 0, second.stderr)
            self.assertNotIn('CONFLICT', second.stdout)
            self.assertIn('SKIP', second.stdout)


if __name__ == '__main__':
    unittest.main()
