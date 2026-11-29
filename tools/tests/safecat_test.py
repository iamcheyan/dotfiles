"""Run from the checkout with python3 tools/tests/safecat_test.py."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / 'safecat.py'
LONG = b'abcd' + b'-fictional-' + b'wxyz'
MASKED = b'abcd********wxyz'
STARS = b'********'


def run(*args, data=b''):
    if not SCRIPT.is_file():
        raise AssertionError('The repository copy of safecat is missing')
    return subprocess.run([sys.executable, '-I', SCRIPT, *args], input=data, capture_output=True)


class SafeCatTest(unittest.TestCase):
    def test_text_masks_credential_but_leaves_other_lines_alone(self):
        field = b'export DEMO_API_KEY' + b'="'
        result = run(data=field + LONG + b'" # note\r\nNAME=hello\r\n')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, field + MASKED + b'" # note\r\nNAME=hello\r\n')

    def test_json_masks_escaped_value_but_not_token_limit(self):
        prefix = b'{"apiKey": "'
        suffix = b'", "max_tokens": 512}'
        result = run(data=prefix + b'abcd\\\"fictional-wxyz' + suffix)
        self.assertEqual(result.stdout, prefix + MASKED + suffix)

    def test_yaml_full_mode_masks_doubled_quotes(self):
        prefix = b'  api_key: '
        result = run('--full', data=prefix + b"'fictional''value' # note\n")
        self.assertEqual(result.stdout, prefix + b"'********' # note\n")

    def test_dotenv_masks_all_values_and_preserves_standalone_comments(self):
        header = b'  # Section heading\r\n'
        payload = header + b'export SETTING="' + LONG + b'" # inline\r\nOTHER=demo\r\nEMPTY=\r\n'
        expected = header + b'export SETTING="' + MASKED + b'"\r\nOTHER=********\r\nEMPTY=\r\n'
        with tempfile.TemporaryDirectory() as directory:
            for name in ('.env', '.env.local', 'app.env'):
                with self.subTest(name=name):
                    path = Path(directory) / name
                    path.write_bytes(payload)
                    result = run(path)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertEqual(result.stdout, expected)
                    self.assertEqual(path.read_bytes(), payload)

    def test_full_env_mode_hides_comments_and_values(self):
        result = run('--env', '--full', data=b'# Heading\nSETTING=' + LONG + b' # inline\n')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, b'# ********\nSETTING=********\n')

    def test_dotenv_masks_commented_assignments_and_quoted_continuations(self):
        data = (b'# DISABLED=' + LONG + b'\nVALUE="first line\n# still part of the value\n'
                b'LOOKS_LIKE_A_FIELD=fictional"\n# Next section\n')
        result = run('--env', data=data)
        self.assertEqual(result.stdout, b'# DISABLED=********\nVALUE=********\n********\n********\n# Next section\n')

    def test_dotenv_masks_backslash_continuations_and_composite_values(self):
        data = b'VAR="quoted"unquoted\nNEXT=fictional\\\nANOTHER_FIELD=continuation\nEND=demo\n'
        result = run('--env', data=data)
        self.assertEqual(result.stdout, b'VAR=********\nNEXT=********\n********\nEND=********\n')

    def test_dotenv_masks_non_assignments(self):
        result = run('--env', data=b'not an assignment\n\n')
        self.assertEqual(result.stdout, STARS + b'\n\n')

    def test_multiple_files_and_stdin(self):
        with tempfile.TemporaryDirectory() as directory:
            first = Path(directory) / 'first file.env'
            last = Path(directory) / 'last'
            first.write_bytes(b'SETTING=demo\n')
            last.write_bytes(b'unchanged')
            result = run(first, '-', last, data=b'NOTE=\xff\r\n')
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout, b'SETTING=********\nNOTE=\xff\r\nunchanged')

    def test_read_error_is_nonzero(self):
        with tempfile.TemporaryDirectory() as directory:
            result = run(Path(directory) / 'missing')
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(result.stdout, b'')


if __name__ == '__main__':
    unittest.main()
