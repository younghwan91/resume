"""check_shared.py 와 check_links.py 의 테스트: python3 scripts/test_checks.py

이력서 문구를 고칠 때 깨지지 않도록 작은 예제 파일로 검사한다.
"""
import pathlib, re, shutil, subprocess, sys, tempfile, unittest

from check_links import links

ROOT = pathlib.Path(__file__).resolve().parent.parent
TITLES = {
    "en": ["Experience", "Education", "Technical Skills", "Publications", "Patent Applications", "Awards"],
    "ko": ["경력", "학력", "기술 스택", "주요 논문", "특허 출원", "수상 경력"],
}


def sample(lang, quant):
    lines = [r"\hypersetup{pdftitle={%s}}" % ("Quant" if quant else "Engineer"),
             r"\newcommand{\resumeItem}[1]{", r"  \needspace{4\baselineskip}\item #1}", r"\begin{document}",
             r"\section{Summary}", "quant summary" if quant else "engineer summary"]
    for title in TITLES[lang]:
        lines += [r"\section{%s}" % title, rf"  \resumeItem{{{title}: 51\% better}}"]
        if title == TITLES[lang][2]:
            skills = [r"\textbf{Programming}: Python", r"\textbf{Optimization}: QP"]
            lines += [skills[1], r"\textbf{Quant Research}: PBO", skills[0]] if quant else skills
    return "\n".join(lines + [r"\end{document}", ""])


class CheckShared(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = pathlib.Path(tmp.name)
        for lang in TITLES:
            for d in (lang, f"quant/{lang}"):
                (self.root / d).mkdir(parents=True)
                (self.root / d / "resume.tex").write_text(sample(lang, d != lang), encoding="utf-8")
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

    def test_allowed_differences_pass_from_any_directory(self):
        self.assertEqual(self.run_check(cwd="/"), (0, ""))

    def test_changed_number_shows_the_line(self):
        self.mutate("quant/en", r"Experience: 51\%", r"Experience: 15\%")
        self.assertCaught("Experience", r"15\%")

    def test_missing_section(self):
        self.mutate("quant/ko", r"\section{학력}", r"\section{교육}")
        self.assertCaught("학력", "quant/ko")

    def test_duplicated_section(self):
        self.mutate("quant/en", r"\section{Experience}", "\\section{Experience}\nstale\n\\section{Experience}")
        self.assertCaught("Experience", "quant/en")

    def test_skill_line_differs(self):
        self.mutate("quant/en", "Programming}: Python", "Programming}: C++")
        self.assertCaught("Technical Skills")

    def test_macro_differs_next_to_a_page_break_hint(self):
        self.mutate("quant/en", r"\item #1", r"\item[X] #1")
        self.assertCaught("preamble")

    def test_comments_and_page_break_hints_may_differ(self):
        self.mutate("quant/en", r"\section{Education}", "    % note\n    \\needspace{8\\baselineskip}\n\\section{Education}")
        self.mutate("quant/en", r"\needspace{4\baselineskip}", r"\needspace{5\baselineskip}")
        self.assertEqual(self.run_check(), (0, ""))


class CheckLinks(unittest.TestCase):
    def test_extraction(self):
        text = r"See https://a.example/x. \href{https://b.example/k\_f}{\underline{b}} [c](https://c.example/한국)"
        self.assertEqual(links(text), {"https://a.example/x", "https://b.example/k_f", "https://c.example/한국"})


class Resumes(unittest.TestCase):
    def test_ffi_ligature_is_split(self):
        # "ffi" 합자는 PDF 텍스트에서 U+FB00 으로 추출된다. \ffi{} 를 쓴다.
        for path in sorted(ROOT.glob("**/resume.tex")):
            text = path.read_text(encoding="utf-8")
            self.assertEqual(re.findall(r"(?m)^(?:\\%|[^%\n])*[A-Za-z]ffi\w*", text), [], path)


if __name__ == "__main__":
    unittest.main()
