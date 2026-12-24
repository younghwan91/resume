"""check_shared.py 가 실제 이력서 사본의 변형을 잡아내는지 검사한다: python3 scripts/test_check_shared.py"""
import pathlib, re, shutil, subprocess, sys, tempfile, unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
EDITIONS = ["en", "ko", "quant/en", "quant/ko"]


class CheckShared(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = pathlib.Path(tmp.name)
        for d in EDITIONS:
            (self.root / d).mkdir(parents=True)
            shutil.copy(ROOT / d / "resume.tex", self.root / d)
        (self.root / "scripts").mkdir()
        shutil.copy(ROOT / "scripts/check_shared.py", self.root / "scripts")

    def mutate(self, edition, old, new):
        path = self.root / edition / "resume.tex"
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1), encoding="utf-8")

    def run_check(self, cwd=None):
        p = subprocess.run([sys.executable, self.root / "scripts/check_shared.py"],
                           cwd=cwd or self.root, capture_output=True, text=True)
        self.assertEqual(p.stderr, "")
        return p.returncode, p.stdout

    def assertCaught(self, *expected):
        code, out = self.run_check()
        self.assertEqual(code, 1, out)
        for text in expected:
            self.assertIn(text, out)

    def test_current_files_pass_from_any_directory(self):
        self.assertEqual(self.run_check(cwd="/"), (0, ""))

    def test_changed_number_shows_the_line(self):
        self.mutate("quant/en", r"\textbf{51\%} by solving", r"\textbf{15\%} by solving")
        self.assertCaught("Experience", r"15\%")

    def test_missing_section(self):
        self.mutate("quant/ko", r"\section{학력}", r"\section{교육}")
        self.assertCaught("학력", "quant/ko")

    def test_duplicated_section(self):
        self.mutate("quant/en", r"\section{Experience}", "\\section{Experience}\nstale\n\\section{Experience}")
        self.assertCaught("Experience", "quant/en")

    def test_skill_line_differs(self):
        self.mutate("quant/en", "Python, C/C++, SQL, MATLAB", "Python, C/C++")
        self.assertCaught("Technical Skills")

    def test_macro_differs(self):
        self.mutate("quant/en", r"\newcommand{\resumeItem}[1]{\item\small{{#1\vspace{-2pt}}}}",
                    r"\newcommand{\resumeItem}[1]{}")
        self.assertCaught("preamble")

    def test_comments_and_page_break_hints_may_differ(self):
        self.mutate("quant/en", r"    \needspace{6\baselineskip}" + "\n    \\resumeSubheading",
                    "    % note\n    \\needspace{8\\baselineskip}\n    \\resumeSubheading")
        self.assertEqual(self.run_check(), (0, ""))

    def test_ffi_ligature_is_split(self):
        # "ffi" 합자는 PDF 텍스트에서 U+FB00 으로 추출된다. \\ffi{} 를 쓴다.
        for d in EDITIONS:
            text = (ROOT / d / "resume.tex").read_text(encoding="utf-8")
            self.assertEqual(re.findall(r"(?m)^[^%\n]*[A-Za-z]ffi\w*", text), [], d)


if __name__ == "__main__":
    unittest.main()
