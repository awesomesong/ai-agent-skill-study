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
<style>
  :root {
    color-scheme: light;
    --paper: #f8f7f3; --surface: #fff; --ink: #1c2c27; --muted: #52625a;
    --line: #d9e0d9; --accent: #12644f; --focus: #9c4916; --code: #f0f4f0;
    font-family: system-ui, -apple-system, "Apple SD Gothic Neo", "Malgun Gothic", sans-serif;
    line-height: 1.75;
  }
  *, *::before, *::after { box-sizing: border-box; }
  body { margin: 0; background: var(--paper); color: var(--ink); }
  a { color: var(--accent); text-underline-offset: .2em; }
  :where(a, button, input, select, summary):focus-visible { outline: 3px solid var(--focus); outline-offset: 2px; }
  .shell { display: grid; grid-template-columns: 21rem minmax(0, 1fr); min-height: 100vh; }
  aside { position: sticky; top: 0; height: 100vh; overflow-y: auto; border-right: 1px solid var(--line);
          background: #eef4ef; padding: 1.1rem .9rem 2rem; }
  .home { display: inline-block; font-size: .85rem; margin-bottom: .6rem; }
  aside h1 { font-size: 1.15rem; margin: 0 0 .7rem; letter-spacing: -.02em; }
  aside h1 a { color: inherit; text-decoration: none; }
  .filters { display: grid; gap: .45rem; }
  #q, #proj { width: 100%; padding: .45rem .6rem; border: 1px solid #bcd0c3; border-radius: .5rem; font: inherit; font-size: .88rem; background: #fff; }
  .phase { margin-top: .8rem; }
  .phase > summary { cursor: pointer; font-weight: 700; font-size: .88rem; padding: .25rem .2rem; }
  .phase > summary small { font-weight: 400; color: var(--muted); }
  .phase h3 { font-size: .72rem; text-transform: uppercase; letter-spacing: .06em; color: var(--muted); margin: .5rem 0 .15rem .3rem; }
  .phase ul { list-style: none; margin: 0; padding: 0; }
  .phase a { display: block; padding: .18rem .5rem; border-radius: .35rem; text-decoration: none; color: var(--ink);
             font-family: ui-monospace, SFMono-Regular, Consolas, monospace; font-size: .76rem; overflow-wrap: anywhere; }
  .phase a:hover { background: #dcebe0; }
  .phase a[aria-current="page"] { background: var(--accent); color: #fff; }
  .phase a.todo { color: #8a958f; }
  main { min-width: 0; padding: 2rem clamp(1rem, 4vw, 3.5rem) 5rem; }
  article { max-width: 54rem; }
  .meta { border: 1px solid #bcd9ca; background: #e6f2e9; border-radius: .9rem; padding: 1rem 1.2rem; margin-bottom: 1.6rem; }
  .meta .proj { font-size: .8rem; color: var(--muted); overflow-wrap: anywhere; }
  .meta h1 { font-size: 1.5rem; margin: .1rem 0 .4rem; overflow-wrap: anywhere; letter-spacing: -.02em; }
  .meta p { margin: 0 0 .6rem; }
  .meta .links { display: flex; flex-wrap: wrap; gap: .4rem 1rem; font-size: .85rem; }
  .progress { width: 100%; border-collapse: collapse; font-size: .9rem; background: var(--surface); }
  .progress th, .progress td { border: 1px solid var(--line); padding: .5rem .65rem; text-align: left; vertical-align: top; }
  .progress th { background: #edf3ee; }
  .bar { height: .45rem; background: #dfe7e1; border-radius: 1rem; overflow: hidden; min-width: 5rem; margin-top: .3rem; }
  .bar span { display: block; height: 100%; background: var(--accent); }
  .doc h1, .doc h2, .doc h3, .doc h4 { line-height: 1.3; letter-spacing: -.02em; }
  .doc h1 { font-size: 1.8rem; } .doc h2 { font-size: 1.4rem; margin-top: 2.2rem; border-bottom: 1px solid var(--line); padding-bottom: .3rem; }
  .doc h3 { font-size: 1.15rem; margin-top: 1.7rem; } .doc h4 { font-size: 1rem; }
  .doc code { font-family: ui-monospace, SFMono-Regular, Consolas, monospace; font-size: .86em; background: var(--code); padding: .08em .35em; border-radius: .3em; }
  .doc pre { background: #1f2a26; color: #e6efe9; padding: .9rem 1rem; border-radius: .6rem; overflow-x: auto; line-height: 1.55; }
  .doc pre code { background: none; padding: 0; color: inherit; font-size: .82rem; }
  .doc blockquote { margin: 1rem 0; padding: .4rem 1rem; border-left: 4px solid #9cc5b0; background: #f1f7f2; color: #34483f; }
  .doc table { border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: .9rem; display: block; overflow-x: auto; }
  .doc th, .doc td { border: 1px solid var(--line); padding: .45rem .6rem; vertical-align: top; text-align: left; }
  .doc th { background: #edf3ee; }
  .doc li + li { margin-top: .25rem; }
  .doc hr { border: 0; border-top: 1px solid var(--line); margin: 2rem 0; }
  .doc img { max-width: 100%; }
  .doc input[type=checkbox] { margin-right: .4rem; }
  .empty { color: var(--muted); }
  .easy { border: 1px solid #e3c9a0; background: #fdf6ea; border-radius: .9rem; padding: .2rem 1.2rem .6rem; margin-bottom: 1.6rem; }
  .easy > summary { cursor: pointer; font-weight: 700; padding: .7rem 0 .5rem; }
  .easy > summary small { font-weight: 400; color: var(--muted); margin-left: .4rem; }
  .easy .doc h3 { margin-top: 1.3rem; }
  @media (max-width: 52rem) {
    .shell { grid-template-columns: 1fr; }
    aside { position: static; height: auto; max-height: 50vh; border-right: 0; border-bottom: 1px solid var(--line); }
  }
</style>
</head>
<body>
<div class="shell">
  <aside>
    <a class="home" href="index.html#translation">← 가이드로 돌아가기</a>
    <h1><a href="#">에이전트 스킬 문서 한글 번역</a></h1>
    <div class="filters">
      <input id="q" type="search" placeholder="제목·경로·설명 검색" aria-label="문서 검색">
      <select id="proj" aria-label="프로젝트">
        <option value="">모든 프로젝트</option>
        <option value="agent-skills">Agent Skills</option>
        <option value="superpowers">Superpowers</option>
        <option value="pstack">pstack</option>
      </select>
    </div>
    <nav id="nav" aria-label="번역 문서 목록"></nav>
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
const openPhases = new Set();

function buildNav() {
  const f = q.value.trim().toLowerCase();
  const p = proj.value;
  const cur = decodeURIComponent(location.hash.slice(1));
  const curDoc = byId.get(cur);
  if (curDoc) openPhases.add(curDoc.phase);
  let html = '';
  for (const ph of DATA.phases) {
    const ds = DOCS.filter(d => d.phase === ph.phase && (!p || d.project === p) &&
      (!f || (d.title + ' ' + d.description + ' ' + d.path).toLowerCase().includes(f)));
    if (!ds.length) continue;
    const open = f || openPhases.has(ph.phase) ? ' open' : '';
    html += `<details class="phase" data-phase="${ph.phase}"${open}><summary>${ph.phase}단계 · ${esc(ph.title)} <small>${ph.done}/${ph.total}</small></summary>`;
    for (const pid of Object.keys(DATA.bases)) {
      const pd = ds.filter(d => d.project === pid);
      if (!pd.length) continue;
      html += `<h3>${esc(pd[0].projectName)}</h3><ul>` + pd.map(d =>
        `<li><a href="#${esc(d.id)}" title="${esc(d.title)}"${d.id === cur ? ' aria-current="page"' : ''}>${esc(d.path)}</a></li>`).join('') + '</ul>';
    }
    html += '</details>';
  }
  nav.innerHTML = html || '<p class="empty">검색 결과가 없습니다.</p>';
  nav.querySelectorAll('details.phase').forEach(el => el.addEventListener('toggle', () => {
    const n = +el.dataset.phase; el.open ? openPhases.add(n) : openPhases.delete(n);
  }));
}

function overview() {
  const total = DATA.phases.reduce((a, p) => a + p.total, 0);
  const done = DATA.phases.reduce((a, p) => a + p.done, 0);
  return `<div class="meta"><h1>에이전트 스킬 문서 한글 번역</h1><p>Agent Skills, Superpowers, pstack의 Markdown ${total}개를 학습에 중요한 순서대로 단계를 나눠 번역합니다. 현재 <strong>${done}개</strong>를 번역했습니다. 왼쪽 목록에서 문서를 고르세요.</p></div>` +
    '<table class="progress"><thead><tr><th>단계</th><th>내용</th><th>진행</th></tr></thead><tbody>' +
    DATA.phases.map(p => `<tr><td><strong>${p.phase}단계</strong><br>${esc(p.title)}</td><td>${esc(p.description)}</td><td>${p.done}/${p.total}<div class="bar"><span style="width:${p.total ? Math.round(p.done / p.total * 100) : 0}%"></span></div></td></tr>`).join('') +
    '</tbody></table>';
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
    view.innerHTML = `<div class="meta"><div class="proj">${esc(d.projectName)} · ${d.phase}단계 ${esc(ph.title)} · <code>${esc(d.path)}</code></div><h1>${esc(d.title)}</h1>` +
      (d.description ? `<p>${inline(d.description)}</p>` : '') +
      `<div class="links"><a href="${esc(d.original)}" target="_blank" rel="noopener">영어 원문 (GitHub)</a><a href="${esc(d.md)}">번역 Markdown 파일</a><a href="index.html#translation">가이드의 번역 진행표</a></div></div>` +
      (d.easy ? `<details class="easy" open><summary>쉽게 풀어 보기 <small>학습용 설명 · <a href="${esc(d.easyMd)}">Markdown</a></small></summary><div class="doc">${render(d.easy)}</div></details>` : '') +
      `<div class="doc main-doc">${(headingNo = 0, render(d.body))}</div>`;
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
