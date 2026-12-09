# BranchFold.main

깨끗합니다. 닫힌 증명이며 기껏해야 표준 공리(propext)에만 의존합니다.

파일: `BranchFold.lean` · 모듈: `BranchFold` · Lean: `v4.34.1`
보조정리(Lemmas): 1개 중 1개 그림 · 증명 블록(Proof blocks): 2개 중 2개 그림.

## 공리(Axioms)
- `propext` (standard)

## 목표(Goals)
- **root** (clean, assigned, proof)
  `c : Color`
  `⊢ score c = 1`
  택틱(Tactics): `cases c`
- **root.0[1] (red)** (clean, assigned, proof)
  `⊢ score Color.red = 1`
  택틱(Tactics): `simp [score]`
- **root.0[2] (green)** (clean, assigned, proof)
  `⊢ score Color.green = 1`
  택틱(Tactics): `simp [score]`
- **root.0[3] (blue)** (clean, assigned, proof)
  `⊢ score Color.blue = 1`
  택틱(Tactics): `simp [score]`

## 보조정리(Lemmas)
- `BranchFold.main` (theorem, BranchFold:13)
  `∀ (c : BranchFold.Color), BranchFold.score c = 1`
  라이브러리(Library): Eq.symm, eq_self, of_eq_true
