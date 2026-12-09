# 사용자 피드백에 따른 스킬 개선

**날짜:** 2025-11-28
**상태:** 초안
**출처:** 실제 개발 상황에서 superpowers를 사용한 Claude 인스턴스 두 개

---

## 요약

Claude 인스턴스 두 개가 실제 개발 세션에서 상세한 피드백을 보내 왔습니다. 이 피드백은 현재 스킬에 **체계적인 빈틈**이 있음을 보여 줍니다. 스킬을 따랐는데도 막을 수 있었던 버그가 출시되었습니다.

**핵심 통찰:** 이 피드백은 해결책 제안이기 전에 문제 보고입니다. 문제는 실제로 있었고, 해결책은 신중하게 평가해야 합니다.

**핵심 주제:**
1. **검증의 빈틈** - 작업이 성공했는지는 검증하지만, 의도한 결과가 나왔는지는 검증하지 않습니다
2. **프로세스 위생** - 백그라운드 프로세스가 쌓이고 보조 에이전트끼리 서로 간섭합니다
3. **컨텍스트 최적화** - 보조 에이전트가 관련 없는 정보를 너무 많이 받습니다
4. **자기 성찰 부재** - 넘기기 전에 자기 작업을 비판적으로 점검하라는 프롬프트가 없습니다
5. **목(mock) 안전성** - 목이 인터페이스와 어긋나도 감지되지 않습니다
6. **스킬 활성화** - 스킬이 있는데도 읽히지 않고 쓰이지 않습니다

---

## 확인된 문제

### 문제 1: 설정 변경 검증의 빈틈

**무슨 일이 있었나:**
- 보조 에이전트가 "OpenAI 연동"을 테스트했습니다
- `OPENAI_API_KEY` 환경 변수를 설정했습니다
- 상태 200 응답을 받았습니다
- "OpenAI 연동 정상 동작"이라고 보고했습니다
- **그러나** 응답에 `"model": "claude-sonnet-4-20250514"`가 들어 있었습니다. 실제로는 Anthropic을 쓰고 있었습니다

**근본 원인:**
`verification-before-completion`은 작업이 성공했는지는 확인하지만, 결과가 의도한 설정 변경을 반영하는지는 확인하지 않습니다.

**영향:** 높음 - 통합 테스트에 대한 잘못된 확신이 생기고, 버그가 프로덕션에 출시됩니다

**실패 패턴 예시:**
- LLM 제공자 전환 → 상태 200은 확인하지만 모델 이름은 확인하지 않음
- 기능 플래그 활성화 → 오류가 없는지는 확인하지만 기능이 실제로 켜졌는지는 확인하지 않음
- 환경 변경 → 배포 성공은 확인하지만 환경 변수는 확인하지 않음

---

### 문제 2: 백그라운드 프로세스 누적

**무슨 일이 있었나:**
- 세션 중에 보조 에이전트를 여러 개 디스패치했습니다
- 각각이 백그라운드 서버 프로세스를 시작했습니다
- 프로세스가 쌓였습니다(서버 4개 이상 실행 중)
- 오래된 프로세스가 여전히 포트를 점유하고 있었습니다
- 나중에 E2E 테스트가 설정이 다른 낡은 서버에 접속했습니다
- 혼란스럽고 부정확한 테스트 결과가 나왔습니다

**근본 원인:**
보조 에이전트는 상태가 없어서 이전 보조 에이전트의 프로세스를 알지 못합니다. 정리 규약도 없습니다.

**영향:** 중간~높음 - 테스트가 엉뚱한 서버에 접속하고, 거짓 통과/실패가 생기며, 디버깅이 혼란스러워집니다

---

### 문제 3: 보조 에이전트 프롬프트의 컨텍스트 비대화

**무슨 일이 있었나:**
- 표준 방식: 보조 에이전트에게 계획 파일 전체를 읽게 합니다
- 실험: 작업 + 패턴 + 파일 + 검증 명령만 줍니다
- 결과: 더 빠르고 더 집중되며, 한 번에 끝내는 경우가 더 많았습니다

**근본 원인:**
보조 에이전트가 관련 없는 계획 부분에 토큰과 주의를 낭비합니다.

**영향:** 중간 - 실행이 느려지고 실패한 시도가 늘어납니다

