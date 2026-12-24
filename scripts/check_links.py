"""이력서와 README 의 링크가 없어졌는지(404·410) 검사한다. 차단·시간 초과는 경고만 한다."""
import pathlib, re, sys, urllib.error, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent
FILES = ["README.md", "en/resume.tex", "ko/resume.tex", "quant/en/resume.tex", "quant/ko/resume.tex"]


def links(text):
    """본문에서 URL 을 뽑는다. LaTeX 이스케이프(\\_ \\% \\# \\&)를 풀고 문장 끝 부호는 뗀다."""
    found = re.findall(r"https?://[^\s})>\"\]]+", text)
    return {re.sub(r"\\([_%#&])", r"\1", url).rstrip(".,;:") for url in found}


def status(url):
    url = urllib.parse.quote(url, safe=":/?#[]@!$&'()*+,;=%~")
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            return response.status
    except urllib.error.HTTPError as error:
        return error.code
    except OSError as error:
        return f"unreachable ({error})"


def main():
    where = {}
    for name in FILES:
        for url in links((ROOT / name).read_text(encoding="utf-8")):
            where.setdefault(url, []).append(name)
    with ThreadPoolExecutor(8) as pool:
        results = dict(zip(where, pool.map(status, where)))
    for url, code in results.items():
        if code != 200:
            print(f"{'DEAD' if code in (404, 410) else 'warning'}: {code} {url} ({', '.join(where[url])})")
    print(f"{len(results)} links checked")
    return any(code in (404, 410) for code in results.values())


if __name__ == "__main__":
    sys.exit(main())
