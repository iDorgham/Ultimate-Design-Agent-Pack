import hashlib
import json
import os
import shutil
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
            self.assertIn(os.path.normcase(f'CONFLICT {mine}'), os.path.normcase(result.stdout))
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
            mine.write_text('user edit', encoding='utf-8')
            self.assertEqual(run_native(target, '--force').returncode, 0)
            backups = list(mine.parent.glob('SKILL.md.bak.*'))
            self.assertEqual(len(backups), 2)
            data = json.loads((target / '.agents' / 'skills' / OWNERSHIP).read_text(encoding='utf-8'))
            self.assertEqual(len([b for b in data['backups'] if b.startswith('brand-master/SKILL.md.bak.')]), 2)

    def test_force_does_not_back_up_unmodified_pack_content(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp)
            skills = target / '.agents' / 'skills'
            mine = skills / 'brand-master' / 'SKILL.md'
            mine.parent.mkdir(parents=True)
            mine.write_text('mine', encoding='utf-8')
            self.assertEqual(run_native(target, '--force').returncode, 0)
            self.assertEqual(run_native(target, '--force').returncode, 0)
            backups = list(mine.parent.glob('SKILL.md.bak.*'))
            self.assertEqual(len(backups), 1)
            self.assertEqual(backups[0].read_text(encoding='utf-8'), 'mine')
            data = json.loads((skills / OWNERSHIP).read_text(encoding='utf-8'))
            self.assertEqual(len([b for b in data['backups'] if b.startswith('brand-master/SKILL.md.bak.')]), 1)
            result = run_uninstall(target, '--restore-backups')
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(mine.read_text(encoding='utf-8'), 'mine')

    def test_second_install_skips_owned_files_without_conflict(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp)
            self.assertEqual(run_native(target).returncode, 0)
            second = run_native(target)
            self.assertEqual(second.returncode, 0, second.stderr)
            self.assertNotIn('CONFLICT', second.stdout)
            self.assertIn('SKIP', second.stdout)


def run_uninstall(target, *args, clients=('codex',)):
    command = [sys.executable, str(INSTALLER)]
    for client in clients:
        command += ['--client', client]
    command += ['--scope', 'project', '--project-root', str(target), '--no-skills', '--uninstall', *args]
    return subprocess.run(command, capture_output=True, text=True)


def pack_files(skills):
    return [p for p in skills.rglob('*') if p.is_file() and 'mine' not in p.relative_to(skills).parts]


