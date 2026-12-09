---
name: verification-before-completion
description: 작업이 완료되었다, 고쳐졌다, 통과한다고 주장하려 할 때, 커밋하거나 PR을 만들기 전에 사용합니다. 성공을 주장하기 전에 검증 명령을 실행하고 출력을 확인해야 합니다. 주장보다 항상 증거가 먼저입니다
---

# 완료 전 검증

## 개요

**핵심 원칙:** 항상 주장보다 증거가 먼저입니다.

**이 규칙의 문구를 어기는 것은 이 규칙의 정신을 어기는 것입니다.**

## 철칙

```
NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE
```

이 메시지에서 검증 명령을 실행하지 않았다면, 그것이 통과한다고 주장할 수 없습니다.

## 게이트 함수

```
BEFORE claiming any status or expressing satisfaction:

1. IDENTIFY: What command proves this claim?
2. RUN: Execute the FULL command (fresh, complete)
3. READ: Full output, check exit code, count failures
4. VERIFY: Does output confirm the claim?
   - If NO: State actual status with evidence
   - If YES: State claim WITH evidence
5. ONLY THEN: Make the claim

Skip any step = lying, not verifying
```

## 흔한 실패

| 주장 | 필요한 것 | 불충분한 것 |
|-------|----------|----------------|
| 테스트가 통과한다 | 테스트 명령 출력: 실패 0건 | 이전 실행, "통과할 것이다" |
| 린터가 깨끗하다 | 린터 출력: 오류 0건 | 부분 점검, 추정 |
| 빌드가 성공한다 | 빌드 명령: 종료 코드 0 | 린터 통과, 로그가 괜찮아 보임 |
| 버그가 고쳐졌다 | 원래 증상을 테스트함: 통과 | 코드를 바꿨으니 고쳐졌다고 가정 |
| 회귀 테스트가 작동한다 | 레드-그린 사이클 검증됨 | 테스트가 한 번 통과함 |
| 에이전트가 완료했다 | VCS diff에 변경이 보임 | 에이전트가 "성공"이라고 보고함 |
| 요구 사항이 충족되었다 | 줄 단위 체크리스트 | 테스트 통과 |

## 위험 신호 - 멈추십시오

- "should", "probably", "seems to" 같은 표현을 씀
- 검증 전에 만족감을 표현함("좋아요!", "완벽해요!", "끝났습니다!" 등)
- 검증 없이 커밋/푸시/PR을 하려 함
- 에이전트의 성공 보고를 신뢰함
- 부분 검증에 의존함
- "이번 한 번만"이라고 생각함
- 지쳐서 작업을 끝내고 싶음
- **검증을 실행하지 않고 성공을 암시하는 모든 표현**

## 흔한 착각 → 바로잡기

| 흔한 착각 | 바로잡기 |
|--------|---------|
| "이제 될 것이다" | 검증을 실행하십시오 |
| "확신한다" | 확신은 증거가 아닙니다 |
| "이번 한 번만" | 예외 없음 |
| "린터가 통과했다" | 린터는 컴파일러가 아닙니다 |
| "에이전트가 성공했다고 했다" | 독립적으로 검증하십시오 |
| "피곤하다" | 피로는 변명이 되지 않습니다 |
| "부분 점검이면 충분하다" | 부분 점검은 아무것도 증명하지 못합니다 |
| "표현이 달라서 규칙이 적용되지 않는다" | 문구보다 정신입니다 |

## 핵심 패턴

**테스트:**
```
✅ [Run test command] [See: 34/34 pass] "All tests pass"
❌ "Should pass now" / "Looks correct"
```

**회귀 테스트(TDD 레드-그린):**
```
✅ Write → Run (pass) → Revert fix → Run (MUST FAIL) → Restore → Run (pass)
❌ "I've written a regression test" (without red-green verification)
```

**빌드:**
```
✅ [Run build] [See: exit 0] "Build passes"
❌ "Linter passed" (linter doesn't check compilation)
```

**요구 사항:**
```
✅ Re-read plan → Create checklist → Verify each → Report gaps or completion
❌ "Tests pass, phase complete"
```

**에이전트 위임:**
```
✅ Agent reports success → Check VCS diff → Verify changes → Report actual state
❌ Trust agent report
```

## 적용 시점

**다음 모든 경우의 전에 항상:**
- 성공/완료 주장의 모든 변형
- 만족감의 모든 표현
- 작업 상태에 대한 모든 긍정적 진술
- 커밋, PR 생성, 작업 완료
- 다음 작업으로 넘어가기
- 에이전트에게 위임하기

**규칙이 적용되는 대상:**
- 정확한 문구
- 바꿔 말한 표현과 동의어
- 성공의 함의
- 완료/정확성을 암시하는 모든 소통