**효과가 있었던 방식:**
```
You are adding a single E2E test to packnplay's test suite.

**Your task:** Add `TestE2E_FeaturePrivilegedMode` to `pkg/runner/e2e_test.go`

**What to test:** A local devcontainer feature that requests `"privileged": true`
in its metadata should result in the container running with `--privileged` flag.

**Follow the exact pattern of TestE2E_FeatureOptionValidation** (at the end of the file)

**After writing, run:** `go test -v ./pkg/runner -run TestE2E_FeaturePrivilegedMode -timeout 5m`
```

---

### 문제 4: 넘기기 전 자기 성찰 없음

**무슨 일이 있었나:**
- 자기 성찰 프롬프트를 추가했습니다: "새로운 눈으로 자기 작업을 살펴보세요 - 무엇이 더 나아질 수 있습니까?"
- 작업 5의 구현자는 실패하는 테스트의 원인이 테스트 버그가 아니라 구현 버그임을 알아냈습니다
- 99번째 줄 `strings.Join(metadata.Entrypoint, " ")`가 잘못된 Docker 문법을 만든다는 것까지 추적했습니다
- 자기 성찰이 없었다면 근본 원인 없이 "테스트 실패"라고만 보고했을 것입니다

**근본 원인:**
구현자는 보고하기 전에 한 걸음 물러나 자기 작업을 비판적으로 점검하는 일을 자연스럽게 하지 않습니다.

**영향:** 중간 - 구현자가 직접 잡을 수 있었던 버그가 검토자에게 넘어갑니다

---

### 문제 5: 목-인터페이스 불일치

**무슨 일이 있었나:**
```typescript
// Interface defines close()
interface PlatformAdapter {
  close(): Promise<void>;
}

// Code (BUGGY) calls cleanup()
await adapter.cleanup();

// Mock (MATCHES BUG) defines cleanup()
vi.mock('web-adapter', () => ({
  WebAdapter: vi.fn().mockImplementation(() => ({
    cleanup: vi.fn().mockResolvedValue(undefined),  // Wrong!
  })),
}));
```
- 테스트는 통과했습니다
- 런타임에서 "adapter.cleanup is not a function" 오류로 죽었습니다

**근본 원인:**
목을 인터페이스 정의가 아니라 버그가 있는 코드가 호출하는 것에서 도출했습니다. TypeScript는 메서드 이름이 틀린 인라인 목을 잡아내지 못합니다.

**영향:** 높음 - 테스트가 잘못된 확신을 주고, 런타임에서 크래시가 납니다

**testing-anti-patterns가 이를 막지 못한 이유:**
이 스킬은 목의 동작을 테스트하는 것과 이해 없이 목을 만드는 것은 다루지만, "목은 구현이 아니라 인터페이스에서 도출한다"는 구체적인 패턴은 다루지 않습니다.

---

### 문제 6: 코드 검토자의 파일 접근

**무슨 일이 있었나:**
- 코드 검토자 보조 에이전트를 디스패치했습니다
- 테스트 파일을 찾지 못했습니다: "The file doesn't appear to exist in the repository"
- 파일은 실제로 있었습니다
- 검토자는 먼저 그 파일을 명시적으로 읽어야 한다는 것을 몰랐습니다

**근본 원인:**
검토자 프롬프트에 명시적인 파일 읽기 지시가 들어 있지 않습니다.

**영향:** 낮음~중간 - 검토가 실패하거나 불완전해집니다

---

### 문제 7: 수정 워크플로의 지연

**무슨 일이 있었나:**
- 구현자가 자기 성찰 중에 버그를 찾아냅니다
- 구현자는 고치는 방법을 알고 있습니다
- 현재 워크플로: 보고 → 내가 수정자를 디스패치 → 수정자가 수정 → 내가 검증
- 추가 왕복이 가치는 더하지 않고 지연만 더합니다

**근본 원인:**
구현자가 이미 진단을 마쳤는데도 구현자와 수정자의 역할을 엄격하게 분리합니다.

**영향:** 낮음 - 지연은 있지만 정확성 문제는 없습니다

---

### 문제 8: 스킬이 읽히지 않음

**무슨 일이 있었나:**
- `testing-anti-patterns` 스킬이 있습니다
- 사람도 보조 에이전트도 테스트를 쓰기 전에 읽지 않았습니다
- 일부 문제는 막았을 것입니다(전부는 아닙니다 - 문제 5 참고)

**근본 원인:**
보조 에이전트가 관련 스킬을 읽도록 강제하는 장치가 없습니다. 어떤 프롬프트에도 스킬 읽기가 들어 있지 않습니다.

