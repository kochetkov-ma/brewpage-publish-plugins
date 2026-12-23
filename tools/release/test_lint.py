"""Test of lint.py on a changed clone of this checkout. No network."""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LINT = 'tools/release/lint.py'
SKILLS = ('.sourcecraft/skills/brewpage-publish/SKILL.md', 'skills/brewpage-publish/SKILL.md')


class LintTest(unittest.TestCase):
    def test_GIVEN_old_pins_in_code_host_skills_WHEN_lint_runs_THEN_it_fails_and_names_both_files(self):
        with tempfile.TemporaryDirectory() as work:
            clone = Path(work, 'clone')
            subprocess.run(['git', 'clone', '-q', str(ROOT), str(clone)], check=True, capture_output=True)
            # The clone holds committed files; the lint under test is the working one.
            shutil.copyfile(ROOT / LINT, clone / LINT)
            for path in SKILLS:
                with open(clone / path, 'a', encoding='utf-8') as skill:
                    skill.write('\nnpx -y brewpage-mcp@1.0.0\n')
            result = subprocess.run([sys.executable, '-B', LINT], cwd=clone, capture_output=True, text=True)
        self.assertEqual((1, ''.join(f'{path}: old pin brewpage-mcp@1.0.0\n' for path in SKILLS)), (result.returncode, result.stdout),
                         'lint must report exactly the two old pins; stderr: ' + result.stderr)


if __name__ == '__main__':
    unittest.main()
