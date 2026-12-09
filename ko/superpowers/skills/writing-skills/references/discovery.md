# 발견을 위한 SKILL.md 작성

superpowers:writing-skills의 일부입니다. SKILL.md 템플릿과, 에이전트가 스킬을 찾고
읽도록 스킬의 이름을 짓고, 설명하고, 크기를 정하는 방법을 다룹니다.

## SKILL.md 구조

**머리말 (YAML):**
- 필수 필드 두 개: `name`과 `description` (지원하는 모든 필드는 [agentskills.io/specification](https://agentskills.io/specification) 참조)
- 총 1024자 이하
- `name`: 문자, 숫자, 하이픈만 사용(괄호나 특수 문자 불가)
- `description`: 3인칭이며 사용할 때**만** 설명(무엇을 하는지는 쓰지 않음)
  - 트리거 조건에 집중하도록 "Use when..."으로 시작
  - 구체적인 증상, 상황, 맥락을 포함
  - **스킬의 프로세스나 워크플로를 절대 요약하지 않음**(이유는 아래 스킬 발견 최적화 참조)
  - 가능하면 500자 이하로 유지

```markdown
---
name: Skill-Name-With-Hyphens
description: Use when [specific triggering conditions and symptoms]
---

# Skill Name

## Overview
What is this? Core principle in 1-2 sentences.

## When to Use
[Small inline flowchart IF decision non-obvious]

Bullet list with SYMPTOMS and use cases
When NOT to use

## Core Pattern (for techniques/patterns)
Before/after code comparison

## Quick Reference
Table or bullets for scanning common operations

## Implementation
Inline code for simple patterns
Link to file for heavy reference or reusable tools

## Common Mistakes
What goes wrong + fixes

## Real-World Impact (optional)
Concrete results
```


## 스킬 발견 최적화 (SDO)

**발견에 결정적:** 미래의 에이전트가 당신의 스킬을 찾을 수 있어야 합니다

### 1. 풍부한 description 필드

**목적:** 에이전트는 description을 읽고 주어진 작업에 어떤 스킬을 불러올지 정합니다. "지금 이 스킬을 읽어야 하는가?"에 답하도록 쓰십시오.

**형식:** 트리거 조건에 집중하도록 "Use when..."으로 시작합니다

**중요: description = 언제 쓰는지, 스킬이 무엇을 하는지가 아님**

description은 트리거 조건만 설명해야 합니다. description에 스킬의 프로세스나 워크플로를 요약하지 마십시오.

**이것이 중요한 이유:** 테스트에서, description이 스킬의 워크플로를 요약하면 에이전트가 스킬 전체 내용을 읽는 대신 description을 따를 수 있다는 점이 드러났습니다. "작업 사이의 코드 검토"라고 쓴 description 때문에, 스킬의 순서도에는 검토가 두 번(명세 준수, 그다음 코드 품질) 있다고 분명히 나와 있는데도 에이전트는 검토를 한 번만 했습니다.

description을 "Use when executing implementation plans with independent tasks"(워크플로 요약 없음)로 바꾸자, 에이전트가 순서도를 제대로 읽고 2단계 검토 프로세스를 따랐습니다.

**함정:** 워크플로를 요약하는 description은 에이전트가 택할 지름길을 만듭니다. 스킬 본문은 에이전트가 건너뛰는 문서가 됩니다.

```yaml
# ❌ BAD: Summarizes workflow - agents may follow this instead of reading skill
description: Use when executing plans - dispatches subagent per task with code review between tasks

# ❌ BAD: Too much process detail
description: Use for TDD - write test first, watch it fail, write minimal code, refactor

# ✅ GOOD: Just triggering conditions, no workflow summary
description: Use when executing implementation plans with independent tasks in the current session

# ✅ GOOD: Triggering conditions only
description: Use when implementing any feature or bugfix, before writing implementation code
```

**내용:**
- 이 스킬이 적용된다는 신호가 되는 구체적인 트리거, 증상, 상황을 사용합니다
- *언어에 한정된 증상*(setTimeout, sleep)이 아니라 *문제*(경쟁 조건, 일관되지 않은 동작)를 설명합니다
- 스킬 자체가 특정 기술에 한정되지 않는 한 트리거는 기술에 구애받지 않게 씁니다
- 스킬이 특정 기술에 한정된다면 트리거에 그 점을 분명히 합니다
- 3인칭으로 씁니다(시스템 프롬프트에 주입됨)
- **스킬의 프로세스나 워크플로를 절대 요약하지 않습니다**

```yaml
# ❌ BAD: Too abstract, vague, doesn't include when to use
description: For async testing

# ❌ BAD: First person
description: I can help you with async tests when they're flaky

# ❌ BAD: Mentions technology but skill isn't specific to it
description: Use when tests use setTimeout/sleep and are flaky

# ✅ GOOD: Starts with "Use when", describes problem, no workflow
description: Use when tests have race conditions, timing dependencies, or pass/fail inconsistently

# ✅ GOOD: Technology-specific skill with explicit trigger
description: Use when using React Router and handling authentication redirects
```

### 2. 키워드 포괄

에이전트가 검색할 만한 단어를 사용합니다.
- 오류 메시지: "Hook timed out", "ENOTEMPTY", "race condition"
- 증상: "flaky", "hanging", "zombie", "pollution"
- 동의어: "timeout/hang/freeze", "cleanup/teardown/afterEach"
- 도구: 실제 명령, 라이브러리 이름, 파일 유형

### 3. 설명적인 이름 짓기

**능동태, 동사 우선을 사용합니다.**
- ✅ `skill-creation`이 아니라 `creating-skills`
- ✅ `async-test-helpers`가 아니라 `condition-based-waiting`

### 4. 토큰 효율 (중요)

**문제:** 시작하기 스킬과 자주 참조되는 스킬은 모든 대화에 로드됩니다. 토큰 하나하나가 중요합니다.

**목표 단어 수:**
- 시작하기 워크플로: 각각 150단어 미만
- 자주 로드되는 스킬: 합계 200단어 미만
- 그 밖의 스킬: 500단어 미만(그래도 간결하게)

**기법:**

**세부 사항은 도구 도움말로 넘깁니다:**
```bash
# ❌ BAD: Document all flags in SKILL.md
search-conversations supports --text, --both, --after DATE, --before DATE, --limit N

# ✅ GOOD: Reference --help
search-conversations supports multiple modes and filters. Run --help for details.
```

**상호 참조를 사용합니다:**
```markdown
# ❌ BAD: Repeat workflow details
When searching, dispatch subagent with template...
[20 lines of repeated instructions]

# ✅ GOOD: Reference other skill
Always use subagents (50-100x context savings). REQUIRED: Use [other-skill-name] for workflow.
```

**예시를 압축합니다:**
```markdown
# ❌ BAD: Verbose example (42 words)
your human partner: "How did we handle authentication errors in React Router before?"
You: I'll search past conversations for React Router authentication patterns.
[Dispatch subagent with search query: "React Router authentication error handling 401"]

# ✅ GOOD: Minimal example (20 words)
Partner: "How did we handle auth errors in React Router?"
You: Searching...
[Dispatch subagent → synthesis]
```

**중복을 없앱니다:**
- 상호 참조한 스킬에 있는 내용을 반복하지 않습니다
- 명령만 봐도 뻔한 것을 설명하지 않습니다
- 같은 패턴의 예시를 여러 개 넣지 않습니다

**검증:**
```bash
wc -w skills/path/SKILL.md
# getting-started workflows: aim for <150 each
# Other frequently-loaded: aim for <200 total
```

**당신이 하는 일이나 핵심 통찰로 이름을 짓습니다:**
- ✅ `async-test-helpers`보다 `condition-based-waiting`
- ✅ `skill-usage`가 아니라 `using-skills`
- ✅ `data-structure-refactoring`보다 `flatten-with-flags`
- ✅ `debugging-techniques`보다 `root-cause-tracing`

**프로세스에는 동명사(-ing)가 잘 맞습니다:**
- `creating-skills`, `testing-skills`, `debugging-with-logs`
- 능동적이며, 지금 하는 행동을 설명합니다

### 5. 다른 스킬 상호 참조

**다른 스킬을 참조하는 문서를 쓸 때:**

스킬 이름만 쓰고, 필수 여부를 분명히 표시합니다.
- ✅ 좋음: `**REQUIRED SUB-SKILL:** Use superpowers:test-driven-development`
- ✅ 좋음: `**REQUIRED BACKGROUND:** You MUST understand superpowers:systematic-debugging`
- ❌ 나쁨: `See skills/testing/test-driven-development` (필수인지 불분명)
- ❌ 나쁨: `@skills/testing/test-driven-development/SKILL.md` (강제 로드되어 컨텍스트를 낭비)

**@ 링크를 쓰지 않는 이유:** `@` 문법은 파일을 즉시 강제 로드하여, 필요하기도 전에 컨텍스트를 20만 토큰 넘게 소모합니다.
