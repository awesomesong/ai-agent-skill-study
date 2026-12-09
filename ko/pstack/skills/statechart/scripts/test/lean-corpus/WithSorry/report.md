# WithSorry.main

감사 결과: 증명되지 않은 경로 2개.

파일: `WithSorry.lean` · 모듈: `WithSorry` · Lean: `v4.34.1`
보조정리(Lemmas): 2개 중 2개 그림 · 증명 블록(Proof blocks): 3개 중 3개 그림.

## 의심 경로(Doubt paths)
1. unproven gap (sorry) in WithSorry.main (12:4): WithSorry.main
2. unproven gap (sorry) in WithSorry.bad_helper (5:2): WithSorry.main -> WithSorry.bad_helper

## 공리(Axioms)
- `sorryAx` (unproven gap (sorry))

## 목표(Goals)
- **root** (clean, assigned, proof)
  `b : Bool`
  `n : Nat`
  `⊢ n + 1 > 0`
  택틱(Tactics): `cases b with`
- **root.0 (When true)** (restsOn, assigned, proof)
  `n : Nat`
  `⊢ n + 1 > 0`
  택틱(Tactics): `exact bad_helper n`
- **root.1 (When false)** (sorry, assigned, sorry)
  `n : Nat`
  `⊢ n + 1 > 0`
  택틱(Tactics): `sorry`

## 보조정리(Lemmas)
- `WithSorry.main` (theorem, WithSorry:7)
  `∀ (b : Bool) (n : Nat), n + 1 > 0`
- `WithSorry.bad_helper` (theorem, WithSorry:4) — 끝내지 못한 보조 정리입니다.
  `∀ (n : Nat), n + 1 > 0`

## 메시지(Messages)
- warning at 7:8: declaration uses `sorry`
