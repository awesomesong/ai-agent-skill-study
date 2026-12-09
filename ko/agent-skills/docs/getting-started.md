# agent-skills 시작하기

agent-skills는 Markdown 지시를 받는 모든 AI 코딩 에이전트와 함께 작동합니다. 이 가이드는 모든 에이전트에 통하는 방법을 다룹니다. 도구별 설정은 전용 가이드를 보세요.

내 프로젝트를 설정하기 전에 실제 예시를 먼저 보고 싶나요?
[인터랙티브 튜토리얼](https://skills.addy.ie/tutorials/)에서 새로 시작하는(greenfield) 프로젝트 구축, 기존(brownfield) 프로젝트 기능 추가, 안전한 자동화 루프를 차례로 따라가 볼 수 있습니다. Claude Code, Codex 또는 다른 어떤 에이전트에서든 복사해 쓸 수 있는 프롬프트도 있습니다.

## 스킬이 작동하는 방식

각 스킬은 특정 엔지니어링 워크플로를 설명하는 Markdown 파일(`SKILL.md`)입니다. 에이전트의 컨텍스트에 불러오면 에이전트는 검증 단계, 피해야 할 안티패턴, 종료 기준을 포함해 그 워크플로를 따릅니다.

**스킬은 참고 문서가 아닙니다.** 에이전트가 따르는 단계별 절차입니다.

## 빠른 시작(모든 에이전트)

### 1. 저장소 클론

```bash
git clone https://github.com/addyosmani/agent-skills.git
```

### 2. 스킬 고르기

`skills/` 디렉터리를 둘러보세요. 각 하위 디렉터리에는 다음을 담은 `SKILL.md`가 있습니다.
- **사용 시점(When to use)** — 이 스킬이 적용된다는 신호가 되는 트리거
- **절차(Process)** — 단계별 워크플로
- **검증(Verification)** — 작업이 끝났음을 확인하는 방법
- **흔한 착각(Common rationalizations)** — 에이전트가 단계를 건너뛰려고 쓸 만한 핑계
- **위험 신호(Red flags)** — 스킬이 지켜지지 않고 있다는 징후

### 3. 에이전트에 스킬 불러오기

관련 `SKILL.md` 내용을 에이전트의 시스템 프롬프트, 규칙 파일 또는 대화에 복사합니다. 가장 흔한 방법은 다음과 같습니다.

**시스템 프롬프트:** 세션을 시작할 때 스킬 내용을 붙여 넣습니다.

**규칙 파일:** 프로젝트의 규칙 파일(CLAUDE.md, .cursorrules 등)에 스킬 내용을 추가합니다.

**대화:** 지시할 때 스킬을 언급합니다. "Follow the test-driven-development process for this change."

### 4. 필요하면 메타 스킬로 스킬 찾기

에이전트가 스킬을 기본으로 라우팅하지 않는다면 `using-agent-skills` 스킬을 불러놓고 시작하세요. 여기에는 작업 유형을 알맞은 스킬에 연결해 주는 순서도가 들어 있습니다.

호스트가 이미 설명을 보고 스킬을 찾아 활성화한다면 `using-agent-skills`를 항상 켜 두는 시스템 프롬프트나 규칙 파일에 함께 붙여 넣지 마세요. 같은 작업에 라우터가 둘 생기기 때문입니다. 대신 개별 스킬을 설치하고 호스트가 필요할 때 활성화하게 두세요.

### 기존 프로젝트는 마이그레이션이 필요 없습니다

에이전트의 일반적인 설정 방법대로 기존 프로젝트의 루트에서 모음을 설치하고, 그 프로젝트에서 계속 작업하세요. 스킬은 맞는 작업에서 활성화됩니다. 새 저장소 구조나 기존 코드의 일회성 변환은 필요 없습니다.

이 저장소 루트의 `AGENTS.md`나 `CLAUDE.md`를 프로젝트에 복사하지 마세요. 그 파일들은 agent-skills 자체의 기여자를 위한 설정입니다. 스킬과, 에이전트가 평소 읽는 프로젝트 전용 지시만 추가하세요. 기존 코드베이스에 단계적으로 도입하려면 [도입 가이드](adoption-guide.md)를 따르세요.

## 권장 설정

실제 프로젝트에 도입하나요? **[도입 가이드](adoption-guide.md)**는 두 가지 전 과정을 다룹니다. 새 프로젝트를 첫날부터 전체 수명 주기로 진행하는 방법과, 기존 코드베이스에 검증을 앞세워 점진적으로 도입하는 방법입니다. 아래 설정은 간단한 버전입니다.

### 최소 구성(여기서 시작)

필수 스킬 세 개를 규칙 파일에 불러옵니다.

1. **spec-driven-development** — 무엇을 만들지 정의
2. **test-driven-development** — 동작함을 증명
3. **code-review-and-quality** — 머지 전에 품질을 검증

이 세 가지는 AI 지원 개발에서 가장 중요한 품질 공백을 메웁니다.

### 전체 수명 주기

폭넓게 다루려면 단계별로 스킬을 불러옵니다.

```
Starting a project:  spec-driven-development → planning-and-task-breakdown
During development:  incremental-implementation + test-driven-development
Before merge:        code-review-and-quality + security-and-hardening
Before deploy:       shipping-and-launch
```

### 컨텍스트에 맞게 불러오기

모든 스킬을 한꺼번에 불러오지 마세요. 컨텍스트만 낭비됩니다. 현재 작업과 관련된 스킬만 불러오세요.

- UI 작업 중이라면 `frontend-ui-engineering`을 불러옵니다
- 디버깅 중이라면 `debugging-and-error-recovery`를 불러옵니다
- CI를 설정한다면 `ci-cd-and-automation`을 불러옵니다

## 스킬의 구조

모든 스킬은 같은 구조를 따릅니다.

```
YAML frontmatter (name, description)
├── Overview — What this skill does
├── When to Use — Triggers and conditions
├── Core Process — Step-by-step workflow
├── Examples — Code samples and patterns
├── Common Rationalizations — Excuses and rebuttals
├── Red Flags — Signs the skill is being violated
└── Verification — Exit criteria checklist
```

전체 명세는 [skill-anatomy.md](skill-anatomy.md)를 보세요.

## 에이전트 사용하기

`agents/` 디렉터리에는 미리 설정된 에이전트 페르소나가 들어 있습니다.

| 에이전트 | 목적 |
|-------|---------|
| `code-reviewer.md` | 5축 코드 검토 |
| `test-engineer.md` | 테스트 전략과 작성 |
| `security-auditor.md` | 취약점 탐지 |
| `web-performance-auditor.md` | Core Web Vitals 및 성능 감사(`/webperf`로 실행) |
| `accessibility-auditor.md` | WCAG 2.2 AA 준수 감사(`/a11y`로 실행) |

전문적인 검토가 필요할 때 에이전트 정의를 불러오세요. 예를 들어 코딩 에이전트에게 "review this change using the code-reviewer agent persona"라고 요청하면서 에이전트 정의를 함께 제공합니다.

## 명령 사용하기

`.claude/commands/` 디렉터리에는 Claude Code용 슬래시 명령이 들어 있습니다.

| 명령 | 호출되는 스킬 |
|---------|---------------|
| `/spec` | spec-driven-development |
| `/constraints` | constraint-driven-development |
| `/plan` | planning-and-task-breakdown |
| `/build` | incremental-implementation + test-driven-development |
| `/build auto` | planning-and-task-breakdown → incremental-implementation + test-driven-development (계획 전체, 승인 한 번) |
| `/test` | test-driven-development |
| `/review` | code-review-and-quality |
| `/code-simplify` | code-simplification |
| `/ship` | shipping-and-launch |
| `/webperf` | web-performance-auditor (전문가 에이전트, 웹 앱 전용) |
| `/a11y` | accessibility-engineering + accessibility-auditor (전문가 감사, 인터페이스 전용) |

> **참고:** Claude Code 플러그인으로 설치하면
> _"Default commands/ folder is ignored because the manifest sets 'commands'"_
> 같은 경고가 보일 수 있습니다. 정상입니다. 루트의 `commands/` 디렉터리는 Antigravity CLI의 것이며
> `.claude/commands/`와는 일부러 분리되어 있습니다. Claude Code 슬래시 명령은 모두
> `.claude/commands/`에서 제대로 로드되며, 이 경고는 겉보기일 뿐입니다.

## 참고 자료 사용하기

`references/` 디렉터리에는 보조 체크리스트가 들어 있습니다.

| 참고 자료 | 함께 쓸 스킬 |
|-----------|----------|
| `testing-patterns.md` | test-driven-development |
| `performance-checklist.md` | performance-optimization |
| `security-checklist.md` | security-and-hardening |
| `accessibility-checklist.md` | frontend-ui-engineering |
| `definition-of-done.md` | 모든 스킬 / 모든 변경 |
| `observability-checklist.md` | observability-and-instrumentation |
| `orchestration-patterns.md` | doubt-driven-development |

스킬이 다루는 범위를 넘어서는 자세한 패턴이 필요할 때 참고 자료를 불러오세요.

## 명세와 태스크 산출물

`/spec`과 `/plan` 명령은 작업 산출물(`SPEC.md`, `tasks/plan.md`, `tasks/todo.md`)을 만듭니다. 작업이 진행되는 동안에는 이를 **살아 있는 문서**로 다루세요.

- 개발하는 동안 버전 관리에 두어 사람과 에이전트가 같은 기준 문서를 공유하게 하세요.
- 범위나 결정이 바뀌면 갱신하세요.
- 저장소가 이 파일들을 오래 두는 것을 원하지 않는다면 머지 전에 지우거나 폴더를 `.gitignore`에 추가하세요. 워크플로가 이 파일들의 영구 보존을 요구하지는 않습니다.

### 여러 세션에 걸쳐 작업하기

같은 산출물이 세션 사이의 인수인계 문서가 됩니다. 작은 작업은 전체 수명 주기를 한 세션에서 돌리세요. 사소하지 않은 작업은 단계(명세 → 계획 → 구축 → 검토)마다 새 세션을 쓰면 컨텍스트가 집중됩니다. 작업을 이어 주는 것은 대화가 아니라 승인된 파일입니다.

- 명세 — `SPEC.md`, 또는 명세가 실제로 있는 곳
- `tasks/plan.md`와 `tasks/todo.md` — 외부 트래커를 쓴다면 계획이 가리키는 그 트래커

**세션을 바꾸기 전에** 이 파일들에 아직 유효한 결정, 승인된 범위, 아직 열려 있는 질문, 다음 태스크, 현재 검증 상태(어떤 테스트를 무엇에 대해 실행했는지)가 반영되어 있는지 확인하세요.

**새 세션에서는** 무엇이든 하기 전에 실제 파일을 읽고 `git status`를 확인하세요. 산출물에서 보이지 않는 승인을 가정하지 마세요. 기록된 "테스트 통과"는 특정 기준선에 대한 주장으로 다루세요. 그 뒤로 코드가 바뀌었거나, 무엇을 무엇에 대해 실행했는지 적혀 있지 않거나, 그 검사가 다룬 영역을 건드리려는 참이라면 해당 검사를 다시 실행하세요. 기준선이 여전히 유효하면 그대로 받아들이고 다음 태스크로 넘어가세요. 요점은 인수인계마다 전체 테스트를 돌리는 것이 아니라 바뀐 정도에 비례하는 검사를 하는 것입니다.

#### 태스크 경계에서의 재시작과 Ralph 루프

`/build auto`는 승인된 계획 전체를 한 세션에서 실행할 수 있습니다. 태스크마다 새 프로세스를 요구하거나 수행하지는 않습니다. 태스크별 상태 갱신, 검증 결과, 커밋 덕분에 완료된 각 태스크가 다시 시작할 수 있는 경계가 되므로, 유능한 외부 하네스는 채팅 기록에 의존하지 않고 거기서 종료했다가 재개할 수 있습니다.

셸 수준의 "Ralph 루프"는 별도의 스킬 워크플로가 아니라 하네스의 동작입니다. 사용한다면 현재 태스크가 기록된 경계에 이른 뒤에만 재시작하세요. 다시 들어올 때는 다음 대기 태스크를 고르기 전에 영속 산출물과 저장소 상태를 읽으세요. 프로세스가 종료되었다고 해서 태스크가 통과했다는 증거가 되지는 않으며, 재시작이 승인 관문을 우회해서는 안 됩니다. 인수인계 체크리스트는 `context-engineering` 스킬의 **Restartable Session Boundaries** 절을 보세요.

이 작업에는 `/spec`과 `/plan` 래퍼가 필요하지 않습니다. 스킬만 설치되는 `npx skills add` 설치를 포함해 어떤 에이전트에서든 평범한 요청으로 충분합니다.

> SPEC.md를 읽고, 인수 기준과 의존 순서를 갖춘 작고 검증 가능한 태스크로 나누세요. tasks/plan.md와 tasks/todo.md에 저장하세요. 아직 제품 코드는 쓰지 말고, 계획부터 보여 주세요.

> SPEC.md, tasks/plan.md, tasks/todo.md를 읽고, 실제 상태를 확인하세요. `git status`를 보고, 기록된 검증 상태가 더 이상 다루지 못하는 검사는 다시 실행하세요. 다음 미완료 태스크와 아직 열려 있는 사항을 알려 주고 멈추세요. 시작하기 전에 범위는 내가 확인하겠습니다. 계획이 불완전해 보이면 다시 쓰지 말고 무엇이 빠졌는지 말해 주세요.

## 팁

1. 사소하지 않은 작업은 **spec-driven-development로 시작하세요**
2. 코드를 쓸 때는 **항상 test-driven-development를 불러오세요**
3. **검증 단계를 건너뛰지 마세요** — 그것이 핵심입니다
4. **스킬을 선택적으로 불러오세요** — 컨텍스트가 많다고 늘 좋은 것은 아닙니다
5. **검토에는 에이전트를 쓰세요** — 관점이 다르면 잡아내는 문제도 다릅니다
