# ErrorTactic.main

감사 결과: 증명되지 않은 경로 2개, 실패한 단계 있음.

파일: `ErrorTactic.lean` · 모듈: `ErrorTactic` · Lean: `v4.34.1`
보조정리(Lemmas): 1개 중 1개 그림 · 증명 블록(Proof blocks): 3개 중 3개 그림.

## 의심 경로(Doubt paths)
1. failing step in ErrorTactic.main (5:9): ErrorTactic.main
2. failing step in ErrorTactic.main (6:10): ErrorTactic.main

## 공리(Axioms)
- `sorryAx` (unproven gap (sorry))

## 목표(Goals)
- **root** (restsOn, assigned, proof)
  `b : Bool`
  `n : Nat`
  `⊢ n + 1 = 0`
  택틱(Tactics): `cases b with`
- **root.0 (When true)** (error, assigned, error)
  `n : Nat`
  `⊢ n + 1 = 0`
  실패한 단계(Failing step): `rfl`
- **root.1 (When false)** (error, assigned, error)
  `n : Nat`
  `⊢ n + 1 = 0`
  택틱(Tactics): `omega`
  실패한 단계(Failing step): `omega`

## 보조정리(Lemmas)
- `ErrorTactic.main` (theorem, ErrorTactic:3)
  `∀ (b : Bool) (n : Nat), n + 1 = 0`

## 메시지(Messages)
- error at 5:12: Tactic `rfl` failed: The left-hand side
  n + 1
is not definitionally equal to the right-hand side
  0

case true
n : Nat
⊢ n + 1 = 0
- error at 6:13: omega could not prove the goal:
a possible counterexample may satisfy the constraints
  a ≥ 0
where
 a := ↑n
