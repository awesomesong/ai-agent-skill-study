#!/usr/bin/env python3
"""Markdown 439개의 번역 단계와 진행 상황을 계산합니다.

  python3 scripts/translation_plan.py            # 단계별 진행 상황 출력, translation-plan.json 갱신
  python3 scripts/translation_plan.py --batches 3 [--size 90000]
      # 3단계에서 아직 번역하지 않은 파일을 묶음으로 나눠 .sources/batches/에 저장

원문은 .sources/<프로젝트>/, 번역본은 ko/<프로젝트>/에 같은 경로로 둡니다.
"""
import argparse
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, ".sources")
KO = os.path.join(ROOT, "ko")
PLAN = os.path.join(ROOT, "translation-plan.json")

PROJECTS = {
    "agent-skills": ("Agent Skills", "https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/"),
    "superpowers": ("Superpowers", "https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/"),
    "pstack": ("pstack", "https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/"),
}

PHASES = [
    (0, "스킬 본문", "세 프로젝트의 SKILL.md. 스킬이 언제 쓰이고 어떤 절차를 따르는지 담은 핵심 문서입니다."),
    (1, "프로젝트 개요와 사용 가이드", "README, 에이전트 지침(AGENTS·CLAUDE·GEMINI), docs/ 아래의 설치·사용·구조 안내입니다."),
    (2, "명령·에이전트·자동화", "/plan 같은 슬래시 명령, 역할별 에이전트 정의, 훅 설명, pstack의 benny 자동화입니다."),
    (3, "스킬 보조 문서", "SKILL.md가 필요할 때 읽으라고 연결하는 참고 자료·프롬프트·작업별 절차(playbook)입니다."),
    (4, "statechart 스킬 자료", "pstack statechart 스킬의 상태 차트 전용 참고 문서입니다."),
    (5, "설계·계획 기록", "Superpowers가 기능을 바꿀 때 남긴 설계 명세와 구현 계획입니다."),
    (6, "평가·테스트 자료", "스킬 평가(evals)용 모의 상황, 테스트 시나리오, 이슈 템플릿입니다."),
    (7, "변경 기록", "Superpowers의 버전별 변경 사항(RELEASE-NOTES)입니다."),
]


# 에이전트가 자동으로 읽는 지침 파일 이름은 이 프로젝트의 지침으로 오해받지 않게 앞에 _를 붙여 저장합니다.
RESERVED = {"claude.md", "agents.md", "gemini.md"}


def stored(rel):
    d, b = os.path.split(rel)
    return os.path.join(d, "_" + b) if b.lower() in RESERVED else rel


def original_rel(stored_rel):
    d, b = os.path.split(stored_rel)
    if b.startswith("_") and b[1:].lower() in RESERVED:
        return os.path.join(d, b[1:])
    return stored_rel


def phase_of(pid, rel):
    base = os.path.basename(rel)
    top = rel.split("/")[0]
    if base == "SKILL.md":
        return 0
    if "/" not in rel:
        return 7 if base in ("RELEASE-NOTES.md", "CHANGELOG.md") else 1
    if pid in ("agent-skills", "pstack") and top == "docs":
        return 1
    if pid == "superpowers" and top == "docs" and rel.count("/") == 1:
        return 1
    if top in ("agents", ".claude", "commands", "automations", "hooks", ".opencode", ".cursor", ".codex"):
        return 2
    if pid == "pstack" and rel.startswith("skills/statechart/"):
        return 4
    if top in ("skills", "references"):
        return 3
    if pid == "superpowers" and top == "docs":
        return 5
    return 6  # evals/, tests/, .github/ 등 나머지


def scan():
    files = []
    for pid, (pname, base) in PROJECTS.items():
        pdir = os.path.join(SRC, pid)
        for dp, _, fns in os.walk(pdir):
            for fn in fns:
                if not fn.lower().endswith(".md"):
                    continue
                full = os.path.join(dp, fn)
                rel = original_rel(os.path.relpath(full, pdir))
                files.append({
                    "project": pid,
                    "path": rel,
                    "phase": phase_of(pid, rel),
                    "chars": len(open(full, encoding="utf-8").read()),
                    "done": os.path.exists(os.path.join(KO, pid, stored(rel))),
                    "source": full,
                    "dest": os.path.join(KO, pid, stored(rel)),
                    "original": base + rel,
                })
    files.sort(key=lambda f: (f["phase"], list(PROJECTS).index(f["project"]), f["path"]))
    return files


def write_plan(files):
    phases = []
    for num, title, desc in PHASES:
        fs = [f for f in files if f["phase"] == num]
        phases.append({
            "phase": num, "title": title, "description": desc,
            "total": len(fs), "done": sum(f["done"] for f in fs),
            "chars": sum(f["chars"] for f in fs),
        })
    plan = {
        "phases": phases,
        "files": [{k: f[k] for k in ("project", "path", "phase", "chars", "done", "original")} for f in files],
    }
    with open(PLAN, "w", encoding="utf-8") as o:
        json.dump(plan, o, ensure_ascii=False, indent=1)
    return plan


def make_batches(files, phase, size):
    todo = sorted([f for f in files if f["phase"] == phase and not f["done"]], key=lambda f: -f["chars"])
    if not todo:
        print(f"{phase}단계는 모두 번역됐습니다.")
        return
    total = sum(f["chars"] for f in todo)
    n = max(1, min(8, -(-total // size)))
    bins = [[0, []] for _ in range(n)]
    for f in todo:
        b = min(bins, key=lambda x: x[0])
        b[0] += f["chars"]
        b[1].append(f)
    out = os.path.join(SRC, "batches")
    os.makedirs(out, exist_ok=True)
    for old in os.listdir(out):
        if old.startswith(f"phase{phase}-"):
            os.remove(os.path.join(out, old))
    for i, (chars, fs) in enumerate(bins):
        path = os.path.join(out, f"phase{phase}-{i}.txt")
        with open(path, "w", encoding="utf-8") as o:
            for f in sorted(fs, key=lambda f: f["path"]):
                o.write(f"{f['source']}\t{f['dest']}\n")
        print(f"{path}  파일 {len(fs)}개 · {chars:,}자")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--batches", type=int, metavar="PHASE")
    ap.add_argument("--size", type=int, default=90000, help="묶음당 원문 글자 수 (기본 90000)")
    args = ap.parse_args()
    files = scan()
    plan = write_plan(files)
    for p in plan["phases"]:
        print(f"{p['phase']}단계 {p['title']}: {p['done']}/{p['total']} · 원문 {p['chars']:,}자")
    if args.batches is not None:
        make_batches(files, args.batches, args.size)


if __name__ == "__main__":
    main()