**영향:** 중간 - 쓰이지 않으면 스킬에 들인 투자가 낭비됩니다

---

## 개선 제안

### 1. verification-before-completion: 설정 변경 검증 추가

**새 섹션 추가:**

```markdown
## Verifying Configuration Changes

When testing changes to configuration, providers, feature flags, or environment:

**Don't just verify the operation succeeded. Verify the output reflects the intended change.**

### Common Failure Pattern

Operation succeeds because *some* valid config exists, but it's not the config you intended to test.

### Examples

| Change | Insufficient | Required |
|--------|-------------|----------|
| Switch LLM provider | Status 200 | Response contains expected model name |
| Enable feature flag | No errors | Feature behavior actually active |
| Change environment | Deploy succeeds | Logs/vars reference new environment |
| Set credentials | Auth succeeds | Authenticated user/context is correct |

### Gate Function

```
BEFORE claiming configuration change works:

1. IDENTIFY: What should be DIFFERENT after this change?
2. LOCATE: Where is that difference observable?
   - Response field (model name, user ID)
   - Log line (environment, provider)
   - Behavior (feature active/inactive)
3. RUN: Command that shows the observable difference
4. VERIFY: Output contains expected difference
5. ONLY THEN: Claim configuration change works

Red flags:
  - "Request succeeded" without checking content
  - Checking status code but not response body
  - Verifying no errors but not positive confirmation
```

**이것이 효과적인 이유:**
작업 성공 여부만이 아니라 의도(INTENT)를 검증하도록 강제합니다.

---

### 2. subagent-driven-development: E2E 테스트용 프로세스 위생 추가

**새 섹션 추가:**

```markdown
## Process Hygiene for E2E Tests

When dispatching subagents that start services (servers, databases, message queues):

### Problem

Subagents are stateless - they don't know about processes started by previous subagents. Background processes persist and can interfere with later tests.

### Solution

**Before dispatching E2E test subagent, include cleanup in prompt:**

```
BEFORE starting any services:
1. Kill existing processes: pkill -f "<service-pattern>" 2>/dev/null || true
2. Wait for cleanup: sleep 1
3. Verify port free: lsof -i :<port> && echo "ERROR: Port still in use" || echo "Port free"

AFTER tests complete:
1. Kill the process you started
2. Verify cleanup: pgrep -f "<service-pattern>" || echo "Cleanup successful"
```

### Example

```
Task: Run E2E test of API server

Prompt includes:
"Before starting the server:
- Kill any existing servers: pkill -f 'node.*server.js' 2>/dev/null || true
- Verify port 3001 is free: lsof -i :3001 && exit 1 || echo 'Port available'

After tests:
- Kill the server you started
- Verify: pgrep -f 'node.*server.js' || echo 'Cleanup verified'"
```

### Why This Matters

- Stale processes serve requests with wrong config
- Port conflicts cause silent failures
- Process accumulation slows system
- Confusing test results (hitting wrong server)
```

**장단점 분석:**
- 프롬프트에 상투적인 문구가 늘어납니다
- 하지만 매우 혼란스러운 디버깅을 막아 줍니다
- E2E 테스트 보조 에이전트에게는 그만한 가치가 있습니다

---

### 3. subagent-driven-development: 간결한 컨텍스트 옵션 추가

**2단계 수정: 보조 에이전트로 작업 실행**

**수정 전:**
```
Read that task carefully from [plan-file].
```

**수정 후:**
```
## Context Approaches

**Full Plan (default):**
Use when tasks are complex or have dependencies:
```
Read Task N from [plan-file] carefully.
```

**Lean Context (for independent tasks):**
Use when task is standalone and pattern-based:
```
You are implementing: [1-2 sentence task description]

File to modify: [exact path]
Pattern to follow: [reference to existing function/test]
What to implement: [specific requirement]
Verification: [exact command to run]

[Do NOT include full plan file]
```