class UninstallTests(unittest.TestCase):
    def test_uninstall_removes_unchanged_pack_files(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp)
            skills = target / '.agents' / 'skills'
            mine = skills / 'mine' / 'SKILL.md'
            mine.parent.mkdir(parents=True)
            mine.write_text('user skill', encoding='utf-8')
            self.assertEqual(run_native(target).returncode, 0)
            result = run_uninstall(target)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(pack_files(skills), [])
            self.assertEqual(mine.read_text(encoding='utf-8'), 'user skill')
            self.assertFalse((skills / OWNERSHIP).exists())
            self.assertEqual([p.name for p in skills.iterdir()], ['mine'])

    def test_uninstall_keeps_user_edited_file(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp)
            skills = target / '.agents' / 'skills'
            self.assertEqual(run_native(target).returncode, 0)
            edited = skills / 'brand-master' / 'SKILL.md'
            edited.write_text('my edit', encoding='utf-8')
            result = run_uninstall(target)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn(os.path.normcase(f'KEEP (modified) {edited}'), os.path.normcase(result.stdout))
            self.assertEqual(edited.read_text(encoding='utf-8'), 'my edit')
            remaining = {p.relative_to(skills).as_posix() for p in skills.rglob('*') if p.is_file()}
            self.assertEqual(remaining, {'brand-master/SKILL.md', OWNERSHIP})
            data = json.loads((skills / OWNERSHIP).read_text(encoding='utf-8'))
            self.assertEqual(set(data['files']), {'brand-master/SKILL.md'})

    def test_uninstall_dry_run_changes_nothing(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp)
            skills = target / '.agents' / 'skills'
            self.assertEqual(run_native(target).returncode, 0)
            (skills / 'brand-master' / 'SKILL.md').write_text('my edit', encoding='utf-8')
            before = {p: p.read_bytes() for p in skills.rglob('*') if p.is_file()}
            dirs = {p for p in skills.rglob('*') if p.is_dir()}
            result = run_uninstall(target, '--dry-run')
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn('REMOVE', result.stdout)
            self.assertIn('KEEP (modified)', result.stdout)
            self.assertEqual({p: p.read_bytes() for p in skills.rglob('*') if p.is_file()}, before)
            self.assertEqual({p for p in skills.rglob('*') if p.is_dir()}, dirs)

    def test_restore_backups_recovers_original(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp)
            skills = target / '.agents' / 'skills'
            mine = skills / 'brand-master' / 'SKILL.md'
            mine.parent.mkdir(parents=True)
            mine.write_text('original', encoding='utf-8')
            self.assertEqual(run_native(target, '--force').returncode, 0)
            self.assertNotEqual(mine.read_text(encoding='utf-8'), 'original')
            result = run_uninstall(target, '--restore-backups')
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn('RESTORE', result.stdout)
            self.assertEqual(mine.read_text(encoding='utf-8'), 'original')

    def test_corrupt_ownership_file_fails_and_deletes_nothing(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp)
            skills = target / '.agents' / 'skills'
            self.assertEqual(run_native(target).returncode, 0)
            (skills / OWNERSHIP).write_text('{not json', encoding='utf-8')
            before = {p for p in skills.rglob('*') if p.is_file()}
            result = run_uninstall(target)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(OWNERSHIP, result.stderr)
            self.assertEqual({p for p in skills.rglob('*') if p.is_file()}, before)

    def test_plain_uninstall_keeps_record_while_backups_remain(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp)
            skills = target / '.agents' / 'skills'
            mine = skills / 'brand-master' / 'SKILL.md'
            mine.parent.mkdir(parents=True)
            mine.write_text('original', encoding='utf-8')
            self.assertEqual(run_native(target, '--force').returncode, 0)
            plain = run_uninstall(target)
            self.assertEqual(plain.returncode, 0, plain.stderr)
            self.assertFalse(mine.exists())
            self.assertEqual(len(list(mine.parent.glob('SKILL.md.bak.*'))), 1)
            data = json.loads((skills / OWNERSHIP).read_text(encoding='utf-8'))
            self.assertEqual(data['files'], {})
            self.assertEqual(len(data['backups']), 1)
            result = run_uninstall(target, '--restore-backups')
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(mine.read_text(encoding='utf-8'), 'original')
            self.assertFalse((skills / OWNERSHIP).exists())
            self.assertEqual(len(list(mine.parent.glob('SKILL.md.bak.*'))), 1)
            again = run_uninstall(target, '--restore-backups')
            self.assertIn('Nothing to uninstall', again.stdout)

    def test_corrupt_second_root_aborts_before_any_delete(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp)
            self.assertEqual(run_native(target).returncode, 0)
            claude = subprocess.run([sys.executable, str(INSTALLER), '--client', 'claude', '--scope', 'project', '--project-root', str(target), '--no-skills'], capture_output=True, text=True)
            self.assertEqual(claude.returncode, 0, claude.stderr)
            (target / '.claude' / 'skills' / OWNERSHIP).write_text('{bad', encoding='utf-8')
            before = {p for p in (target / '.agents' / 'skills').rglob('*') if p.is_file()}
            result = run_uninstall(target, clients=('codex', 'claude'))
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('ERROR:', result.stderr)
            self.assertNotIn('Traceback', result.stderr)
            self.assertIn(OWNERSHIP, result.stderr)
            self.assertEqual({p for p in (target / '.agents' / 'skills').rglob('*') if p.is_file()}, before)

    def test_no_ownership_file_is_nothing_to_uninstall(self):
        with tempfile.TemporaryDirectory() as temp:
            result = run_uninstall(Path(temp))
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn('Nothing to uninstall', result.stdout)

    def test_uninstall_argument_validation(self):
        with tempfile.TemporaryDirectory() as temp:
            for args in (['--uninstall', '--dir', temp], ['--uninstall'], ['--client', 'codex', '--scope', 'project', '--project-root', temp, '--restore-backups']):
                result = subprocess.run([sys.executable, str(INSTALLER), *args], capture_output=True, text=True)
                self.assertNotEqual(result.returncode, 0, args)

    def test_shared_root_clients_are_uninstalled_once(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp)
            self.assertEqual(run_native(target).returncode, 0)
            result = run_uninstall(target, clients=('codex', 'hermes'))
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(pack_files(target / '.agents' / 'skills'), [])


