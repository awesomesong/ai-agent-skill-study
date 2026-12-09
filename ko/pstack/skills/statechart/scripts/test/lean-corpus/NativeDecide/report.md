# NativeDecide.main

감사 결과: 증명되지 않은 경로 1개.

파일: `NativeDecide.lean` · 모듈: `NativeDecide` · Lean: `v4.34.1`
보조정리(Lemmas): 2개 중 2개 그림 · 증명 블록(Proof blocks): 1개 중 1개 그림.

## 의심 경로(Doubt paths)
1. unchecked native code (NativeDecide.main._native.native_decide.ax_1): NativeDecide.main -> NativeDecide.main._native.native_decide.ax_1

## 공리(Axioms)
- `NativeDecide.main._native.native_decide.ax_1` (unchecked native code)

## 목표(Goals)
- **root** (restsOn, assigned, proof)
  `⊢ 2 + 2 = 4`
  택틱(Tactics): `native_decide`

## 보조정리(Lemmas)
- `NativeDecide.main` (theorem, NativeDecide:3)
  `2 + 2 = 4`
  라이브러리(Library): of_decide_eq_true
- `NativeDecide.main._native.native_decide.ax_1` (axiom, NativeDecide:4)
  `decide (2 + 2 = 4) = true`
