---
name: requesting-code-review
description: 작업을 완료할 때, 주요 기능을 구현할 때, 또는 병합 전에 작업이 요구사항을 충족하는지 검증할 때 사용합니다
---

# 코드 검토 요청하기

문제가 연쇄적으로 번지기 전에 잡아내도록 코드 검토자 보조 에이전트를 투입합니다. 검토자는 평가를 위해 정밀하게 다듬은 맥락만 받으며, 당신의 세션 기록은 절대 받지 않습니다.

**핵심 원칙:** 일찍, 자주 검토하라.

## 검토를 요청해야 하는 때

**필수:**
- 보조 에이전트 주도 개발에서 각 작업을 마친 뒤
- 주요 기능을 완료한 뒤
- main에 병합하기 전

**선택이지만 가치 있음:**
- 막혔을 때 (새로운 관점)
- 리팩터링 전 (기준선 점검)
- 복잡한 버그를 고친 뒤

## 요청하는 방법

**1. git SHA 구하기:**
```bash
BASE_SHA=$(git rev-parse HEAD~1)  # 또는: git merge-base origin/main HEAD
HEAD_SHA=$(git rev-parse HEAD)
```

**2. 코드 검토자 보조 에이전트 투입:**

`general-purpose` 보조 에이전트를 투입하되, [code-reviewer.md](code-reviewer.md)의 템플릿을 채워서 사용합니다

**플레이스홀더:**
- `{DESCRIPTION}` - 만든 것에 대한 간단한 요약
- `{PLAN_OR_REQUIREMENTS}` - 그것이 해야 하는 일
- `{BASE_SHA}` - 시작 커밋
- `{HEAD_SHA}` - 종료 커밋

**3. 피드백에 대응하기:**
- Critical 문제는 즉시 고칩니다
- Important 문제는 진행하기 전에 고칩니다
- Minor 문제는 나중을 위해 기록해 둡니다
- 검토자가 틀렸다면 반박합니다 (근거와 함께)

## 예시

```
[방금 Task 2: 검증 함수 추가를 완료함]

You: 진행하기 전에 코드 검토를 요청하겠습니다.

BASE_SHA=$(git log --oneline | grep "Task 1" | head -1 | cut -d' ' -f1)
HEAD_SHA=$(git rev-parse HEAD)

[코드 검토자 보조 에이전트 투입]
  DESCRIPTION: Added verifyIndex() and repairIndex() with 4 issue types
  PLAN_OR_REQUIREMENTS: Task 2 from docs/superpowers/plans/deployment-plan.md
  BASE_SHA: a7981ec
  HEAD_SHA: 3df7661

[보조 에이전트 응답]:
  Strengths: Clean architecture, real tests
  Issues:
    Important: Missing progress indicators
    Minor: Magic number (100) for reporting interval
  Assessment: Ready to proceed

You: [진행 표시기를 고침]
[Task 3으로 계속]
```

## 흔한 착각 → 바로잡기

| 흔한 착각 | 바로잡기 |
|--------|---------|
| "검토자를 투입하지 않고 diff를 내가 직접 검토하면 되지" | 당신은 조율자입니다. diff를 인라인으로 검토하면 작업을 계속 끌고 가는 데 필요한 컨텍스트 창을 소모합니다. 검토자 보조 에이전트를 투입하십시오. diff와 평가는 그쪽 컨텍스트에 두고, 당신에게는 발견 사항만 돌아옵니다. |
| "검토자가 변경을 이해하려면 내 세션 전체 기록이 필요해" | 정밀하게 다듬은 맥락을 건네고, 세션 기록은 절대 건네지 마십시오. 그래야 검토자가 당신의 사고 과정이 아니라 작업 산출물에 집중합니다. |

## 위험 신호

**절대 하지 말 것:**
- "간단하니까"라며 검토를 건너뛰기
- Critical 문제를 무시하기
- 고치지 않은 Important 문제를 둔 채 진행하기
- 타당한 기술적 피드백과 다투기

**검토자가 틀렸다면:**
- 기술적 근거로 반박합니다
- 동작함을 증명하는 코드/테스트를 보여 줍니다
- 설명을 요청합니다

템플릿은 여기를 참고하십시오: [code-reviewer.md](code-reviewer.md)
