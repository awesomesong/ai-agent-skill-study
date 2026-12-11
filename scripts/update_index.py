#!/usr/bin/env python3
"""번역 진행 상황을 index.html에 반영합니다. 여러 번 실행해도 결과가 같습니다.

- 예전에 넣던 '한글 번역 진행' 구역(#translation)과 메뉴 링크를 지웁니다.
- '스킬별 한글 요약' 표의 스킬 이름이 ko.html의 번역본을 열게 합니다.
- 'Markdown 문서 439개' 목록에서 번역된 파일 옆에 '번역' 링크를 붙입니다.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from translation_plan import PROJECTS, ROOT, scan, write_plan  # noqa: E402

PATH = os.path.join(ROOT, "index.html")
START, END = "<!-- translation:start -->", "<!-- translation:end -->"


def project_of(url):
    for pid, (_, base) in PROJECTS.items():
        if url.startswith(base):
            return pid, url[len(base):]
    return None, None


CSS = (
    "    .ko-link, .orig-link { font-size: .8rem; margin-left: .4rem; white-space: nowrap; }\n"
    "    .orig-link { color: var(--muted); }\n"
    "    .ko-link { font-weight: 600; }\n"
)


def main():
    files = scan()
    plan = write_plan(files)
    done = {(f["project"], f["path"]) for f in files if f["done"]}
    html = open(PATH, encoding="utf-8").read()

    # 1. CSS: 이전 버전의 .orig-link 한 줄을 지우고 새 규칙 묶음으로 바꿉니다.
    html = re.sub(r"    /\* ko:start \*/\n.*?    /\* ko:end \*/\n", "", html, flags=re.S)
    html = re.sub(r"    \.orig-link \{[^\n]*\}\n", "", html)
    html = html.replace("    .disclosure > .table-wrap {", "    /* ko:start */\n" + CSS + "    /* ko:end */\n    .disclosure > .table-wrap {", 1)

    # 2. 진행표 구역은 쓰지 않습니다. 예전 결과가 남아 있으면 지웁니다.
    html = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n", "", html, flags=re.S)

    # 3. 스킬 표: GitHub 원문 형태, 예전 skills-ko.html 형태 모두 처리
    def skill_row(m):
        url, name = m.group("url"), m.group("name")
        pid, rel = project_of(url)
        if pid and (pid, rel) in done:
            return (f'<td><a href="ko.html#{pid}/{rel}" title="한글 번역 보기">{name}</a>'
                    f' <a class="orig-link" href="{url}" title="GitHub 영어 원문">원문</a></td>')
        return f'<td><a href="{url}">{name}</a></td>'

    html = re.sub(r'^<td><a href="(?:skills-ko|ko)\.html#[^"]*" title="한글 번역 보기">(?P<name>[^<]*)</a>'
                  r' <a class="orig-link" href="(?P<url>[^"]*)" title="GitHub 영어 원문">원문</a></td>$', skill_row, html, flags=re.M)
    html = re.sub(r'^<td><a href="(?P<url>https://github\.com/[^"]*/SKILL\.md)">(?P<name>[^<]*)</a></td>$', skill_row, html, flags=re.M)

    # 4. Markdown 목록: 번역 링크를 지웠다가 다시 붙입니다.
    html = re.sub(r' <a class="ko-link" href="ko\.html#[^"]*" title="한글 번역 보기">번역</a>', "", html)

    def md_row(m):
        url = m.group(1)
        pid, rel = project_of(url)
        if pid and (pid, rel) in done:
            return m.group(0)[:-len("</td>")] + f' <a class="ko-link" href="ko.html#{pid}/{rel}" title="한글 번역 보기">번역</a></td>'
        return m.group(0)

    html, n_md = re.subn(r'^<td><a href="(https://github\.com/[^"]*)"><code>[^<]*</code></a></td>$', md_row, html, flags=re.M)

    # 5. 안내 문구와 메뉴
    html = html.replace('<a href="skills-ko.html">SKILL.md 한글 번역</a>이 열리고',
                        '<a href="ko.html">한글 번역</a>이 열리고')
    html = html.replace('          <a href="skills-ko.html">SKILL.md 한글 번역</a>\n', '')
    html = html.replace('          <a href="#translation">한글 번역 진행</a>\n', '')
    html = html.replace('<a href="skills-ko.html">SKILL.md 한글 번역</a>', '<a href="ko.html">한글 번역 보기</a>')
    assert "skills-ko.html" not in html, "예전 링크가 남아 있습니다"

    open(PATH, "w", encoding="utf-8").write(html)
    total = sum(p["total"] for p in plan["phases"])
    ko_links = html.count('class="ko-link"')
    skill_links = html.count('title="GitHub 영어 원문"')
    print(f"번역 {len(done)}/{total}개 반영 · Markdown 목록 행 {n_md}개 · 번역 링크 {ko_links}개 · 스킬 번역 링크 {skill_links}개")


if __name__ == "__main__":
    main()
