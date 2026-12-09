#!/usr/bin/env python3
"""번역 진행 상황을 index.html에 반영합니다. 여러 번 실행해도 결과가 같습니다.

- '한글 번역 진행' 구역(#translation)에 단계별 진행표를 다시 씁니다.
- '스킬별 한글 요약' 표의 스킬 이름이 ko.html의 번역본을 열게 합니다.
- 'Markdown 문서 439개' 목록에서 번역된 파일 옆에 '번역' 링크를 붙입니다.
"""
import html as H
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


def progress_section(plan):
    phases = plan["phases"]
    total = sum(p["total"] for p in phases)
    done = sum(p["done"] for p in phases)
    rows = []
    for p in phases:
        pct = round(p["done"] / p["total"] * 100) if p["total"] else 0
        state = "완료" if p["done"] == p["total"] else ("진행 중" if p["done"] else "대기")
        rows.append(
            f'<tr>\n<td style="white-space:nowrap"><strong>{p["phase"]}단계</strong></td>\n'
            f'<td><strong>{H.escape(p["title"])}</strong><br>{H.escape(p["description"])}</td>\n'
            f'<td style="text-align:right;white-space:nowrap">{p["total"]}개<br><small>{p["chars"] / 10000:.1f}만 자</small></td>\n'
            f'<td><span class="ko-state ko-{["wait", "doing", "done"][(p["done"] > 0) + (p["done"] == p["total"])]}">{state}</span> '
            f'{p["done"]}/{p["total"]}<span class="ko-bar"><span style="width:{pct}%"></span></span></td>\n</tr>'
        )
    return (
        f'{START}\n      <section class="section" id="translation"><h2>한글 번역 진행</h2>\n'
        f'<p>Markdown {total}개를 학습에 중요한 순서대로 8단계로 나눠 한글로 번역합니다. 지금까지 <strong>{done}개</strong>를 번역했습니다. '
        f'번역본은 <a href="ko.html">한글 번역 보기</a>에서 단계·프로젝트별 목록과 검색으로 읽을 수 있고, 아래 '
        f'<a href="#markdown-index">Markdown 문서 목록</a>에서도 번역된 파일 옆의 <strong>번역</strong> 링크로 열 수 있습니다.</p>\n'
        '<div class="table-wrap"><table>\n<thead>\n<tr>\n<th>단계</th>\n<th>대상</th>\n<th style="text-align:right">문서</th>\n<th>진행</th>\n</tr>\n</thead>\n<tbody>\n'
        + "\n".join(rows)
        + f'\n</tbody>\n</table></div>\n<p>단계별 파일 목록과 진행 상태는 <a href="translation-plan.json"><code>translation-plan.json</code></a>에 있습니다.</p>\n      </section>\n{END}\n'
    )


CSS = (
    "    .ko-link, .orig-link { font-size: .75rem; margin-left: .35rem; white-space: nowrap; }\n"
    "    .orig-link { color: var(--muted); }\n"
    "    .ko-link { font-weight: 700; }\n"
    "    .ko-state { display: inline-block; font-size: .75rem; font-weight: 700; padding: 0 .45rem; border-radius: 1rem; margin-right: .3rem; }\n"
    "    .ko-done { background: #d5ecdf; color: #0f5340; } .ko-doing { background: #fbe7d3; color: #7a3b0f; } .ko-wait { background: #eceeec; color: #52625a; }\n"
    "    .ko-bar { display: block; height: .4rem; background: #dfe7e1; border-radius: 1rem; overflow: hidden; margin-top: .3rem; min-width: 6rem; }\n"
    "    .ko-bar > span { display: block; height: 100%; background: var(--accent); }\n"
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

    # 2. 진행표 구역
    html = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n", "", html, flags=re.S)
    anchor = '      <section class="section" id="markdown-index">'
    assert html.count(anchor) == 1
    html = html.replace(anchor, progress_section(plan) + anchor)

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
    html = html.replace('          <a href="skills-ko.html">SKILL.md 한글 번역</a>\n          <a href="#markdown-index">',
                        '          <a href="#translation">한글 번역 진행</a>\n          <a href="#markdown-index">')
    html = html.replace('          <a href="#skills">스킬 104개</a>\n          <a href="#markdown-index">',
                        '          <a href="#skills">스킬 104개</a>\n          <a href="#translation">한글 번역 진행</a>\n          <a href="#markdown-index">')
    html = html.replace('<a href="skills-ko.html">SKILL.md 한글 번역</a>', '<a href="ko.html">한글 번역 보기</a>')
    assert "skills-ko.html" not in html, "예전 링크가 남아 있습니다"

    open(PATH, "w", encoding="utf-8").write(html)
    total = sum(p["total"] for p in plan["phases"])
    ko_links = html.count('class="ko-link"')
    skill_links = html.count('title="GitHub 영어 원문"')
    print(f"번역 {len(done)}/{total}개 반영 · Markdown 목록 행 {n_md}개 · 번역 링크 {ko_links}개 · 스킬 번역 링크 {skill_links}개")


if __name__ == "__main__":
    main()
