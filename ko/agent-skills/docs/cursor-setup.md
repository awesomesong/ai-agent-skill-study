# Cursor에서 agent-skills 사용하기

레거시 단일 파일이나 Kaizen 전용 구성이 아니라, 현재 지원되는 프로젝트 컨텍스트로 [agent-skills](../README.md)를 **Cursor**에 연결하는 방법입니다.

이 가이드의 모든 `.cursor/` 경로는 **사용자의** 프로젝트에 있습니다(사용자 범위라면 `~/.cursor/` 아래). 이 저장소는 `.cursor/` 디렉터리를 제공하지 않습니다. 사용자가 직접 만들고 스킬을 동기화해 넣어야 하며, [1단계](#1-install-skills-into-cursorskills)가 그 작업입니다.

---

## Cursor가 현재 지원하는 것

Cursor는 **규칙**(짧은 정책)과 **스킬**(전체 워크플로)을 함께 씁니다.

| 계층 | 경로 | 역할 |
|-------|------|------|
| **프로젝트 규칙** | `.cursor/rules/*.mdc` | 항상 적용되거나 파일 범위로 적용되는 지침(`alwaysApply`, `globs`) |
| **프로젝트 스킬** | `.cursor/skills/<skill-name>/SKILL.md` | 에이전트가 검색하는 워크플로. 작업이 스킬의 `description`과 맞을 때 읽습니다 |
| **사용자 규칙** | Cursor Settings → Rules | 계정 전체에 적용되는 정책 |
| **사용자 스킬** (선택) | `~/.cursor/skills/` | 모든 워크스페이스에서 쓸 수 있는 전역 스킬 |

문서: [Rules](https://cursor.com/docs/rules) · [Skills](https://cursor.com/docs/skills).

### 규칙과 스킬

- **규칙** — 간결하고 안정적입니다("conventional commits를 쓴다", "공개 Python API에는 타입 주석을 단다"). 파일 하나에 관심사 하나를 권장하며, 큰 가이드를 통째로 붙여 넣는 것은 피하세요.
- **스킬** — 이 저장소의 단계별 프로세스입니다(`test-driven-development`, `code-review-and-quality` 등). `SKILL.md` 본문 전체를 규칙에 복사하지 **마세요**. `.cursor/skills/`와 중복되어 컨텍스트만 낭비합니다.

### 레거시 (새 설정에서는 피하세요)

| 레거시 | 권장 |
|--------|--------|
| 루트의 `.cursorrules` | `.cursor/rules/*.mdc` |
| `SKILL.md`를 `.cursor/rules/`로 복사 | `.cursor/skills/<name>/SKILL.md` |
| "스킬 10개를 상시 적용 규칙으로 로드" | 얇은 `alwaysApply` 규칙 1~2개 + 필요할 때 불러오는 스킬 |

---

## 권장 프로젝트 구조

```text
your-project/
├── .cursor/
│   ├── rules/                    # Short .mdc policies (yours)
│   │   └── agent-skills.mdc      # Optional: “use project skills” pointer
│   └── skills/                   # What Cursor Agent loads
│       ├── using-agent-skills/
│       ├── test-driven-development/
│       ├── code-review-and-quality/
│       └── …                     # Synced from agent-skills + your own skills
└── agent-skills/                 # Optional: git submodule or vendor clone
    └── skills/                   # Upstream source only
```

**에이전트에게 기준이 되는 원본:** `.cursor/skills/`.  
`agent-skills/skills/`(또는 클론한 [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills))는 **업스트림**으로 취급하세요. `.cursor/skills/`로 동기화해야 하며, 업스트림만 고쳐 놓고 Cursor가 그것을 보리라고 기대하면 안 됩니다.

---

## 설정 (모든 저장소)

### 1. `.cursor/skills/`에 스킬 설치

**agent-skills의 로컬 클론에서** (프로젝트 루트든 다른 곳이든):

```bash
mkdir -p .cursor/skills
rsync -a /path/to/agent-skills/skills/ .cursor/skills/
```

**직접 만든 스킬을 덮어쓰지 않고 처음 복사하기:**

```bash
rsync -a --ignore-existing /path/to/agent-skills/skills/ .cursor/skills/
```

**업스트림이 업데이트된 뒤:**

```bash
rsync -a /path/to/agent-skills/skills/ .cursor/skills/
```

각 스킬 폴더에는 최소한 다음과 같은 YAML 머리말이 있는 `SKILL.md`가 있어야 합니다.

```yaml
---
name: test-driven-development
description: 테스트로 개발을 이끕니다. 로직을 구현하거나, 버그를 고치거나, 동작을 바꿀 때 사용합니다.
---
```

Cursor는 `description`(과 관련 메타데이터)을 보고 스킬을 적용할 시점을 정합니다.

### 2. 최소한의 프로젝트 규칙 추가 (선택이지만 유용함)

`.cursor/rules/agent-skills.mdc`를 만듭니다.

```markdown
---
description: .cursor/skills의 agent-skills 워크플로를 사용합니다
alwaysApply: true
---

사소하지 않은 기술 작업을 하기 전에:

1. `.cursor/skills/using-agent-skills/SKILL.md`를 통해 라우팅합니다.
2. `.cursor/skills/<name>/SKILL.md`에서 맞는 스킬을 읽고 따릅니다.
3. 스킬이 `reference.md`를 링크하면 그 폴더의 `reference.md`를 엽니다.
4. 추측하지 말고 프로젝트 스킬을 우선합니다. 사용자가 매번 "스킬을 읽어"라고 말할 필요는 없습니다.
```

저장소별 표준(스타일, 언어, 스택)은 **별도의** `.mdc` 파일로 추가하고, 각 파일은 초점을 분명하게 유지하세요.

**규칙 파일 형식:**

```markdown
---
description: Shown in Cursor rule UI
alwaysApply: false
globs: "**/*.{ts,tsx}"
---

# Your rule content
```

| 필드 | 용도 |
|-------|-----|
| `alwaysApply: true` | 이 프로젝트의 모든 채팅 |
| `globs` | 일치하는 파일이 컨텍스트에 있을 때 |
| `alwaysApply: false` + globs 없음 | 에이전트 요청/수동 규칙(Cursor UI) |

### 3. 사용자 수준 스킬 (선택)

어디서나 쓰고 싶은 스킬은 `~/.cursor/skills/` 아래에 복사하거나 설치하세요. agent-skills에 속하지 않는 스택 전반의 가이드(예: 언어 패턴)에 쓰면 좋습니다.

**이** 저장소의 워크플로에서는 `.cursor/skills/`의 프로젝트 스킬이 우선합니다.

### 4. 확인

1. **Settings → Rules** — 프로젝트의 `.mdc` 파일이 목록에 나옵니다.
2. **에이전트 채팅** — `.cursor/skills/`의 스킬이 스킬 목록에 나타납니다(사용 중인 Cursor 빌드가 그것을 보여 준다면).
3. 스킬에 대응하는 작업(예: "테스트를 먼저 쓰면서 기능을 추가해 줘")을 파일 이름을 말하지 않고 실행하세요. 라우팅이 제대로 동작하면 에이전트가 `test-driven-development`를 엽니다.

---

## 에이전트가 스킬을 쓰는 방법

1. **찾기** — `using-agent-skills`가 작업 단계를 스킬 이름에 대응시킵니다.
2. **읽기** — 전체 프로세스는 `.cursor/skills/<name>/SKILL.md`에 있습니다.
3. **깊이 보기** — 스킬이 안내하면 `reference.md`, `references/*.md`, 링크된 체크리스트를 봅니다.
4. **조합하기** — 예를 들어 API 한 조각에는 `incremental-implementation` + `api-and-interface-design`을 함께 씁니다.

에이전트가 엇나가면 사용자가 명시적으로 말해 주는 것("TDD를 따라", "code-review-and-quality를 사용해")도 여전히 도움이 됩니다.

### 단계 → 스킬 (빠른 대응표)

| 지금 하는 일 | 스킬 |
|----------|--------|
| 요구사항 명확히 하기 | `interview-me`, `idea-refine`, `spec-driven-development` |
| 작업 계획 | `planning-and-task-breakdown` |
| 구현 | `incremental-implementation`, `frontend-ui-engineering`, `api-and-interface-design` |
| 테스트 | `test-driven-development`, `browser-testing-with-devtools` |
| 디버깅 | `debugging-and-error-recovery` |
| 검토 | `code-review-and-quality`, `code-simplification` |
| 보안 / 성능 | `security-and-hardening`, `performance-optimization` |
| Git / CI / 출시 | `git-workflow-and-versioning`, `ci-cd-and-automation`, `shipping-and-launch` |

전체 트리는 저장소의 `skills/using-agent-skills/SKILL.md`에 있습니다.

---

## 하지 말아야 할 것

| 피할 것 | 대신 할 것 |
|-------|------------|
| 모든 스킬을 규칙 하나에 붙여 넣기 | `.cursor/skills/`로 동기화 |
| 서로 갈라지는 사본 두 개 유지 | 업스트림에서 `rsync`하고 `.cursor/skills/`를 커밋 |
| `alwaysApply: true` 규칙 여러 개 | 라우팅 규칙 하나 + 초점이 분명한 globs 규칙 |
| `.cursorrules`에만 의존 | `.mdc` + 스킬로 이전 |
| `agent-skills/agents/*.md`가 자동으로 로드되기를 기대 | 채팅에 붙여 넣거나, 짧은 규칙으로 요약 |

---

## 컨텍스트 팁

- **상시 적용** 규칙은 작게 유지하세요(라우팅 + 타협할 수 없는 것 1~2개).
- 긴 체크리스트와 착각 표는 **스킬**이 맡게 하세요.
- 단계별 **globs** 규칙(예: `**/*.py`, `**/components/**`)은 필요할 때만 추가하세요.
- 검증 단계를 건너뛰면 스킬 이름을 말해 환기시키세요.

---

## `agents/` 디렉터리

`agent-skills/agents/` 아래의 파일(예: 코드 검토자 페르소나)은 Cursor가 자동으로 로드하지 **않습니다**. 선택지는 다음과 같습니다.

- 대응하는 스킬(`code-review-and-quality`)을 참조합니다.
- 에이전트 마크다운을 한 번의 검토를 위해 채팅에 붙여 넣습니다.
- **짧은** 체크리스트를 뽑아 `.mdc` 규칙으로 만듭니다.

---

## 문제 해결

| 증상 | 확인할 것 |
|---------|--------|
| 스킬이 전혀 쓰이지 않음 | `.cursor/skills/<name>/` 아래에 `SKILL.md`가 있나요? 머리말의 `description`이 올바른가요? |
| 규칙이 무시됨 | 확장자가 `.mdc`인가요? `alwaysApply` / `globs`가 올바른가요? |
| 워크플로가 오래됨 | `agent-skills/skills/`에서 다시 `rsync` |
| 지침이 중복됨 | 규칙에서 스킬 내용을 제거하고 원본을 하나만 유지 |
| 엉뚱한 스킬이 선택됨 | 직접 만든 스킬의 `description`을 좁히고, 채팅에서 환기 |
| `/`로 스킬을 첨부한 직후 "An unexpected error occurred on our servers"가 뜨고, 그 채팅의 이후 메시지도 모두 실패함 | Cursor 쪽의 알려진 문제로 [#494](https://github.com/addyosmani/agent-skills/issues/494)에서 추적 중입니다. Cursor가 첨부된 `SKILL.md`를 요청에 끌어넣는데, 실패는 스킬이 아니라 Cursor 쪽에서 일어납니다. 새 채팅을 시작해 스킬을 첨부하지 말고 일반 텍스트로 이름을 언급하세요("Use the test-driven-development skill to …"). |

---

## 체크리스트 (새 프로젝트)

- [ ] `mkdir -p .cursor/skills`를 실행하고 `agent-skills/skills/`에서 동기화
- [ ] 선택: 라우팅 힌트가 있는 `.cursor/rules/agent-skills.mdc`
- [ ] 저장소별 규칙은 작은 `.mdc` 파일로 따로 추가
- [ ] `.cursor/skills/`와 `.cursor/rules/`를 커밋(팀이 같은 동작을 공유)
- [ ] 레거시 도구가 요구하지 않는 한 거대한 `.cursorrules`는 만들지 않기

---

## 함께 보기

- [getting-started.md](getting-started.md)
- [../README.md](../README.md) — Cursor 간단 소개
- 업스트림: [github.com/addyosmani/agent-skills](https://github.com/addyosmani/agent-skills)
