---
name: dispatching-parallel-agents
description: 공유 상태나 순차적 의존성 없이 진행할 수 있는 독립적인 작업이 2개 이상일 때 사용합니다
---

# 병렬 에이전트 디스패치

## 개요

당신은 격리된 컨텍스트를 가진 전문 에이전트에게 작업을 위임합니다. 그들의 지시와 컨텍스트를 정확하게 구성함으로써, 에이전트가 초점을 유지하고 작업에 성공하도록 합니다. 에이전트는 당신 세션의 컨텍스트나 이력을 절대 물려받아서는 안 됩니다. 그들에게 필요한 것만 정확히 구성해 주십시오. 이렇게 하면 조율 작업을 위한 당신 자신의 컨텍스트도 보존됩니다.

서로 무관한 실패가 여러 개(다른 테스트 파일, 다른 서브시스템, 다른 버그)일 때 순차적으로 조사하면 시간이 낭비됩니다. 각 조사는 독립적이므로 병렬로 진행할 수 있습니다.

**핵심 원칙:** 독립적인 문제 영역마다 에이전트를 하나씩 디스패치하십시오. 동시에 일하게 하십시오.

## 사용 시점

```dot
digraph when_to_use {
    "Multiple failures?" [shape=diamond];
    "Are they independent?" [shape=diamond];
    "Single agent investigates all" [shape=box];
    "One agent per problem domain" [shape=box];
    "Can they work in parallel?" [shape=diamond];
    "Sequential agents" [shape=box];
    "Parallel dispatch" [shape=box];

    "Multiple failures?" -> "Are they independent?" [label="yes"];
    "Are they independent?" -> "Single agent investigates all" [label="no - related"];
    "Are they independent?" -> "Can they work in parallel?" [label="yes"];
    "Can they work in parallel?" -> "Parallel dispatch" [label="yes"];
    "Can they work in parallel?" -> "Sequential agents" [label="no - shared state"];
}
```

**다음 경우에 사용합니다:**
- 서로 다른 근본 원인으로 3개 이상의 테스트 파일이 실패함
- 여러 서브시스템이 각각 독립적으로 망가짐
- 각 문제를 다른 문제의 컨텍스트 없이 이해할 수 있음
- 조사들 사이에 공유 상태가 없음

**다음 경우에는 사용하지 않습니다:**
- 실패들이 서로 관련됨(하나를 고치면 다른 것도 고쳐질 수 있음)
- 전체 시스템 상태를 이해해야 함
- 에이전트들이 서로 간섭할 수 있음

## 패턴

### 1. 독립적인 영역 식별

무엇이 망가졌는지에 따라 실패를 묶습니다.
- 파일 A 테스트: 도구 승인 흐름
- 파일 B 테스트: 배치 완료 동작
- 파일 C 테스트: 중단(abort) 기능

각 영역은 독립적입니다. 도구 승인을 고쳐도 중단 테스트에는 영향이 없습니다.

### 2. 집중된 에이전트 작업 만들기

각 에이전트에게 주는 것:
- **구체적인 범위:** 테스트 파일 하나 또는 서브시스템 하나
- **명확한 목표:** 이 테스트들을 통과시키기
- **제약:** 다른 코드는 변경하지 않기
- **기대 출력:** 발견한 것과 고친 것의 요약

### 3. 병렬로 디스패치

세 보조 에이전트 디스패치를 모두 같은 응답에서 내보냅니다. 그러면 병렬로 실행됩니다.

```text
Subagent (general-purpose): "Fix agent-tool-abort.test.ts failures"
Subagent (general-purpose): "Fix batch-completion-behavior.test.ts failures"
Subagent (general-purpose): "Fix tool-approval-race-conditions.test.ts failures"
# All three run concurrently.
```

한 응답에 디스패치 호출이 여러 개 = 병렬 실행. 응답당 하나 = 순차 실행.

### 4. 검토와 통합

에이전트가 돌아오면:
- 각 요약을 읽습니다
- 수정들이 충돌하지 않는지 확인합니다
- 전체 테스트 스위트를 실행합니다
- 모든 변경을 통합합니다

## 에이전트 프롬프트 구조

