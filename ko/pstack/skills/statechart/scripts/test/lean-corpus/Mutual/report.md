# Mutual.main

깨끗합니다. 닫힌 증명이며 기껏해야 표준 공리(Quot.sound, propext)에만 의존합니다.

파일: `Mutual.lean` · 모듈: `Mutual` · Lean: `v4.34.1`
보조정리(Lemmas): 3개 중 3개 그림 · 증명 블록(Proof blocks): 1개 중 1개 그림.

## 공리(Axioms)
- `Quot.sound` (standard)
- `propext` (standard)

## 목표(Goals)
- **root** (clean, assigned, proof)
  `n : Nat`
  `⊢ n ≥ 0 ∧ n ≥ 0`
  택틱(Tactics): `exact ⟨even_ge n, odd_ge n⟩`

## 보조정리(Lemmas)
- `Mutual.main` (theorem, Mutual:20) — 상호 재귀(mutual) 정리 둘을 합칩니다.
  `∀ (n : Nat), n ≥ 0 ∧ n ≥ 0`
- `Mutual.even_ge` (theorem, Mutual:5) — 짝수 단계는 모두 반사적(reflexive)입니다.
  `∀ (n : Nat), n ≥ 0`
  라이브러리(Library): Decidable.byContradiction, Eq.symm, Eq.trans, Int.add_one_le_of_lt, Int.natCast_add, Int.sub_nonneg_of_le, Lean.Omega.Constraint.addInequality_sat, Lean.Omega.Constraint.combine_sat', Lean.Omega.Constraint.not_sat'_of_isImpossible, Lean.Omega.Int.add_congr, Lean.Omega.Int.ofNat_le_of_le, Lean.Omega.Int.ofNat_lt_of_lt, Lean.Omega.Int.sub_congr, Lean.Omega.LinearCombo.add_eval, Lean.Omega.LinearCombo.coordinate_eval_0, Lean.Omega.LinearCombo.sub_eval, Lean.Omega.tidy_sat, Nat.lt_of_not_le, le_of_le_of_eq, of_decide_eq_true
- `Mutual.odd_ge` (theorem, Mutual:12) — 홀수 단계는 모두 반사적(reflexive)입니다.
  `∀ (n : Nat), n ≥ 0`
  라이브러리(Library): Decidable.byContradiction, Eq.symm, Eq.trans, Int.add_one_le_of_lt, Int.natCast_add, Int.sub_nonneg_of_le, Lean.Omega.Constraint.addInequality_sat, Lean.Omega.Constraint.combine_sat', Lean.Omega.Constraint.not_sat'_of_isImpossible, Lean.Omega.Int.add_congr, Lean.Omega.Int.ofNat_le_of_le, Lean.Omega.Int.ofNat_lt_of_lt, Lean.Omega.Int.sub_congr, Lean.Omega.LinearCombo.add_eval, Lean.Omega.LinearCombo.coordinate_eval_0, Lean.Omega.LinearCombo.sub_eval, Lean.Omega.tidy_sat, Nat.lt_of_not_le, le_of_le_of_eq, of_decide_eq_true
