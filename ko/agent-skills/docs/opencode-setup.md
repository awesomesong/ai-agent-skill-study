# OpenCode 설정

이 가이드는 OpenCode에서 Agent Skills를 사용하는 방법을 설명합니다. 재사용할 자산은 `skills/` 디렉터리의 마크다운 스킬입니다. 이 저장소 루트의 `AGENTS.md` 파일은 저장소 범위 파일이므로 다른 프로젝트로 복사하면 안 됩니다.

## 개요

OpenCode는 여러 위치에서 스킬을 찾습니다. Agent Skills는 선택할 수 있는 두 가지 사용 방식을 제공합니다.

- **에이전트 주도 워크플로:** 내장 `skill` 도구와, 자기 저장소용으로 직접 작성한 프로젝트 로컬 `AGENTS.md`를 통해 스킬이 자동으로 선택됩니다.
- **명령 주도 워크플로:** `.opencode/commands/`로 수명 주기 명령을 직접 호출합니다(선택 사항).

## 설치

스킬을 프로젝트에 가져오는 방법은 두 가지입니다.

1. `skills` CLI로 설치합니다(가장 빠릅니다).
2. 이 저장소를 복제하고 스킬 디렉터리를 직접 복사합니다.

어느 쪽이든 끝난 뒤에는 자기 프로젝트 로컬 `AGENTS.md`를 만들고, 필요하면 `.opencode/commands/*.md` 파일을 복사하세요.

### 방법 1: `npx skills`로 설치

