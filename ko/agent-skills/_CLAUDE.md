# agent-skills

이 프로젝트는 agent-skills입니다. AI 코딩 에이전트를 위한 프로덕션 수준의 엔지니어링 스킬 모음입니다.

> **범위:** 이 파일은 다른 프로젝트가 아니라 [`addyosmani/agent-skills`](https://github.com/addyosmani/agent-skills) 저장소 자체에서 일하는 에이전트를 설정합니다. 다른 프로젝트나 전역 에이전트 설정에 복사하지 마세요. 재사용할 자산은 `skills/`에 있는 스킬입니다.

## 프로젝트 구조

```
skills/       → Core skills (SKILL.md per directory)
agents/       → Reusable agent personas (code-reviewer, test-engineer, security-auditor, web-performance-auditor, accessibility-auditor)
hooks/        → Session lifecycle hooks
.claude/commands/ → Slash commands (/spec, /plan, /build, /test, /review, /code-simplify, /ship; plus the /webperf and /a11y specialist audits)
references/   → Supplementary checklists (testing, performance, security, accessibility, observability)
evals/        → Skill eval cases + framework (see evals/README.md)
docs/         → Setup guides for different tools
```

## 단계별 스킬

**정의(Define):** interview-me, idea-refine, spec-driven-development
**계획(Plan):** planning-and-task-breakdown
**구축(Build):** incremental-implementation, test-driven-development, context-engineering, source-driven-development, doubt-driven-development, frontend-ui-engineering, api-and-interface-design
**검증(Verify):** browser-testing-with-devtools, debugging-and-error-recovery
**검토(Review):** code-review-and-quality, code-simplification, security-and-hardening, performance-optimization, accessibility-engineering
**출시(Ship):** git-workflow-and-versioning, ci-cd-and-automation, deprecation-and-migration, documentation-and-adrs, observability-and-instrumentation, shipping-and-launch

## 규칙

- 모든 스킬은 `skills/<name>/SKILL.md`에 둡니다.
- YAML 머리말에는 `name`과 `description` 필드를 둡니다.
- 설명은 스킬이 하는 일(3인칭)로 시작하고, 이어서 트리거 조건("Use when...")을 씁니다.
- 모든 스킬에는 개요(Overview), 사용 시점(When to Use), 절차(Process), 흔한 착각(Common Rationalizations), 위험 신호(Red Flags), 검증(Verification)이 있어야 합니다.
- 공유 참고 자료는 루트의 `references/` 디렉터리에 둡니다. 자체 완결적이고 배포 가능한 스킬을 위한 새로운 관례는 스킬 자신의 참고 자료를 `skills/<name>/references/` 안에 두는 것입니다.
- 보조 파일은 내용이 100줄을 넘을 때만 만듭니다.

## 기여하기

새 스킬을 추가하거나 기존 스킬을 크게 고치기 전에 [CONTRIBUTING.md](CONTRIBUTING.md#before-proposing-a-new-skill)의 사전 점검을 실행하세요. 카탈로그를 검색하고, 열린 PR을 확인하고, 아이디어가 [docs/skill-anatomy.md](docs/skill-anatomy.md)에 맞는지 확인하고, 빈틈이 있음을 설명해야 합니다. 거의 중복되는 스킬을 새로 추가하기보다 기존 스킬을 확장하는 쪽을 택하세요. 이 절차의 단일 기준은 CONTRIBUTING.md입니다. 점검 목록을 여기나 다른 곳에 다시 쓰지 말고 링크하세요.

## 명령

- `npm test` — 해당 없음(문서 프로젝트입니다)
- 유효성 검사: 모든 SKILL.md 파일에 `name`과 `description`이 있는 올바른 YAML 머리말이 있는지 확인합니다.
- 평가: `node scripts/run-evals.js` — 모든 스킬의 트리거·라우팅 평가(CI). 점수를 매기는 실행은 `--behavioral <skill>`

## PR

PR은 업스트림 저장소의 기본 브랜치를 대상으로 합니다. 일반적인 포크 구성에서는 업스트림 원격이 `upstream`이고 포크가 `origin`이지만, 여기서 중요한 것은 원격 이름이 아닙니다.

- PR을 열기 전에 같은 파일이나 규칙을 건드리는 작업이 있는지 업스트림 저장소의 열린 PR과 이슈를 검색하세요. 겹치는 것이 있으면 충돌하는 PR을 열지 말고 조율하세요(그 작업 위에 쌓거나, 규칙을 맞추거나, 머지된 뒤에 리베이스합니다).
- 널리 공유되는 파일(예: `scripts/` 아래 파일)을 크게 리팩터링하기보다 작고 초점이 분명한 PR을 선호합니다. 큰 리팩터링은 진행 중인 작업과 충돌할 가능성이 더 높습니다.

## 경계

- 항상: 새 스킬 디렉터리를 만들기 전에 CONTRIBUTING.md의 사전 점검을 실행합니다.
- 항상: 새 스킬은 skill-anatomy.md 형식을 따릅니다.
- 항상: 새 PR을 열기 전에 업스트림 저장소의 열린 PR과 이슈에서 겹치는 것이 없는지 확인합니다.
- 절대 금지: 실행할 수 있는 절차가 아니라 막연한 조언인 스킬을 추가하지 않습니다.
- 절대 금지: 스킬 사이에 내용을 중복하지 않습니다. 대신 다른 스킬을 참조하세요. 한 가지 예외가 있습니다. `skills/<name>/references/shared/`에 있는 사본은 `node scripts/sync-shared-references.js`가 루트 `references/`에서 생성하므로 손으로 고치거나 지우지 않습니다.
