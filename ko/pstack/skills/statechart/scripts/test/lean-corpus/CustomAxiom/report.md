# CustomAxiom.main

감사 결과: 증명되지 않은 경로 1개.

파일: `CustomAxiom.lean` · 모듈: `CustomAxiom` · Lean: `v4.34.1`
보조정리(Lemmas): 3개 중 3개 그림 · 증명 블록(Proof blocks): 1개 중 1개 그림.

## 의심 경로(Doubt paths)
1. custom axiom CustomAxiom.oracle: CustomAxiom.main -> CustomAxiom.helper -> CustomAxiom.oracle

## 공리(Axioms)
- `CustomAxiom.oracle` (custom axiom)

## 목표(Goals)
- **root** (restsOn, assigned, proof)
  `n : Nat`
  `⊢ n = n`
  택틱(Tactics): `exact helper n`

## 보조정리(Lemmas)
- `CustomAxiom.main` (theorem, CustomAxiom:7)
  `∀ (n : Nat), n = n`
- `CustomAxiom.helper` (theorem, CustomAxiom:5)
  `∀ (n : Nat), n = n`
- `CustomAxiom.oracle` (axiom, CustomAxiom:3)
  `∀ (n : Nat), n = n`