가장 빠른 길은 오픈 소스 [`skills` CLI](https://github.com/vercel-labs/skills)입니다.

```bash
npx skills add addyosmani/agent-skills            # install selected skills
npx skills add addyosmani/agent-skills --list     # browse before installing
```

스킬 하나만 설치하려면 이렇게 합니다.

```bash
npx skills add addyosmani/agent-skills --skill spec-driven-development
```

기본적으로 `npx skills`는 도구별 디렉터리(주로 `.claude/skills/` 또는 공유 위치)에 설치합니다. OpenCode는 `.claude/skills/<name>/SKILL.md`와 범용 `.agents/skills/<name>/SKILL.md` 경로를 읽기 때문에 그곳에 둔 스킬도 찾아냅니다.

스킬이 OpenCode가 검색하지 않는 곳에 설치되었다면 아래에 나열한 탐색 경로 중 하나로 복사하거나 심볼릭 링크를 만드세요. 예를 들면 이렇습니다.

```bash
mkdir -p .opencode/skills
cp -r .claude/skills/<skill-name> .opencode/skills/
```

### 방법 2: 이 저장소 복제

1. 저장소를 복제합니다.

```bash
git clone https://github.com/addyosmani/agent-skills.git
```

2. 원하는 스킬을 OpenCode 스킬 탐색 경로 중 하나로 복사합니다.

#### 프로젝트 로컬 설치

```bash
mkdir -p .opencode/skills
cp -r /path/to/agent-skills/skills/<skill-name> .opencode/skills/
```

예를 들어 `spec-driven-development`와 `incremental-implementation`을 설치하려면 이렇게 합니다.

```bash
mkdir -p .opencode/skills
cp -r /path/to/agent-skills/skills/spec-driven-development .opencode/skills/
cp -r /path/to/agent-skills/skills/incremental-implementation .opencode/skills/
```

#### 전역 설치

```bash
mkdir -p ~/.config/opencode/skills
cp -r /path/to/agent-skills/skills/<skill-name> ~/.config/opencode/skills/
```

#### 호환 경로

OpenCode는 Claude 호환 경로나 범용 에이전트 경로에 둔 스킬도 찾아냅니다.

- `.claude/skills/<name>/SKILL.md`
- `~/.claude/skills/<name>/SKILL.md`
- `.agents/skills/<name>/SKILL.md`
- `~/.agents/skills/<name>/SKILL.md`

이미 Claude Code와 OpenCode가 스킬을 공유하고 있다면 이 위치들 중 어느 것이든 괜찮습니다.

### 복사할 대상

`skills/` 아래의 디렉터리(예: `skills/spec-driven-development/`)를 복사합니다. 각 디렉터리에는 `SKILL.md` 파일이 있어야 합니다. 저장소 루트의 `AGENTS.md`나 `CLAUDE.md`는 복사하지 마세요. 이 파일들은 이 저장소 자체의 개발을 설정하는 파일입니다.

## 프로젝트 `AGENTS.md`

**자기 프로젝트** 루트에 `AGENTS.md`를 만드세요. 설치한 스킬을 언제 어떻게 호출할지 OpenCode에 알려 주는 시스템 프롬프트입니다. `addyosmani/agent-skills`의 저장소 범위 `AGENTS.md`와 달리 이 파일은 자기 프로젝트의 것이므로 자신의 스택에 맞게 고쳐야 합니다.

프로젝트의 `AGENTS.md`에 붙여 넣을 수 있는 템플릿은 다음과 같습니다.

```markdown
# Agent Skills (OpenCode)

이 프로젝트는 `.opencode/skills/`(또는 호환 경로)에 설치된 스킬을 사용합니다.

## 핵심 규칙

- 작업이 어떤 스킬과 맞으면 행동하기 전에 `skill` 도구로 그 스킬을 호출합니다.
- 스킬은 `.opencode/skills/<skill-name>/SKILL.md`에 있습니다.
- 스킬 워크플로를 엄격하게 따르고, 일부만 적용하지 않습니다.
- 스킬이 요구하는 명세, 계획, 테스트 같은 필수 단계는 절대 건너뛰지 않습니다.

## 의도 → 스킬 매핑

사용자의 의도를 알맞은 스킬에 자동으로 연결합니다.

- 기능 / 새로운 기능 → `spec-driven-development`, 이어서 `incremental-implementation`과 `test-driven-development`
- 계획 / 작업 분해 → `planning-and-task-breakdown`
- 버그 / 실패 / 예상 밖 동작 → `debugging-and-error-recovery`
- 코드 검토 → `code-review-and-quality`
- 리팩터링 / 단순화 → `code-simplification`
- API 또는 인터페이스 설계 → `api-and-interface-design`
- UI 작업 → `frontend-ui-engineering`

## 실행 모델

모든 요청에 대해 다음을 따릅니다.

1. 적용할 스킬이 있는지 판단합니다(가능성이 작더라도 확인합니다).
2. `skill({ name: "<skill-name>" })`로 스킬을 불러옵니다.
3. 스킬 워크플로를 그대로 따릅니다.
4. 필수 단계가 끝난 뒤에만 구현으로 넘어갑니다.
```

이것을 프로젝트 루트에 `AGENTS.md`로 저장하세요. OpenCode가 자동으로 불러옵니다.

> **참고:** `addyosmani/agent-skills` 저장소 안의 루트 `AGENTS.md`는 이 저장소에서 작업하는 기여자를 위한 것이며 다른 프로젝트로 복사하면 안 됩니다. [CONTRIBUTING.md](../CONTRIBUTING.md#repo-scoped-files)를 보세요.

## 동작 방식

### 1. 스킬 탐색

OpenCode는 다음 경로를 순서대로 살핍니다(프로젝트 로컬이 먼저, 그다음이 전역).

- `.opencode/skills/<name>/SKILL.md`
- `~/.config/opencode/skills/<name>/SKILL.md`
- `.claude/skills/<name>/SKILL.md`
- `~/.claude/skills/<name>/SKILL.md`
- `.agents/skills/<name>/SKILL.md`
- `~/.agents/skills/<name>/SKILL.md`

각 스킬에는 머리말에 유효한 `name`과 `description`을 갖춘 `SKILL.md` 파일이 있어야 합니다.

### 2. 자동 스킬 호출

프로젝트의 `AGENTS.md`가 에이전트에게 스킬을 사용하라고 지시하면, 에이전트는 모든 요청을 평가해 알맞은 스킬에 연결합니다.

예시:

- "기능 만들기" → `incremental-implementation` + `test-driven-development`
- "시스템 설계" → `spec-driven-development`
- "버그 고치기" → `debugging-and-error-recovery`
- "이 코드 검토" → `code-review-and-quality`

### 3. 수명 주기 매핑(암묵적 명령)

OpenCode에는 슬래시 명령이 꼭 필요하지는 않지만, 선호한다면 다음 절을 보세요. 에이전트 주도 모드에서는 수명 주기가 암묵적으로 매핑됩니다.

- DEFINE → `spec-driven-development`
- PLAN → `planning-and-task-breakdown`
- BUILD → `incremental-implementation` + `test-driven-development`
- VERIFY → `debugging-and-error-recovery`
- REVIEW → `code-review-and-quality`
- SHIP → `shipping-and-launch`

### 선택 사항인 슬래시 명령 복사

명시적인 명령을 선호한다면 이 저장소의 예시 명령 파일을 프로젝트로 복사하고, 설치한 스킬을 호출하도록 고치세요.

```bash
mkdir -p .opencode/commands
cp /path/to/agent-skills/.opencode/commands/*.md .opencode/commands/
```

> **참고:** 이 저장소는 현재 `main`에 `.opencode/commands/*.md`를 포함하고 있지 않습니다. 직접 명령 파일을 만들거나, 추가를 제안하는 PR #200을 지켜보세요. 파일이 생기면 위의 방식이 그대로 적용됩니다.

전형적인 명령 파일은 다음과 같습니다.

```markdown
---
description: Break work into small verifiable tasks
---

Invoke the planning-and-task-breakdown skill. Read the spec and create tasks with acceptance criteria.
```

이것을 `.opencode/commands/plan.md`로 저장하면 OpenCode에서 `/plan`을 쓸 수 있습니다.

## 사용 예시

### 예시 1: 기능 개발

사용자:
```
Add authentication to this app
```

에이전트의 동작:
- 기능 작업임을 감지합니다
- `spec-driven-development`를 호출합니다
- 코드를 쓰기 전에 명세를 만듭니다
- 계획과 구현 스킬로 넘어갑니다

### 예시 2: 버그 수정

사용자:
```
This endpoint is returning 500 errors
```

에이전트의 동작:
- `debugging-and-error-recovery`를 호출합니다
- 재현 → 위치 특정 → 수정 → 방어 장치 추가

### 예시 3: 코드 검토

사용자:
```
Review this PR
```

에이전트의 동작:
- `code-review-and-quality`를 호출합니다
- 정확성, 설계, 가독성 등에 대해 구조화된 검토를 적용합니다

## 에이전트에게 기대하는 것

OpenCode가 제대로 동작하려면 에이전트는 다음을 지켜야 합니다.

- 행동하기 전에 항상 적용할 스킬이 있는지 확인합니다
- 스킬이 적용될 때는 `skill` 도구로 불러옵니다
- 필수 워크플로(명세, 계획, 테스트 등)를 절대 건너뛰지 않습니다
- 곧바로 구현으로 뛰어들지 않습니다

이 규칙은 스킬 사본 자체가 아니라 프로젝트의 `AGENTS.md`가 강제합니다.

## 한계

- 스킬 호출은 모델이 따르는지에 달려 있습니다.
- OpenCode는 스킬을 자동으로 설치하지 않으므로, 필요한 디렉터리를 복사하거나 설치하세요.

## 요약

1. 필요한 스킬을 설치합니다. `npx skills add addyosmani/agent-skills`를 쓰거나, 이 저장소를 복제한 곳에서 `.opencode/skills/`(프로젝트), `~/.config/opencode/skills/`(전역), 또는 `.claude/skills/` / `.agents/skills/` 같은 호환 경로로 복사합니다.
2. 위의 규칙과 의도 매핑을 담은 자기 프로젝트 로컬 `AGENTS.md`를 만듭니다.
3. OpenCode가 스킬을 찾아내고, `AGENTS.md`가 에이전트를 안내해 스킬을 호출하게 합니다.
4. 필요하면 명시적인 슬래시 명령을 위해 `.opencode/commands/*.md`를 추가합니다.

이렇게 하면 재사용할 자산(스킬)과 저장소 전용 설정(`addyosmani/agent-skills`의 루트 `AGENTS.md`)이 분리된 채로 유지됩니다.