def run_user(home, *args):
    import os
    env = dict(os.environ, HOME=str(home), USERPROFILE=str(home))
    command = [sys.executable, str(INSTALLER), '--scope', 'user', '--no-skills', *args]
    return subprocess.run(command, capture_output=True, text=True, env=env)


class UserScopeTests(unittest.TestCase):
    def test_user_scope_installs_under_fake_home(self):
        for client, relative in (('claude', '.claude/skills'), ('codex', '.agents/skills'), ('opencode', '.agents/skills'), ('hermes', '.hermes/skills')):
            with self.subTest(client=client), tempfile.TemporaryDirectory(prefix='fake home ') as temp:
                home = Path(temp)
                result = run_user(home, '--client', client)
                self.assertEqual(result.returncode, 0, result.stderr)
                root = home / relative
                self.assertTrue((root / 'design-studio' / 'SKILL.md').is_file())
                self.assertTrue((root / OWNERSHIP).is_file())
                self.assertEqual({p.name for p in home.iterdir()}, {Path(relative).parts[0]})
                again = run_user(home, '--client', client, '--uninstall')
                self.assertEqual(again.returncode, 0, again.stderr)
                self.assertFalse((root / 'design-studio' / 'SKILL.md').exists())

    def test_user_scope_dry_run_writes_nothing(self):
        with tempfile.TemporaryDirectory() as temp:
            result = run_user(Path(temp), '--client', 'claude', '--dry-run')
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(list(Path(temp).iterdir()), [])

    def test_unconfirmed_user_root_is_an_error(self):
        sys.path.insert(0, str(ROOT / 'scripts'))
        import install
        with self.assertRaises(ValueError) as caught:
            install.resolve_user_root('nonexistent', {}, Path(tempfile.gettempdir()))
        self.assertIn('User root for nonexistent is not established', str(caught.exception))
        self.assertIn('client-skill-roots.md', str(caught.exception))

    def test_t3_has_no_user_scope(self):
        with tempfile.TemporaryDirectory() as temp:
            result = run_user(Path(temp), '--client', 't3', '--provider', 'claude')
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('t3', result.stderr.lower())
            self.assertEqual(list(Path(temp).iterdir()), [])

    def test_user_scope_rejects_project_root_and_dir(self):
        with tempfile.TemporaryDirectory() as temp:
            for extra in (['--project-root', temp], ['--dir', temp]):
                result = run_user(Path(temp), '--client', 'claude', *extra)
                self.assertNotEqual(result.returncode, 0, extra)
                self.assertEqual(list(Path(temp).iterdir()), [], extra)

    def test_user_scope_requires_client(self):
        with tempfile.TemporaryDirectory() as temp:
            self.assertNotEqual(run_user(Path(temp)).returncode, 0)


class PackagingIntegrityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, str(ROOT / 'scripts'))
        import check_pack
        import install
        cls.check_pack = check_pack
        cls.install = install

    def test_every_native_adapter_package_is_self_contained(self):
        for adapter in self.check_pack.NATIVE_ADAPTERS:
            with self.subTest(adapter=adapter):
                self.assertEqual(self.check_pack.check_native_packaging(adapter), [])

    def test_design_studio_is_one_skill_and_command_collision_resolved(self):
        manifest = json.loads((ROOT / 'MANIFEST.json').read_text(encoding='utf-8'))
        ops = self.install.build_operations('codex', None, Path(tempfile.gettempdir()), manifest)
        destinations = [op.dest for op in ops if op.dest.name == 'SKILL.md' and op.dest.parent.name == 'design-studio']
        self.assertEqual(len(destinations), 1)

    def test_packaging_check_detects_defects(self):
        from unittest import mock
        Operation = self.install.Operation
        base = Path(tempfile.gettempdir()).resolve() / '.agents' / 'skills'
        bad = [
            Operation(Path('x'), base / 'one' / 'SKILL.md', b'---\nname: other\ndescription: d\n---\nSee `references/missing.md` and `knowledge-base/art-direction.md`\n', 'codex'),
            Operation(Path('x'), base / 'two' / 'SKILL.md', b'---\nname: two\n---\nbody\n', 'codex'),
        ]
        with mock.patch.object(self.install, 'build_operations', return_value=bad):
            problems = '\n'.join(self.check_pack.check_native_packaging('codex'))
        self.assertIn('name does not match its folder', problems)
        self.assertIn('references missing references/missing.md', problems)
        self.assertIn('still names repository path knowledge-base/art-direction.md', problems)
        self.assertIn('two/SKILL.md missing description', problems)


def tree_hashes(root):
    return {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(root.rglob('*')) if p.is_file()}


class WrapperAndRootTests(unittest.TestCase):
    def native_args(self, target):
        return ['--client', 'codex', '--scope', 'project', '--project-root', str(target), '--no-skills']

    def direct_tree(self):
        with tempfile.TemporaryDirectory() as temp:
            result = subprocess.run([sys.executable, str(INSTALLER), *self.native_args(temp)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            return tree_hashes(Path(temp))

    def test_unix_wrapper_matches_python_installer(self):
        bash = shutil.which('bash')
        if not bash:
            self.skipTest('bash is not available')
        with tempfile.TemporaryDirectory() as temp:
            wrapper = (ROOT / 'install.sh').as_posix()
            probe = subprocess.run([bash, '-c', 'command -v python3 || command -v python'], capture_output=True, text=True)
            if probe.returncode != 0:
                self.skipTest('bash cannot find Python 3')
            args = ['--client', 'codex', '--scope', 'project', '--project-root', Path(temp).as_posix(), '--no-skills']
            result = subprocess.run([bash, wrapper, *args], capture_output=True, text=True)
            output = result.stdout + result.stderr
            if result.returncode != 0 and 'Python was not found; run without arguments to install from the Microsoft Store' in output:
                self.skipTest(f'bash wrapper could not run Python here: {result.stderr.strip()[:200]}')
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(tree_hashes(Path(temp)), self.direct_tree())

    def test_windows_wrapper_matches_python_installer(self):
        if os.name != 'nt':
            self.skipTest('Windows only')
        with tempfile.TemporaryDirectory() as temp:
            result = subprocess.run(['cmd', '/c', str(ROOT / 'install.bat'), *self.native_args(temp)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
            self.assertEqual(tree_hashes(Path(temp)), self.direct_tree())

    def test_unicode_and_space_project_root(self):
        with tempfile.TemporaryDirectory(prefix='مشروع café ') as temp:
            result = run_native(temp)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue((Path(temp) / '.agents' / 'skills' / 'design-studio' / 'SKILL.md').is_file())

    def test_missing_and_non_directory_project_root_fail_clearly(self):
        with tempfile.TemporaryDirectory() as temp:
            missing = Path(temp) / 'nope'
            result = run_native(missing)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('does not exist', result.stderr)
            self.assertFalse(missing.exists())
            a_file = Path(temp) / 'file.txt'
            a_file.write_text('x', encoding='utf-8')
            result = run_native(a_file)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('does not exist', result.stderr)

    def test_traversal_in_project_root_is_resolved_before_use(self):
        with tempfile.TemporaryDirectory() as temp:
            inner = Path(temp) / 'a' / 'b'
            inner.mkdir(parents=True)
            odd = f'{inner}{os.sep}..{os.sep}..{os.sep}a'
            result = run_native(odd)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue((Path(temp) / 'a' / '.agents' / 'skills' / 'design-studio' / 'SKILL.md').is_file())
            self.assertFalse((inner / '.agents').exists())


if __name__ == '__main__':
    unittest.main()
