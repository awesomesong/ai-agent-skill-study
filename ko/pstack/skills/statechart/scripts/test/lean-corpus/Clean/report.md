# Clean.main

깨끗합니다. 닫힌 증명이며 기껏해야 표준 공리(Quot.sound, propext)에만 의존합니다.

파일: `Clean.lean` · 모듈: `Clean` · Lean: `v4.34.1`
보조정리(Lemmas): 3개 중 3개 그림 · 증명 블록(Proof blocks): 3개 중 3개 그림.

## 공리(Axioms)
- `Quot.sound` (standard)
- `propext` (standard)

## 목표(Goals)
- **root** (clean, assigned, proof)
  `n : Nat`
  `⊢ ∃ k, double n = 2 * k`
  택틱(Tactics): `induction n with`
- **root.0 (Base case)** (clean, assigned, proof)
  `⊢ ∃ k, double 0 = 2 * k`
  택틱(Tactics): `refine ⟨0, ?_⟩`; `exact double_zero`
- **root.1 (Inductive step)** (clean, assigned, proof)
  `m : Nat`
  `ih : ∃ k, double m = 2 * k`
  `⊢ ∃ k, double (m + 1) = 2 * k`
  택틱(Tactics): `obtain ⟨k, hk⟩ := ih`; `refine ⟨k + 1, ?_⟩`; `rw [double_succ, hk]`; `omega`

## 보조정리(Lemmas)
- `Clean.main` (theorem, Clean:14) — 모든 자연수는 짝수인 두 배를 가집니다.
  `∀ (n : Nat), ∃ k, Clean.double n = 2 * k`
  라이브러리(Library): Decidable.byContradiction, Eq.symm, Eq.trans, Int.add_one_le_of_lt, Int.natCast_add, Int.natCast_mul, Int.sub_nonneg_of_le, Lean.Omega.Constraint.addInequality_sat, Lean.Omega.Constraint.not_sat'_of_isImpossible, Lean.Omega.Int.add_congr, Lean.Omega.Int.mul_congr, Lean.Omega.Int.ofNat_lt_of_lt, Lean.Omega.Int.sub_congr, Lean.Omega.LinearCombo.add_eval, Lean.Omega.LinearCombo.coordinate_eval_1, Lean.Omega.LinearCombo.mul_eval, Lean.Omega.LinearCombo.sub_eval, Lean.Omega.tidy_sat, Nat.lt_or_gt_of_ne, Or.elim, le_of_le_of_eq, of_decide_eq_true
- `Clean.double_succ` (theorem, Clean:9) — 후자(successor)의 두 배를 위한 보조 정리입니다.
  `∀ (n : Nat), Clean.double (n + 1) = Clean.double n + 2`
  라이브러리(Library): Decidable.byContradiction, Eq.symm, Eq.trans, Int.add_one_le_of_lt, Int.natCast_add, Int.sub_nonneg_of_le, Lean.Omega.Constraint.addInequality_sat, Lean.Omega.Constraint.not_sat'_of_isImpossible, Lean.Omega.Int.add_congr, Lean.Omega.Int.ofNat_lt_of_lt, Lean.Omega.Int.sub_congr, Lean.Omega.LinearCombo.add_eval, Lean.Omega.LinearCombo.coordinate_eval_0, Lean.Omega.LinearCombo.sub_eval, Lean.Omega.tidy_sat, Nat.lt_or_gt_of_ne, Or.elim, le_of_le_of_eq, of_decide_eq_true
- `Clean.double_zero` (theorem, Clean:4) — 자연수를 두 배 해도 0은 그대로 0입니다.
  `0 + 0 = 0`
