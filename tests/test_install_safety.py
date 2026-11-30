import os
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INSTALLER = ROOT / 'scripts' / 'install.py'
sys.path.insert(0, str(ROOT / 'scripts'))


def run_installer(*args):
    return subprocess.run([sys.executable, str(INSTALLER), '--no-skills', *args], capture_output=True, text=True)


class InstallerSafetyTests(unittest.TestCase):
    def test_symlinked_skills_root_outside_project_is_refused(self):
        with tempfile.TemporaryDirectory() as project_dir, tempfile.TemporaryDirectory() as outside_dir:
            project = Path(project_dir)
            outside = Path(outside_dir)
            try:
                os.symlink(outside, project / '.agents', target_is_directory=True)
            except (OSError, NotImplementedError, AttributeError) as exc:
                self.skipTest(f'symlinks unavailable on this system: {exc}')
            result = run_installer('--client', 'codex', '--scope', 'project', '--project-root', str(project))
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('escapes', result.stderr)
            self.assertEqual(list(outside.iterdir()), [])

    def test_validate_operations_refuses_destination_outside_roots(self):
        import install
        with tempfile.TemporaryDirectory() as root_dir, tempfile.TemporaryDirectory() as outside_dir:
            root = Path(root_dir).resolve()
            outside = Path(outside_dir).resolve()
            op = install.Operation(None, outside / 'x.md', b'x', None)
            with self.assertRaises(ValueError) as caught:
                install.validate_operations([op], [root])
            self.assertIn('escapes', str(caught.exception))
            self.assertIn(str(outside / 'x.md'), str(caught.exception))

    def test_validate_operations_rejects_conflicting_duplicates_only(self):
        import install
        with tempfile.TemporaryDirectory() as root_dir:
            root = Path(root_dir).resolve()
            dest = root / 'a.md'
            same = [install.Operation(None, dest, b'x', 'c'), install.Operation(None, dest, b'x', 'c')]
            install.validate_operations(same, [root])
            clash = [install.Operation(None, dest, b'x', 'c'), install.Operation(None, dest, b'y', 'c')]
            with self.assertRaises(ValueError):
                install.validate_operations(clash, [root])

    def test_partial_failure_is_reported(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp)
            self.assertEqual(run_installer('--dir', str(target)).returncode, 0)
            locked = target / '.commands' / 'brand-master.md'
            other = target / '.commands' / 'design-studio.md'
            self.assertTrue(other.exists())
            other.write_text('stale', encoding='utf-8')
            locked.chmod(stat.S_IREAD)
            try:
                result = run_installer('--dir', str(target), '--force')
            finally:
                locked.chmod(stat.S_IWRITE | stat.S_IREAD)
            self.assertNotEqual(result.returncode, 0)
            report = result.stdout + result.stderr
            self.assertIn('FAILED', report)
            self.assertIn(os.path.normcase(str(locked)), os.path.normcase(report.split('FAILED', 1)[1]))
            self.assertNotEqual(other.read_text(encoding='utf-8'), 'stale')


    def test_multi_client_dedupes_shared_agents_root(self):
        with tempfile.TemporaryDirectory() as temp:
            result = run_installer('--client', 'codex', '--client', 'hermes', '--client', 'opencode', '--client', 'claude',
                                   '--scope', 'project', '--project-root', temp)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue((Path(temp) / '.agents/skills/design-studio/SKILL.md').is_file())
            self.assertTrue((Path(temp) / '.claude/skills/design-studio/SKILL.md').is_file())
            target = str(Path(temp) / '.agents' / 'skills' / 'design-studio' / 'SKILL.md')
            self.assertEqual(os.path.normcase(result.stdout).count(os.path.normcase(target)), 1)

    def test_t3_cannot_be_combined_with_other_clients(self):
        with tempfile.TemporaryDirectory() as temp:
            result = run_installer('--client', 't3', '--client', 'codex', '--provider', 'claude',
                                   '--scope', 'project', '--project-root', temp)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('t3', result.stderr)


if __name__ == '__main__':
    unittest.main()
