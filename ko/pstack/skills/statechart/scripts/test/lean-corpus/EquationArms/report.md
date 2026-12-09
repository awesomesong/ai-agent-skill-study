# EquationArms.main

깨끗합니다. 닫힌 증명이며 기껏해야 표준 공리(Quot.sound, propext)에만 의존합니다.

파일: `EquationArms.lean` · 모듈: `EquationArms` · Lean: `v4.34.1`
보조정리(Lemmas): 1개 중 1개 그림 · 증명 블록(Proof blocks): 2개 중 2개 그림.

## 공리(Axioms)
- `Quot.sound` (standard)
- `propext` (standard)

## 목표(Goals)
- **root0** (clean, assigned, proof)
  `⊢ 0 + 0 = 0`
  택틱(Tactics): `rfl`
- **root1** (clean, assigned, proof)
  `k : Nat`
  `⊢ k + 1 + 0 = k + 1`
  택틱(Tactics): `have ih := main k`; `omega`

## 보조정리(Lemmas)
- `EquationArms.main` (theorem, EquationArms:3)
  `∀ (n : Nat), n + 0 = n`
  라이브러리(Library): Decidable.byContradiction, Eq.symm, Eq.trans, Int.add_one_le_of_lt, Int.natCast_add, Int.sub_nonneg_of_le, Lean.Omega.Constraint.addInequality_sat, Lean.Omega.Constraint.not_sat'_of_isImpossible, Lean.Omega.Int.add_congr, Lean.Omega.Int.ofNat_lt_of_lt, Lean.Omega.Int.sub_congr, Lean.Omega.LinearCombo.add_eval, Lean.Omega.LinearCombo.coordinate_eval_0, Lean.Omega.LinearCombo.sub_eval, Lean.Omega.tidy_sat, Nat.lt_or_gt_of_ne, Or.elim, le_of_le_of_eq, of_decide_eq_true
