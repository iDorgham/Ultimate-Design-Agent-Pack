"""Integration regressions for the merged Arabic and installer lifecycle changes."""
import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import install


class ArabicInstallerIntegrationTests(unittest.TestCase):
    def run_main(self, arguments, failed=False):
        report = install.Report()
        if failed:
            report.failed.append((Path('blocked.txt'), 'test failure'))
        stream = io.StringIO()
        with contextlib.redirect_stdout(stream), contextlib.redirect_stderr(stream), \
                patch.object(install, 'build_operations', return_value=[]), \
                patch.object(install, 'apply_operations', return_value=report), \
                patch.object(install, 'install_arabic_skill') as arabic:
            result = install.main(arguments)
        return result, stream.getvalue(), arabic.call_args_list

    def test_portable_summary_succeeds_and_dispatches_none(self):
        with tempfile.TemporaryDirectory() as directory:
            result, output, calls = self.run_main(['--dir', directory, '--no-skills'])
        self.assertEqual(result, 0)
        self.assertEqual(output.count('Files planned/copied:'), 1)
        self.assertIn('Files planned/copied: 0; skipped: 0', output)
        self.assertEqual(len(calls), 1)
        self.assertIsNone(calls[0].args[1])

    def test_native_dispatches_client_string_not_argparse_list(self):
        with tempfile.TemporaryDirectory() as directory:
            result, _, calls = self.run_main(['--client', 'codex', '--scope', 'project',
                                             '--project-root', directory, '--no-skills'])
        self.assertEqual(result, 0)
        self.assertEqual([call.args[1] for call in calls], ['codex'])

    def test_multi_client_dispatch_is_deduplicated_and_ordered(self):
        with tempfile.TemporaryDirectory() as directory:
            result, _, calls = self.run_main(['--client', 'claude', '--client', 'codex',
                                             '--client', 'claude', '--scope', 'project',
                                             '--project-root', directory, '--dry-run', '--no-skills'])
        self.assertEqual(result, 0)
        self.assertEqual([call.args[1] for call in calls], ['claude', 'codex'])
        self.assertTrue(all(call.args[2] is True for call in calls))

    def test_explicit_skip_never_calls_upstream_setup(self):
        with tempfile.TemporaryDirectory() as directory:
            result, _, calls = self.run_main(['--dir', directory, '--no-arabic', '--no-skills'])
        self.assertEqual(result, 0)
        self.assertEqual(calls, [])

    def test_copy_failure_does_not_start_optional_third_party_setup(self):
        with tempfile.TemporaryDirectory() as directory:
            result, output, calls = self.run_main(['--dir', directory, '--no-skills'], failed=True)
        self.assertEqual(result, 1)
        self.assertIn('FAILED (1)', output)
        self.assertEqual(calls, [])

    def test_no_arabic_install_for_noninteractive_run_without_yes(self):
        with patch.object(install.sys.stdin, 'isatty', return_value=False), \
                contextlib.redirect_stdout(io.StringIO()), \
                patch('builtins.input', side_effect=AssertionError('must not prompt')):
            self.assertFalse(install.confirm_arabic_install(['npx', 'pinned-package'], False))


if __name__ == '__main__':
    unittest.main()
