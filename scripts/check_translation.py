#!/usr/bin/env python3
"""번역본이 원문의 구조를 그대로 갖췄는지 검사합니다.

  python3 scripts/check_translation.py [단계 ...]

제목·코드 블록·표 행·목록 항목·문단 수를 원문과 비교하고, 한글 비율이 너무 낮은 파일을 알립니다.
원문이 긴 문단을 여러 줄로 나눠 쓴 경우가 있어 줄 수는 비교하지 않습니다.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from translation_plan import scan  # noqa: E402


def strip_code(t):
    return re.sub(r"^\s*(```|~~~).*?^\s*\1[^\n]*$", "", t, flags=re.S | re.M)


def stats(t):
    return {
        "제목": len(re.findall(r"^#{1,6} ", strip_code(t), re.M)),
        "코드블록": len(re.findall(r"^\s*(```|~~~)", t, re.M)),
        "표 행": len(re.findall(r"^\s*\|", strip_code(t), re.M)),
        "목록": len(re.findall(r"^\s*([-*+]|\d+\.)\s", strip_code(t), re.M)),
        "문단": len([b for b in re.split(r"\n\s*\n", t) if b.strip()]),
    }


def main():
    phases = {int(a) for a in sys.argv[1:]}
    problems = 0
    checked = 0
    for f in scan():
        if phases and f["phase"] not in phases:
            continue
        if not f["done"]:
            print(f"없음  {f['project']}/{f['path']}")
            problems += 1
            continue
        checked += 1
        a = open(f["source"], encoding="utf-8").read()
        b = open(f["dest"], encoding="utf-8").read()
        sa, sb = stats(a), stats(b)
        diff = {k: (sa[k], sb[k]) for k in sa if abs(sa[k] - sb[k]) > max(1, sa[k] * 0.05)}
        letters = len(re.findall(r"[A-Za-z가-힣]", strip_code(b)))
        hangul = len(re.findall(r"[가-힣]", strip_code(b)))
        low_ko = letters > 200 and hangul / letters < 0.25
        if diff or low_ko:
            problems += 1
            note = " ".join(f"{k} {x}→{y}" for k, (x, y) in diff.items())
            if low_ko:
                note += f" 한글 비율 {hangul / letters:.0%}"
            print(f"확인  {f['project']}/{f['path']}  {note}")
    print(f"검사 {checked}개, 확인할 파일 {problems}개")


if __name__ == "__main__":
    main()