**Use lean context when:**
- Task follows existing pattern (add similar test, implement similar feature)
- Task is self-contained (doesn't need context from other tasks)
- Pattern reference is sufficient (e.g., "follow TestE2E_FeatureOptionValidation")

**Use full plan when:**
- Task has dependencies on other tasks
- Requires understanding of overall architecture
- Complex logic that needs context
```

**예시:**
```
Lean context prompt:

"You are adding a test for privileged mode in devcontainer features.

File: pkg/runner/e2e_test.go
Pattern: Follow TestE2E_FeatureOptionValidation (at end of file)
Test: Feature with `"privileged": true` in metadata results in `--privileged` flag
Verify: go test -v ./pkg/runner -run TestE2E_FeaturePrivilegedMode -timeout 5m

Report: Implementation, test results, any issues."
```

**이것이 효과적인 이유:**
토큰 사용량이 줄고, 집중도가 높아지며, 적절한 경우 더 빨리 끝납니다.

---

### 4. subagent-driven-development: 자기 성찰 단계 추가

**2단계 수정: 보조 에이전트로 작업 실행**

**프롬프트 템플릿에 추가:**

```
When done, BEFORE reporting back:

Take a step back and review your work with fresh eyes.

Ask yourself:
- Does this actually solve the task as specified?
- Are there edge cases I didn't consider?
- Did I follow the pattern correctly?
- If tests are failing, what's the ROOT CAUSE (implementation bug vs test bug)?
- What could be better about this implementation?

If you identify issues during this reflection, fix them now.

Then report:
- What you implemented
- Self-reflection findings (if any)
- Test results
- Files changed
```

**이것이 효과적인 이유:**
구현자가 스스로 찾을 수 있는 버그를 넘기기 전에 잡아냅니다. 기록된 사례: 자기 성찰로 entrypoint 버그를 찾아냈습니다.

**장단점:**
작업당 약 30초가 더 걸리지만, 검토 전에 문제를 잡아냅니다.

---

### 5. requesting-code-review: 명시적 파일 읽기 추가

**code-reviewer 템플릿 수정:**

**맨 앞에 추가:**

```markdown
## Files to Review

BEFORE analyzing, read these files:

1. [List specific files that changed in the diff]
2. [Files referenced by changes but not modified]

Use Read tool to load each file.

If you cannot find a file:
- Check exact path from diff
- Try alternate locations
- Report: "Cannot locate [path] - please verify file exists"

DO NOT proceed with review until you've read the actual code.
```

**이것이 효과적인 이유:**
명시적인 지시가 "파일을 찾을 수 없다"는 문제를 막습니다.

---

### 6. testing-anti-patterns: 목-인터페이스 불일치 안티패턴 추가

**새 안티패턴 6 추가:**

```markdown
## Anti-Pattern 6: Mocks Derived from Implementation

**The violation:**
```typescript
// Code (BUGGY) calls cleanup()
await adapter.cleanup();

// Mock (MATCHES BUG) has cleanup()
const mock = {
  cleanup: vi.fn().mockResolvedValue(undefined)
};

// Interface (CORRECT) defines close()
interface PlatformAdapter {
  close(): Promise<void>;
}
```

**Why this is wrong:**
- Mock encodes the bug into the test
- TypeScript can't catch inline mocks with wrong method names
- Test passes because both code and mock are wrong
- Runtime crashes when real object is used

**The fix:**
```typescript
// ✅ GOOD: Derive mock from interface

// Step 1: Open interface definition (PlatformAdapter)
// Step 2: List methods defined there (close, initialize, etc.)
// Step 3: Mock EXACTLY those methods

const mock = {
  initialize: vi.fn().mockResolvedValue(undefined),
  close: vi.fn().mockResolvedValue(undefined),  // From interface!
};

// Now test FAILS because code calls cleanup() which doesn't exist
// That failure reveals the bug BEFORE runtime
```

### Gate Function

```
BEFORE writing any mock:

  1. STOP - Do NOT look at the code under test yet
  2. FIND: The interface/type definition for the dependency
  3. READ: The interface file
  4. LIST: Methods defined in the interface
  5. MOCK: ONLY those methods with EXACTLY those names
  6. DO NOT: Look at what your code calls

  IF your test fails because code calls something not in mock:
    ✅ GOOD - The test found a bug in your code
    Fix the code to call the correct interface method
    NOT the mock

  Red flags:
    - "I'll mock what the code calls"
    - Copying method names from implementation
    - Mock written without reading interface
    - "The test is failing so I'll add this method to the mock"
```

**Detection:**

When you see runtime error "X is not a function" and tests pass:
1. Check if X is mocked
2. Compare mock methods to interface methods
3. Look for method name mismatches
```

**이것이 효과적인 이유:**
피드백에서 나온 실패 패턴을 정면으로 다룹니다.

---

### 7. subagent-driven-development: 테스트 보조 에이전트에게 스킬 읽기 요구

**작업이 테스트와 관련될 때 프롬프트 템플릿에 추가:**

```markdown
BEFORE writing any tests:

1. Read testing-anti-patterns skill:
   Use Skill tool: superpowers:testing-anti-patterns

2. Apply gate functions from that skill when:
   - Writing mocks
   - Adding methods to production classes
   - Mocking dependencies

This is NOT optional. Tests that violate anti-patterns will be rejected in review.
```

**이것이 효과적인 이유:**
스킬이 존재하기만 하는 데서 그치지 않고 실제로 쓰이도록 보장합니다.

**장단점:**
작업마다 시간이 더 들지만, 한 부류의 버그 전체를 막습니다.

---

### 8. subagent-driven-development: 구현자가 스스로 찾은 문제를 고치도록 허용

**2단계 수정:**

**현재:**
```
Subagent reports back with summary of work.
```

**제안:**
```
Subagent performs self-reflection, then:

IF self-reflection identifies fixable issues:
  1. Fix the issues
  2. Re-run verification
  3. Report: "Initial implementation + self-reflection fix"

ELSE:
  Report: "Implementation complete"

Include in report:
- Self-reflection findings
- Whether fixes were applied
- Final verification results
```

**이것이 효과적인 이유:**
구현자가 이미 고치는 방법을 아는 경우 지연을 줄입니다. 기록된 사례: entrypoint 버그에서 왕복 한 번을 줄일 수 있었습니다.

**장단점:**
프롬프트가 조금 더 복잡해지지만, 처음부터 끝까지는 더 빠릅니다.

---

## 구현 계획

### 1단계: 영향이 크고 위험이 낮은 것(먼저 진행)

1. **verification-before-completion: 설정 변경 검증**
   - 명확한 추가이며 기존 내용을 바꾸지 않습니다
   - 영향이 큰 문제(테스트에 대한 잘못된 확신)를 다룹니다
   - 파일: `skills/verification-before-completion/SKILL.md`

2. **testing-anti-patterns: 목-인터페이스 불일치**
   - 새 안티패턴을 추가할 뿐 기존 내용은 수정하지 않습니다
   - 영향이 큰 문제(런타임 크래시)를 다룹니다
   - 파일: `skills/testing-anti-patterns/SKILL.md`

3. **requesting-code-review: 명시적 파일 읽기**
   - 템플릿에 간단히 추가합니다
   - 구체적인 문제(검토자가 파일을 찾지 못함)를 고칩니다
   - 파일: `skills/requesting-code-review/SKILL.md`

### 2단계: 중간 규모 변경(신중하게 테스트)

4. **subagent-driven-development: 프로세스 위생**
   - 새 섹션을 추가할 뿐 워크플로는 바꾸지 않습니다
   - 영향이 중간~높은 문제(테스트 신뢰성)를 다룹니다
   - 파일: `skills/subagent-driven-development/SKILL.md`

5. **subagent-driven-development: 자기 성찰**
   - 프롬프트 템플릿을 바꿉니다(위험이 더 큽니다)
   - 하지만 버그를 잡아낸다는 기록이 있습니다
   - 파일: `skills/subagent-driven-development/SKILL.md`

6. **subagent-driven-development: 스킬 읽기 요구**
   - 프롬프트 부담이 늘어납니다
   - 하지만 스킬이 실제로 쓰이도록 보장합니다
   - 파일: `skills/subagent-driven-development/SKILL.md`

### 3단계: 최적화(먼저 검증)

7. **subagent-driven-development: 간결한 컨텍스트 옵션**
   - 복잡도가 늘어납니다(접근 방식이 두 가지)
   - 혼란을 일으키지 않는지 검증이 필요합니다
   - 파일: `skills/subagent-driven-development/SKILL.md`

8. **subagent-driven-development: 구현자가 직접 수정하도록 허용**
   - 워크플로가 바뀝니다(위험이 더 큽니다)
   - 버그 수정이 아니라 최적화입니다
   - 파일: `skills/subagent-driven-development/SKILL.md`

---

## 열린 질문

1. **간결한 컨텍스트 접근:**
   - 패턴 기반 작업의 기본값으로 삼아야 하는가?
   - 어느 방식을 쓸지 어떻게 정하는가?
   - 너무 간결해서 중요한 컨텍스트를 놓칠 위험은 없는가?

2. **자기 성찰:**
   - 단순한 작업을 눈에 띄게 느리게 만들지 않는가?
   - 복잡한 작업에만 적용해야 하는가?
   - 성찰이 형식적인 절차가 되는 "성찰 피로"를 어떻게 막는가?

3. **프로세스 위생:**
   - subagent-driven-development에 둘 것인가, 별도 스킬로 둘 것인가?
   - E2E 테스트 외의 워크플로에도 적용되는가?
   - 프로세스가 유지되어야 하는 경우(개발 서버)는 어떻게 다루는가?

4. **스킬 읽기 강제:**
   - 모든 보조 에이전트에게 관련 스킬을 읽도록 요구해야 하는가?
   - 프롬프트가 너무 길어지는 것을 어떻게 막는가?
   - 문서를 과하게 늘려 초점을 잃을 위험은 없는가?

---

## 성공 지표

이 개선이 효과가 있는지 어떻게 알 수 있을까요?

1. **설정 검증:**
   - "테스트는 통과했지만 엉뚱한 설정이 쓰였다"는 사례가 0건
   - Jesse가 "그건 실제로 당신이 생각하는 걸 테스트하는 게 아닙니다"라고 말하지 않음

2. **프로세스 위생:**
   - "테스트가 엉뚱한 서버에 접속했다"는 사례가 0건
   - E2E 테스트 실행 중 포트 충돌 오류 없음

3. **목-인터페이스 불일치:**
   - "테스트는 통과하는데 런타임에서 메서드가 없어 크래시가 난다"는 사례가 0건
   - 목과 인터페이스 사이에 메서드 이름 불일치 없음

4. **자기 성찰:**
   - 측정 가능: 구현자 보고서에 자기 성찰 결과가 들어 있는가?
   - 정성적: 코드 검토까지 가는 버그가 줄었는가?

5. **스킬 읽기:**
   - 보조 에이전트 보고서가 스킬의 게이트 함수를 언급함
   - 코드 검토에서 안티패턴 위반이 줄어듦

---

## 위험과 완화

### 위험: 프롬프트 비대화
**문제:** 요구 사항을 전부 추가하면 프롬프트가 감당하기 어려워집니다
**완화:**
- 구현을 단계별로 나눕니다(한꺼번에 추가하지 않습니다)
- 일부 추가 사항은 조건부로 만듭니다(E2E 위생은 E2E 테스트에만)
- 작업 유형별 템플릿을 고려합니다

### 위험: 분석 마비
**문제:** 성찰과 검증이 너무 많으면 실행이 느려집니다
**완화:**
- 게이트 함수는 빠르게 유지합니다(몇 분이 아니라 몇 초)
- 간결한 컨텍스트는 처음에는 선택 사항으로 둡니다
- 작업 완료 시간을 모니터링합니다

### 위험: 잘못된 안도감
**문제:** 체크리스트를 따른다고 정확성이 보장되지는 않습니다
**완화:**
- 게이트 함수는 최댓값이 아니라 최솟값임을 강조합니다
- 스킬에 "판단력을 발휘하라"는 표현을 유지합니다
- 스킬은 흔한 실패를 잡을 뿐 모든 실패를 잡지는 못한다고 문서화합니다

### 위험: 스킬 분기
**문제:** 스킬마다 충돌하는 조언을 줍니다
**완화:**
- 모든 스킬에 걸친 변경 사항을 검토해 일관성을 확인합니다
- 스킬이 서로 어떻게 상호작용하는지 문서화합니다(Integration 섹션)
- 배포 전에 실제 시나리오로 테스트합니다

---

## 권고

**1단계는 즉시 진행합니다:**
- verification-before-completion: 설정 변경 검증
- testing-anti-patterns: 목-인터페이스 불일치
- requesting-code-review: 명시적 파일 읽기

**2단계는 확정하기 전에 Jesse와 함께 테스트합니다:**
- 자기 성찰의 영향에 대한 피드백을 받습니다
- 프로세스 위생 접근 방식을 검증합니다
- 스킬 읽기 요구가 그 부담만큼 가치가 있는지 확인합니다

**3단계는 검증이 끝날 때까지 보류합니다:**
- 간결한 컨텍스트는 실제 환경에서의 테스트가 필요합니다
- 구현자 수정 워크플로 변경은 신중한 평가가 필요합니다

이 변경은 사용자가 기록한 실제 문제를 다루면서, 스킬이 오히려 나빠질 위험을 최소화합니다.
