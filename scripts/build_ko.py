#!/usr/bin/env python3
"""ko/ 아래의 한글 번역본을 모두 모아 ko.html 한 파일로 만듭니다.

사용법: python3 scripts/build_ko.py
번역 단계와 순서는 scripts/translation_plan.py를 따릅니다.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from translation_plan import PHASES, PROJECTS, ROOT, scan, write_plan  # noqa: E402

OUT = os.path.join(ROOT, "ko.html")
# 번역본과 따로 두는 쉬운 설명. 문서 id와 같은 경로의 .md가 있으면 번역 위에 붙입니다.
EASY = os.path.join(ROOT, "notes", "easy")


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n?", text, re.S)
    if not m:
        return {}, text
    meta, key = {}, None
    for line in m.group(1).splitlines():
        km = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if km:
            key = km.group(1)
            meta[key] = km.group(2).strip()
        elif key and line.startswith((" ", "\t")):
            meta[key] = (meta[key] + " " + line.strip()).strip()
    for k, v in meta.items():
        v = v.lstrip(">|-").strip()
        if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
            v = v[1:-1]
        meta[k] = v
    return meta, text[m.end():]


def title_of(meta, body, path):
    if meta.get("name"):
        return meta["name"]
    m = re.search(r"^#\s+(.+)$", body, re.M)
    if m:
        return re.sub(r"[*`]", "", m.group(1)).strip()
    return os.path.basename(path)


def github_anchors(text):
    """원문 제목들의 GitHub 앵커(#essential-checks 등)를 순서대로 돌려줍니다."""
    _, body = frontmatter(text)
    body = re.sub(r"^\s*(```|~~~).*?^\s*\1[^\n]*$", "", body, flags=re.S | re.M)
    seen, out = {}, []
    for m in re.finditer(r"^#{1,6}\s+(.*?)\s*#*\s*$", body, re.M):
        t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", m.group(1))
        t = re.sub(r"<[^>]+>", "", t).lower()
        t = re.sub(r"[^\w\- ]", "", t).replace(" ", "-")
        n = seen.get(t, 0)
        seen[t] = n + 1
        out.append(t if n == 0 else f"{t}-{n}")
    return out


def main():
    files = scan()
    plan = write_plan(files)
    docs = []
    for f in files:
        if not f["done"]:
            continue
        text = open(f["dest"], encoding="utf-8").read()
        meta, body = frontmatter(text)
        easy_path = os.path.join(EASY, f["project"], f["path"])
        easy = open(easy_path, encoding="utf-8").read() if os.path.exists(easy_path) else ""
        docs.append({
            "id": f"{f['project']}/{f['path']}",
            "project": f["project"],
            "projectName": PROJECTS[f["project"]][0],
            "phase": f["phase"],
            "title": title_of(meta, body, f["path"]),
            "description": meta.get("description", ""),
            "meta": list(meta.items()),
            "lines": text.count("\n") + (0 if text.endswith("\n") else 1),
            "size": len(text.encode("utf-8")),
            "path": f["path"],
            "md": os.path.relpath(f["dest"], ROOT),
            "original": f["original"],
            "body": body,
            "easy": easy,
            "easyMd": os.path.relpath(easy_path, ROOT) if easy else "",
            "anchors": github_anchors(open(f["source"], encoding="utf-8").read()),
        })
    data = {
        "docs": docs,
        "phases": plan["phases"],
        "bases": {pid: base for pid, (_, base) in PROJECTS.items()},
    }
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    open(OUT, "w", encoding="utf-8").write(TEMPLATE.replace("__DATA__", payload))
    total = sum(p["total"] for p in plan["phases"])
    print(f"번역본 {len(docs)}/{total}개 → ko.html")


TEMPLATE = r"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>에이전트 스킬 문서 한글 번역</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<style>
  :root {
    color-scheme: light;
    --bg: #fff; --subtle: #f9fafb; --fill: #f2f4f6; --ink: #191f28; --text: #333d4b; --muted: #6b7684;
    --line: #e5e8eb; --accent: #1b64da; --accent-soft: #e8f3ff; --focus: #1b64da; --folder: #5b9be6;
    --mono: ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, monospace;
    font-family: "Pretendard Variable", Pretendard, -apple-system, BlinkMacSystemFont, "Apple SD Gothic Neo", "Malgun Gothic", sans-serif;
    font-size: 16px; line-height: 1.8; -webkit-font-smoothing: antialiased;
  }
  *, *::before, *::after { box-sizing: border-box; }
  body { margin: 0; background: var(--bg); color: var(--text); word-break: keep-all; overflow-wrap: break-word; }
  a { color: var(--accent); text-decoration: none; }
  a:hover { text-decoration: underline; text-underline-offset: .2em; }
  :where(a, button, input, select, summary):focus-visible { outline: 2px solid var(--focus); outline-offset: 2px; border-radius: .25rem; }
  .shell { display: grid; grid-template-columns: 20rem minmax(0, 1fr); min-height: 100vh; }

  /* 왼쪽: 저장소 파일 트리 */
  .files { position: sticky; top: 0; height: 100vh; display: flex; flex-direction: column; border-right: 1px solid var(--line); }
  .files-head { display: grid; gap: .5rem; padding: 1rem 1rem .85rem; border-bottom: 1px solid var(--line); }
  .files-title { display: flex; align-items: baseline; justify-content: space-between; }
  .files-title strong { font-size: 1rem; color: var(--ink); }
  .home { font-size: .8rem; color: var(--muted); }
  #q, #proj { width: 100%; padding: .45rem .7rem; border: 1px solid var(--line); border-radius: .5rem; font: inherit; font-size: .875rem; background: var(--bg); color: var(--ink); }
  #proj { font-weight: 600; }
  #q:focus, #proj:focus { border-color: var(--accent); outline: none; box-shadow: 0 0 0 3px var(--accent-soft); }
  #nav { flex: 1; overflow-y: auto; padding: .5rem .5rem 2rem; }
  .tree, .tree ul { list-style: none; margin: 0; padding: 0; }
  .tree summary, .tree a { position: relative; display: flex; align-items: center; gap: .45rem; min-height: 2rem; padding-right: .5rem;
    border-radius: .375rem; color: var(--text); font-size: .875rem; line-height: 1.3; cursor: pointer; }
  .tree summary { list-style: none; padding-left: calc(var(--d) * 1rem + .35rem); }
  .tree summary::-webkit-details-marker { display: none; }
  .tree summary::before { content: ""; flex: none; width: .4rem; height: .4rem; margin: 0 .2rem 0 .1rem;
    border-right: 1.5px solid var(--muted); border-bottom: 1.5px solid var(--muted); transform: rotate(-45deg); transition: transform .12s; }
  .tree details[open] > summary::before { transform: rotate(45deg) translate(-2px, -1px); }
  .tree a { padding-left: calc(var(--d) * 1rem + 1.6rem); }
  .tree summary:hover, .tree a:hover { background: var(--fill); text-decoration: none; }
  .tree span { min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .ico { flex: none; width: 1rem; height: 1rem; }
  .tree summary .ico { fill: var(--folder); }
  .tree a .ico { color: var(--muted); }
  .tree a[aria-current="page"] { background: var(--fill); color: var(--ink); font-weight: 600; }
  .tree a[aria-current="page"]::before { content: ""; position: absolute; left: -.4rem; top: .4rem; bottom: .4rem; width: 3px; border-radius: 2px; background: var(--accent); }
  .empty { color: var(--muted); font-size: .875rem; padding: .5rem; }

  /* 오른쪽: 경로, 파일 상자, 본문 */
  main { min-width: 0; padding: 1.25rem clamp(1rem, 3vw, 2.25rem) 5rem; }
  article { max-width: 64rem; }
  .crumbs { display: flex; flex-wrap: wrap; align-items: center; gap: .3rem; margin: 0 0 1rem; font-size: 1.1rem; line-height: 1.5; }
  .crumbs .sep { color: var(--muted); }
  .crumbs .dir { color: var(--accent); font-weight: 500; }
  .crumbs strong { color: var(--ink); font-weight: 600; }
  .copy { display: inline-flex; align-items: center; margin-left: .25rem; padding: .3rem; border: 0; border-radius: .375rem; background: none; color: var(--muted); cursor: pointer; }
  .copy:hover { background: var(--fill); color: var(--ink); }
  .copy .ico { width: 1rem; height: 1rem; }
  .file { border: 1px solid var(--line); border-radius: .75rem; overflow: hidden; }
  .file-head { display: flex; flex-wrap: wrap; align-items: center; gap: .5rem 1rem; padding: .6rem .75rem; background: var(--subtle); border-bottom: 1px solid var(--line); }
  .tabs { display: flex; padding: 2px; border-radius: .5rem; background: var(--fill); }
  .tab { padding: .25rem .85rem; border-radius: .4rem; font-size: .85rem; font-weight: 600; color: var(--muted); }
  .tab:hover { color: var(--ink); text-decoration: none; }
  .tab.on { background: var(--bg); color: var(--ink); box-shadow: 0 0 0 1px var(--line); }
  .file-info { font-family: var(--mono); font-size: .8rem; color: var(--muted); }
  .file-title { font-weight: 600; color: var(--ink); font-size: .9rem; }
  .phase-tag { margin-left: auto; font-size: .8rem; color: var(--muted); }
  .file-body { padding: 2rem clamp(1rem, 4vw, 2.75rem) 2.5rem; }

  .doc { font-size: 1.0625rem; }
  .doc > :first-child { margin-top: 0; }
  .doc h1, .doc h2, .doc h3, .doc h4 { color: var(--ink); line-height: 1.4; letter-spacing: -.02em; }
  .doc h1 { font-size: 2rem; margin: 2rem 0 1rem; padding-bottom: .4rem; border-bottom: 1px solid var(--line); }
  .doc h2 { font-size: 1.5rem; margin: 2.5rem 0 1rem; padding-bottom: .4rem; border-bottom: 1px solid var(--line); }
  .doc h3 { font-size: 1.2rem; margin-top: 2rem; } .doc h4 { font-size: 1rem; }
  .doc strong { color: var(--ink); font-weight: 650; }
  .doc code { font-family: var(--mono); font-size: .86em; background: var(--fill); color: var(--ink); padding: .15em .4em; border-radius: .375rem; }
  .doc pre { background: var(--subtle); border: 1px solid var(--line); padding: 1rem 1.25rem; border-radius: .75rem; overflow-x: auto; line-height: 1.6; }
  .doc pre code { background: none; padding: 0; color: var(--ink); font-size: .84rem; }
  .doc blockquote { margin: 1.25rem 0; padding: .25rem 1rem; border-left: 3px solid var(--line); color: var(--muted); }
  .doc table { border-collapse: collapse; width: 100%; margin: 1.25rem 0; font-size: .9rem; line-height: 1.6; display: block; overflow-x: auto; }
  .doc th, .doc td { border: 1px solid var(--line); padding: .55rem .75rem; vertical-align: top; text-align: left; }
  .doc th { background: var(--subtle); font-weight: 600; color: var(--ink); }
  /* SKILL.md 머리말: GitHub처럼 키·값 표로 */
  .doc table.fm { display: table; margin: 0 0 2rem; font-size: .95rem; }
  .doc .fm th { width: 1%; white-space: nowrap; text-align: center; vertical-align: middle; background: var(--bg); padding: .7rem 1.25rem; }
  .doc .fm td { padding: .7rem 1rem; }
  .doc li + li { margin-top: .35rem; }
  .doc hr { border: 0; border-top: 1px solid var(--line); margin: 2.5rem 0; }
  .doc img { max-width: 100%; }
  .doc input[type=checkbox] { margin-right: .4rem; }
  .bar { height: .375rem; background: var(--line); border-radius: 1rem; overflow: hidden; min-width: 5rem; margin-top: .4rem; }
  .bar span { display: block; height: 100%; background: var(--accent); }
  /* 학습용 설명: 파일 상자 위에 따로 둡니다 */
  .easy { background: var(--subtle); border: 1px solid var(--line); border-radius: .75rem; padding: .25rem 1.5rem 1rem; margin-bottom: 1rem; }
  .easy > summary { cursor: pointer; font-weight: 600; color: var(--ink); padding: .9rem 0 .5rem; }
  .easy > summary small { font-weight: 400; color: var(--muted); margin-left: .4rem; }
  .easy .doc { font-size: 1rem; }
  .easy .doc h3 { margin-top: 1.5rem; }
  @media (max-width: 56rem) {
    .shell { grid-template-columns: 1fr; }
    .files { position: static; height: auto; max-height: 45vh; border-right: 0; border-bottom: 1px solid var(--line); }
    .phase-tag { margin-left: 0; }
  }
</style>
</head>
<body>
<div class="shell">
  <aside class="files">
    <div class="files-head">
      <div class="files-title"><strong>파일</strong><a class="home" href="index.html">← 가이드로 돌아가기</a></div>
      <select id="proj" aria-label="프로젝트">
        <option value="">모든 프로젝트</option>
        <option value="agent-skills">Agent Skills</option>
        <option value="superpowers">Superpowers</option>
        <option value="pstack">pstack</option>
      </select>
      <input id="q" type="search" placeholder="파일 찾기 (제목·경로·설명)" aria-label="문서 검색">
    </div>
    <nav id="nav" aria-label="번역 문서 파일 트리"></nav>
  </aside>
  <main id="main"><article id="view"></article></main>
</div>
<script id="data" type="application/json">__DATA__</script>
<script>
const DATA = JSON.parse(document.getElementById('data').textContent);
const DOCS = DATA.docs;
const byId = new Map(DOCS.map(d => [d.id, d]));
let current = null;

function esc(s) {
  return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}

// 문서 안의 상대 경로 링크: 번역본이 있으면 번역본으로, 없으면 GitHub 원문으로 보냅니다.
let headingNo = 0;
function resolveHref(u) {
  if (/^(https?:|mailto:)/.test(u) || !current) return u;
  if (u.startsWith('#')) return 'anchor:' + u.slice(1);
  const [pathPart, anchor] = u.split('#');
  const parts = (current.path.split('/').slice(0, -1).join('/') + '/' + pathPart).split('/');
  const out = [];
  for (const p of parts) {
    if (!p || p === '.') continue;
    if (p === '..') out.pop(); else out.push(p);
  }
  const rel = out.join('/');
  const id = current.project + '/' + rel;
  if (byId.has(id)) return '#' + id;
  return DATA.bases[current.project] + rel + (anchor ? '#' + anchor : '');
}

function inline(s) {
  const codes = [];
  s = s.replace(/(`+)([\s\S]*?[^`])\1(?!`)/g, (_, t, c) => { codes.push(c.trim()); return '\u0000' + (codes.length - 1) + '\u0000'; });
  s = esc(s);
  s = s.replace(/!\[([^\]]*)\]\(([^)\s]+)[^)]*\)/g, (_, a, u) => '<img alt="' + a + '" src="' + resolveHref(u.replace(/&amp;/g, '&')).replace('/blob/', '/raw/') + '">');
  s = s.replace(/\[([^\]]+)\]\(([^)\s]+)(?:\s+&quot;[^)]*&quot;)?\)/g, (_, t, u) => {
    const h = resolveHref(u.replace(/&amp;/g, '&'));
    if (h.startsWith('anchor:')) return '<a href="#" data-anchor="' + esc(decodeURIComponent(h.slice(7)).toLowerCase()) + '">' + t + '</a>';
    const ext = /^https?:/.test(h);
    return '<a href="' + esc(h) + '"' + (ext ? ' target="_blank" rel="noopener"' : '') + '>' + t + '</a>';
  });
  s = s.replace(/&lt;(https?:\/\/[^&\s]+)&gt;/g, '<a href="$1" target="_blank" rel="noopener">$1</a>');
  s = s.replace(/\*\*((?:[^*]|\*(?!\*))+?)\*\*/g, '<strong>$1</strong>').replace(/__([^_]+?)__/g, '<strong>$1</strong>');
  s = s.replace(/(^|[^*\w])\*([^*\s][^*]*?)\*(?!\*)/g, '$1<em>$2</em>');
  s = s.replace(/~~([^~]+)~~/g, '<del>$1</del>');
  return s.replace(/\u0000(\d+)\u0000/g, (_, i) => '<code>' + esc(codes[+i]) + '</code>');
}

function splitRow(line) {
  let l = line.trim().replace(/^\|/, '').replace(/\|$/, '');
  const cells = []; let cur = '', tick = false;
  for (let i = 0; i < l.length; i++) {
    const c = l[i];
    if (c === '`') tick = !tick;
    if (c === '\\' && l[i + 1] === '|') { cur += '|'; i++; continue; }
    if (c === '|' && !tick) { cells.push(cur.trim()); cur = ''; continue; }
    cur += c;
  }
  cells.push(cur.trim());
  return cells;
}

const listRe = /^(\s*)([-*+]|\d+[.)])\s+(.*)$/;
function render(md) {
  const lines = md.replace(/\r\n?/g, '\n').split('\n');
  let out = '', i = 0;
  const isBlank = l => /^\s*$/.test(l);
  while (i < lines.length) {
    const line = lines[i];
    if (isBlank(line)) { i++; continue; }
    let m;
    if ((m = line.match(/^(\s*)(```+|~~~+)\s*([\w+-]*)/))) {
      const fence = m[2], ind = m[1].length; const buf = []; i++;
      const isClose = l => { const c = l.match(/^(\s*)(`+|~+)\s*$/); return c && c[2][0] === fence[0] && c[2].length >= fence.length && c[1].length - ind <= 3; };
      while (i < lines.length && !isClose(lines[i])) { buf.push(lines[i].slice(Math.min(ind, lines[i].search(/\S|$/)))); i++; }
      i++;
      out += '<pre><code' + (m[3] ? ' data-lang="' + esc(m[3]) + '"' : '') + '>' + esc(buf.join('\n')) + '</code></pre>';
      continue;
    }
    if ((m = line.match(/^(#{1,6})\s+(.*?)\s*#*\s*$/))) {
      const n = m[1].length;
      const slug = current && current.anchors ? current.anchors[headingNo] : '';
      headingNo++;
      const kslug = m[2].replace(/\[([^\]]*)\]\([^)]*\)/g, '$1').replace(/<[^>]+>/g, '').toLowerCase()
        .replace(/[^\p{L}\p{N}_\- ]/gu, '').replace(/ /g, '-');
      out += `<h${n}${slug ? ` data-slug="${esc(slug)}"` : ''} data-kslug="${esc(kslug)}">${inline(m[2])}</h${n}>`; i++; continue;
    }
    if (/^\s*([-*_])(\s*\1){2,}\s*$/.test(line)) { out += '<hr>'; i++; continue; }
    if (/^\s*<\/?(details|summary|div|br|p|img|table|sub|sup|kbd|picture|source|a|h\d)\b/i.test(line)) {
      const buf = [];
      while (i < lines.length && !isBlank(lines[i])) buf.push(lines[i++]);
      out += '<pre><code>' + esc(buf.join('\n')) + '</code></pre>'; continue;
    }
    if (/^\s*>/.test(line)) {
      const buf = [];
      while (i < lines.length && /^\s*>/.test(lines[i])) buf.push(lines[i++].replace(/^\s*>\s?/, ''));
      out += '<blockquote>' + render(buf.join('\n')) + '</blockquote>'; continue;
    }
    if (line.includes('|') && i + 1 < lines.length && /^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$/.test(lines[i + 1])) {
      const head = splitRow(line); i += 2;
      let t = '<table><thead><tr>' + head.map(c => '<th>' + inline(c) + '</th>').join('') + '</tr></thead><tbody>';
      while (i < lines.length && lines[i].includes('|') && !isBlank(lines[i])) {
        t += '<tr>' + splitRow(lines[i]).map(c => '<td>' + inline(c) + '</td>').join('') + '</tr>'; i++;
      }
      out += t + '</tbody></table>'; continue;
    }
    if ((m = line.match(listRe))) {
      const base = m[1].length;
      const buf = [];
      while (i < lines.length) {
        const l = lines[i];
        if (isBlank(l)) {
          const nx = lines[i + 1];
          if (nx !== undefined && (nx.search(/\S/) > base || (listRe.test(nx) && nx.match(listRe)[1].length === base))) { buf.push(''); i++; continue; }
          break;
        }
        if (buf.length && !listRe.test(l) && l.search(/\S/) <= base && /^(#|>|```|~~~|\|)/.test(l.trim())) break;
        buf.push(l); i++;
      }
      out += renderList(buf, base); continue;
    }
    const buf = [];
    while (i < lines.length && !isBlank(lines[i]) && !/^(#{1,6}\s|```|~~~|\s*>)/.test(lines[i]) && !listRe.test(lines[i])) buf.push(lines[i++].trim());
    if (!buf.length) buf.push(lines[i++]);
    out += '<p>' + inline(buf.join('\n')).replace(/\n/g, ' ') + '</p>';
  }
  return out;
}

function renderList(lines, base) {
  const first = lines[0].match(listRe);
  const ordered = /\d/.test(first[2]);
  const start = ordered ? parseInt(first[2], 10) : 1;
  const items = []; let cur = null;
  for (const l of lines) {
    const m = l.match(listRe);
    if (m && m[1].length <= base + 1) { cur = [m[3]]; items.push(cur); }
    else if (cur) cur.push(l.length > base ? l.slice(Math.min(l.search(/\S|$/), base + first[2].length + 1)) : l);
  }
  let html = ordered ? `<ol${start !== 1 ? ` start="${start}"` : ''}>` : '<ul>';
  for (const it of items) {
    let head = it[0], box = '';
    const cb = head.match(/^\[([ xX])\]\s+(.*)$/);
    if (cb) { box = `<input type="checkbox" disabled${cb[1] !== ' ' ? ' checked' : ''}>`; head = cb[2]; }
    const rest = it.slice(1);
    const inner = render([head, ...rest].join('\n'));
    const simple = !rest.some(r => r.trim());
    html += '<li>' + box + (simple ? inner.replace(/^<p>([\s\S]*)<\/p>$/, '$1') : inner) + '</li>';
  }
  return html + (ordered ? '</ol>' : '</ul>');
}

const nav = document.getElementById('nav');
const q = document.getElementById('q');
const proj = document.getElementById('proj');
const PROJECT_ORDER = Object.keys(DATA.bases);
// 처음에는 프로젝트 폴더만 펼칩니다.
const openDirs = new Set(PROJECT_ORDER);
const ICON_DIR = '<svg class="ico" viewBox="0 0 16 16" aria-hidden="true"><path d="M1.5 3.25c0-.55.45-1 1-1h3.7l1.5 1.5h5.8c.55 0 1 .45 1 1v7.5c0 .55-.45 1-1 1h-11c-.55 0-1-.45-1-1z"/></svg>';
const ICON_FILE = '<svg class="ico" viewBox="0 0 16 16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round"><path d="M3.5 1.75h5.75l3.25 3.25v9.25h-9z"/><path d="M9.25 1.75V5h3.25"/></svg>';
const ICON_COPY = '<svg class="ico" viewBox="0 0 16 16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.2"><rect x="5.25" y="5.25" width="8.5" height="8.5" rx="1.25"/><path d="M10.75 5.25V3.5c0-.7-.55-1.25-1.25-1.25H3.5c-.7 0-1.25.55-1.25 1.25v6c0 .7.55 1.25 1.25 1.25h1.75"/></svg>';

function dirsOf(d) {
  const parts = [d.project, ...d.path.split('/')];
  parts.pop();
  return parts;
}

function makeTree(docs) {
  const root = { dirs: new Map(), files: [] };
  for (const d of docs) {
    let node = root, key = '';
    for (const part of dirsOf(d)) {
      key += (key ? '/' : '') + part;
      if (!node.dirs.has(part)) node.dirs.set(part, { key, dirs: new Map(), files: [] });
      node = node.dirs.get(part);
    }
    node.files.push(d);
  }
  return root;
}

// GitHub처럼 폴더를 먼저, 그 안에서는 이름순으로 보여 줍니다.
function renderTree(node, depth, filtering, cur) {
  const dirs = [...node.dirs.entries()].sort((a, b) =>
    depth === 0 ? PROJECT_ORDER.indexOf(a[0]) - PROJECT_ORDER.indexOf(b[0]) : a[0].localeCompare(b[0]));
  let h = '';
  for (const [name, child] of dirs) {
    const open = filtering || openDirs.has(child.key) ? ' open' : '';
    h += `<li><details class="dir" data-key="${esc(child.key)}"${open}><summary style="--d:${depth}">${ICON_DIR}<span>${esc(name)}</span></summary>` +
      `<ul>${renderTree(child, depth + 1, filtering, cur)}</ul></details></li>`;
  }
  const files = node.files.slice().sort((a, b) => a.path.localeCompare(b.path));
  for (const d of files) {
    h += `<li><a href="#${esc(d.id)}" style="--d:${depth}" title="${esc(d.title)}"${d.id === cur ? ' aria-current="page"' : ''}>` +
      `${ICON_FILE}<span>${esc(d.path.split('/').pop())}</span></a></li>`;
  }
  return h;
}

function buildNav() {
  const f = q.value.trim().toLowerCase();
  const p = proj.value;
  const cur = decodeURIComponent(location.hash.slice(1));
  const curDoc = byId.get(cur);
  if (curDoc) {
    let key = '';
    for (const part of dirsOf(curDoc)) { key += (key ? '/' : '') + part; openDirs.add(key); }
  }
  const ds = DOCS.filter(d => (!p || d.project === p) &&
    (!f || (d.title + ' ' + d.description + ' ' + d.path).toLowerCase().includes(f)));
  nav.innerHTML = ds.length ? '<ul class="tree">' + renderTree(makeTree(ds), 0, !!f, cur) + '</ul>'
    : '<p class="empty">검색 결과가 없습니다.</p>';
  // 검색 중에 자동으로 펼친 폴더는 기억하지 않습니다.
  if (!f) nav.querySelectorAll('details.dir').forEach(el => el.addEventListener('toggle', () => {
    el.open ? openDirs.add(el.dataset.key) : openDirs.delete(el.dataset.key);
  }));
}

function crumbs(parts, last) {
  return '<nav class="crumbs" aria-label="파일 경로"><a class="dir" href="#">번역 문서</a>' +
    parts.map(x => `<span class="sep">/</span><span class="dir">${esc(x)}</span>`).join('') +
    (last ? `<span class="sep">/</span><strong>${esc(last)}</strong>` : '');
}

function fileSize(n) {
  return n < 1024 ? n + ' Bytes' : (n / 1024).toFixed(2) + ' KB';
}

function overview() {
  const total = DATA.phases.reduce((a, p) => a + p.total, 0);
  const done = DATA.phases.reduce((a, p) => a + p.done, 0);
  return crumbs([], '') + '</nav>' +
    `<div class="file"><div class="file-head"><span class="file-title">README</span><span class="file-info">문서 ${done}/${total}개</span></div>` +
    `<div class="file-body doc"><h1>에이전트 스킬 문서 한글 번역</h1><p>Agent Skills, Superpowers, pstack의 Markdown ${total}개를 학습에 중요한 순서대로 단계를 나눠 번역합니다. 현재 <strong>${done}개</strong>를 번역했습니다. 왼쪽 파일 트리에서 문서를 고르세요.</p>` +
    '<table><thead><tr><th>단계</th><th>내용</th><th>진행</th></tr></thead><tbody>' +
    DATA.phases.map(p => `<tr><td><strong>${p.phase}단계</strong><br>${esc(p.title)}</td><td>${esc(p.description)}</td><td>${p.done}/${p.total}<div class="bar"><span style="width:${p.total ? Math.round(p.done / p.total * 100) : 0}%"></span></div></td></tr>`).join('') +
    '</tbody></table></div></div>';
}

function frontmatterTable(meta) {
  if (!meta.length) return '';
  return '<table class="fm"><tbody>' +
    meta.map(([k, v]) => `<tr><th>${esc(k)}</th><td>${inline(v)}</td></tr>`).join('') + '</tbody></table>';
}

function show() {
  const id = decodeURIComponent(location.hash.slice(1));
  const d = byId.get(id);
  const view = document.getElementById('view');
  current = d || null;
  if (!d) {
    document.title = '에이전트 스킬 문서 한글 번역';
    view.innerHTML = overview();
  } else {
    document.title = d.title + ' · 한글 번역';
    const ph = DATA.phases.find(p => p.phase === d.phase);
    const parts = dirsOf(d);
    const name = d.path.split('/').pop();
    view.innerHTML = crumbs(parts, name) +
      `<button class="copy" type="button" data-copy="${esc(d.id)}" title="경로 복사" aria-label="경로 복사">${ICON_COPY}</button></nav>` +
      (d.easy ? `<details class="easy" open><summary>쉽게 풀어 보기 <small>학습용 설명 · <a href="${esc(d.easyMd)}">Markdown</a></small></summary><div class="doc">${render(d.easy)}</div></details>` : '') +
      '<div class="file"><div class="file-head">' +
      `<div class="tabs"><span class="tab on" aria-current="true">번역</span><a class="tab" href="${esc(d.original)}" target="_blank" rel="noopener">영어 원문</a><a class="tab" href="${esc(d.md)}">Markdown</a></div>` +
      `<span class="file-info">${d.lines} lines · ${fileSize(d.size)}</span>` +
      `<span class="phase-tag">${esc(d.projectName)} · ${d.phase}단계 ${esc(ph.title)}</span></div>` +
      `<div class="file-body doc main-doc">${frontmatterTable(d.meta)}${(headingNo = 0, render(d.body))}</div></div>`;
    // 쉬운 설명의 제목은 원문 목차 앵커와 짝이 아니므로 앵커 표시를 지웁니다.
    view.querySelectorAll('.easy [data-kslug]').forEach(h => { h.removeAttribute('data-slug'); h.removeAttribute('data-kslug'); });
    // 제목 수가 원문과 다르면 순서로 맞춘 앵커를 믿을 수 없으므로 지웁니다.
    if (headingNo !== d.anchors.length) view.querySelectorAll('.main-doc [data-slug]').forEach(h => h.removeAttribute('data-slug'));
  }
  buildNav();
  const a = nav.querySelector('[aria-current]');
  if (a) a.scrollIntoView({ block: 'nearest' });
  window.scrollTo(0, 0);
}
document.getElementById('view').addEventListener('click', e => {
  const b = e.target.closest('button[data-copy]');
  if (!b || !navigator.clipboard) return;
  navigator.clipboard.writeText(b.dataset.copy).then(() => { b.title = '복사했습니다'; });
});
// 문서 안 목차 링크: 원문 앵커와 같은 순서의 번역 제목으로 이동합니다.
document.getElementById('view').addEventListener('click', e => {
  const a = e.target.closest('a[data-anchor]');
  if (!a) return;
  e.preventDefault();
  const hs = [...document.querySelectorAll('.main-doc [data-kslug]')];
  const h = hs.find(x => x.dataset.slug === a.dataset.anchor) || hs.find(x => x.dataset.kslug === a.dataset.anchor);
  if (h) h.scrollIntoView({ behavior: 'smooth', block: 'start' });
});
q.addEventListener('input', buildNav);
proj.addEventListener('change', buildNav);
window.addEventListener('hashchange', show);
show();
</script>
</body>
</html>
"""

if __name__ == "__main__":
    main()
