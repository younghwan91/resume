"""엔지니어판과 퀀트판에서 같아야 하는 부분이 같은지 검사한다.

경력·학력·논문·특허·수상 본문, 기술 섹션(줄 순서와 Quant Research 줄은 달라도 된다), 프리앰블(PDF 제목 제외).
"""
import difflib, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SHARED = {
    "en": ["Experience", "Education", "Publications", "Patent Applications", "Awards"],
    "ko": ["경력", "학력", "주요 논문", "특허 출원", "수상 경력"],
}
SKILLS = {"en": "Technical Skills", "ko": "기술 스택"}


def load(name):
    """(프리앰블, [(섹션 제목, 본문)]) — 주석과 쪽 나눔 힌트는 무시한다."""
    text = (ROOT / name).read_text(encoding="utf-8")
    text = re.sub(r"(?m)^[ \t]*%.*\n|\\needspace\{[^}]*\}", "", text)
    text = re.sub(r"(?m)^[ \t]*\n", "", text)
    preamble, body = text.split(r"\begin{document}", 1)
    parts = re.split(r"(?m)^\\section\{", body.split(r"\end{document}")[0])[1:]
    return preamble, [(p.split("}", 1)[0], p.strip()) for p in parts]


def find(name, sections, title):
    hits = [body for t, body in sections if t.startswith(title)]
    if len(hits) != 1:
        print(f"{name}: section '{title}' found {len(hits)} times, expected once")
        return None
    return hits[0]


def same(what, lang, a, b):
    if a == b:
        return True
    print(f"MISMATCH: {what} differs")
    print(*difflib.unified_diff(a.splitlines(), b.splitlines(), f"{lang}/", f"quant/{lang}/", "", "", 0, ""), sep="\n")
    return False


ok = True
for lang, titles in SHARED.items():
    files = f"{lang}/resume.tex", f"quant/{lang}/resume.tex"
    (pre_e, eng), (pre_q, quant) = map(load, files)
    pre_e, pre_q = (re.sub(r"pdftitle=\{.*?\}", "", p) for p in (pre_e, pre_q))
    ok &= same(f"{lang} preamble", lang, pre_e, pre_q)
    for title in titles + [SKILLS[lang]]:
        e, q = find(files[0], eng, title), find(files[1], quant, title)
        if e is None or q is None:
            ok = False
            continue
        if title == SKILLS[lang]:
            e, q = ("\n".join(sorted(l for l in s.splitlines() if r"\textbf{Quant Research}" not in l)) for s in (e, q))
        ok &= same(f"{lang} section '{title}'", lang, e, q)
sys.exit(0 if ok else 1)