좋은 에이전트 프롬프트는 다음과 같습니다.
1. **집중됨** - 명확한 문제 영역 하나
2. **자기 완결적** - 문제를 이해하는 데 필요한 모든 컨텍스트 포함
3. **출력이 구체적** - 에이전트가 무엇을 반환해야 하는가?

```markdown
src/agents/agent-tool-abort.test.ts에서 실패하는 테스트 3개를 고치십시오.

1. "should abort tool with partial output capture" - 메시지에 'interrupted at'이 있어야 함
2. "should handle mixed completed and aborted tools" - 빠른 도구가 완료되지 않고 중단됨
3. "should properly track pendingToolCount" - 결과 3개를 기대하지만 0개를 받음

이것들은 타이밍/경쟁 상태 문제입니다. 당신의 작업:

1. 테스트 파일을 읽고 각 테스트가 무엇을 검증하는지 이해합니다
2. 근본 원인을 찾습니다. 타이밍 문제인가, 실제 버그인가?
3. 다음 방식으로 고칩니다.
   - 임의의 타임아웃을 이벤트 기반 대기로 교체
   - 중단 구현에서 버그를 발견하면 수정
   - 테스트가 변경된 동작을 검증하는 것이라면 테스트 기대값 조정

타임아웃만 늘리지 마십시오. 진짜 문제를 찾으십시오.

반환: 발견한 것과 고친 것의 요약.
```

## 흔한 실수

**❌ 너무 넓음:** "모든 테스트를 고쳐라" - 에이전트가 길을 잃음
**✅ 구체적:** "agent-tool-abort.test.ts를 고쳐라" - 집중된 범위

**❌ 컨텍스트 없음:** "경쟁 상태를 고쳐라" - 에이전트가 어디인지 모름
**✅ 컨텍스트 제공:** 오류 메시지와 테스트 이름을 붙여 넣음

**❌ 제약 없음:** 에이전트가 모든 것을 리팩터링할 수 있음
**✅ 제약 제공:** "프로덕션 코드는 변경하지 마라" 또는 "테스트만 고쳐라"

**❌ 모호한 출력:** "고쳐라" - 무엇이 바뀌었는지 알 수 없음
**✅ 구체적:** "근본 원인과 변경 사항의 요약을 반환하라"

## 사용하지 말아야 할 때

**관련된 실패:** 하나를 고치면 다른 것도 고쳐질 수 있으므로 먼저 함께 조사하십시오
**전체 컨텍스트가 필요함:** 이해하려면 시스템 전체를 봐야 합니다
**탐색적 디버깅:** 아직 무엇이 망가졌는지 모릅니다
**공유 상태:** 에이전트들이 서로 간섭합니다(같은 파일을 편집하거나 같은 리소스를 사용)

## 세션의 실제 사례

**시나리오:** 대규모 리팩터링 후 3개 파일에 걸쳐 6개의 테스트 실패

**실패:**
- agent-tool-abort.test.ts: 3개 실패(타이밍 문제)
- batch-completion-behavior.test.ts: 2개 실패(도구가 실행되지 않음)
- tool-approval-race-conditions.test.ts: 1개 실패(실행 횟수 = 0)

**결정:** 독립적인 영역입니다. 중단 로직, 배치 완료, 경쟁 상태는 서로 별개입니다.

**디스패치:**
```
Agent 1 → Fix agent-tool-abort.test.ts
Agent 2 → Fix batch-completion-behavior.test.ts
Agent 3 → Fix tool-approval-race-conditions.test.ts
```

**결과:**
- 에이전트 1: 타임아웃을 이벤트 기반 대기로 교체
- 에이전트 2: 이벤트 구조 버그 수정(threadId가 잘못된 위치에 있었음)
- 에이전트 3: 비동기 도구 실행이 끝나기를 기다리도록 추가

**통합:** 모든 수정이 독립적이어서 충돌이 없었고, 전체 스위트가 통과(green)했습니다

## 검증

에이전트가 돌아온 뒤:
1. **각 요약 검토** - 무엇이 바뀌었는지 이해합니다
2. **충돌 확인** - 에이전트들이 같은 코드를 편집했는가?
3. **전체 스위트 실행** - 모든 수정이 함께 작동하는지 검증합니다
4. **표본 점검** - 에이전트도 체계적인 실수를 할 수 있습니다
