# 세 프로젝트의 폴더와 Markdown 문서 비교

**Agent Skills**는 개발 단계마다 어떤 스킬을 꺼낼지 알려줍니다. **Superpowers**는 설계, 계획, 실행, 검증 사이에 확인할 산출물을 구체적으로 정합니다. **pstack**은 목표와 완료 조건을 받아 작업 절차를 고르고, 실제 동작 검증과 결정 기록을 강조합니다.

기존 [전체 폴더 구조](FOLDER-STRUCTURE.md)와 같은 커밋에서 Markdown **439개**를 조사했습니다. 파일마다 경로와 원문 제목·주요 섹션을 모은 [Markdown 문서 목록](MARKDOWN-INDEX.md)과, 이 문서 아래쪽의 `SKILL.md` **104개 한글 요약**을 함께 보면 됩니다.

| 프로젝트 | 범위 | 하위 폴더 | Markdown | `SKILL.md` |
| --- | --- | ---: | ---: | ---: |
| Agent Skills | 저장소 전체 | 151 | 167 | 26 |
| Superpowers | 저장소 전체 | 72 | 112 | 15 |
| pstack | `cursor/plugins`의 `pstack/` | 144 | 160 | 63 |

## Agent Skills의 폴더와 문서

| 폴더 | 역할과 문서 내용 |
| --- | --- |
| `skills/` | `using-agent-skills`가 작업을 개발 단계에 연결합니다. 각 하위 폴더의 `SKILL.md`는 적용 상황, 절차, 검증 기준을 설명합니다. 일부 스킬의 `references/`에는 본문에서 필요할 때 찾아볼 예시와 자료가 있습니다. |
| `docs/` | 입문, 기존 프로젝트 적용, 새 스킬 작성 형식, Codex·Cursor 등 도구별 설치를 설명합니다. `docs/skill-anatomy.md`에서 스킬 문서의 골격을 볼 수 있습니다. |
| `agents/`, `.claude/commands/`, `.claude/rules/` | `agents/`는 리뷰·접근성·보안·테스트·성능 담당 역할을 정의합니다. 명령 문서는 `/plan`, `/review` 같은 진입점에서 실제 처리 절차를 지시합니다. 규칙 문서는 이 저장소에 스킬을 추가하거나 수정할 때 참고합니다. |
| `references/` | 여러 스킬에서 참조할 완료 조건, 접근성·보안·성능·관측성 체크리스트, 테스트 패턴을 모아 둡니다. |
| `evals/` | `README.md`는 구조 검사, 호출 판단, 실제 에이전트 행동 평가를 구분합니다. `cases/`는 평가 사례, `fixtures/`는 평가 입력 예시, `plugin/`의 각 사례와 `graders/`는 플러그인 호출을 확인할 조건과 채점 기준을 담습니다. |
| `hooks/`, `scripts/` | 훅과 검증 스크립트입니다. `hooks/SDD-CACHE.md`와 `hooks/SIMPLIFY-IGNORE.md`는 각 훅의 목적과 사용법을 설명합니다. |
| `commands/`, `.gemini/commands/`, `.opencode/` | 도구별 명령이나 스킬 연결입니다. 명령을 정의한 TOML 파일도 이곳에 있습니다. |
| `.agents/plugins/`, `.claude-plugin/`, `.codex-plugin/`, `.github/` | 플러그인 등록·배포 설정과 GitHub 이슈·CI 설정입니다. |

처음에는 `docs/skill-anatomy.md`에서 스킬 문서의 구성을 읽고, `using-agent-skills`에서 스킬 선택 기준을 살펴보세요. `planning-and-task-breakdown`과 Claude의 `/plan` 명령 문서를 함께 보면, 명령으로 진입하는 방법과 스킬이 작업을 나누고 검증하는 방법을 연결해서 읽을 수 있습니다. [스킬 문서 구조](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/docs/skill-anatomy.md) · [스킬 선택 지침](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/using-agent-skills/SKILL.md) · [평가 문서](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/evals/README.md)

## Superpowers의 폴더와 문서

| 폴더 | 역할과 문서 내용 |
| --- | --- |
| `skills/` | 설계 대화에서 브랜치 마무리까지 이어지는 작업 흐름입니다. 보조 Markdown에는 에이전트에게 전달할 프롬프트, 리뷰 기준, 디버깅 요령, 압박 상황에서 지침이 지켜지는지 확인하는 예제가 들어 있습니다. |
| `docs/`, `docs/plans/`, `docs/superpowers/specs/`, `docs/windows/` | 도구별 설치·이식·테스트 안내, Superpowers 자체의 구현 계획과 설계 결정, Windows 훅 실행 방식입니다. 설계 문서에는 브레인스토밍 도구, 작업 디렉터리, 에이전트 실행 비용과 코드 검토 방식에 관한 변경 배경이 남아 있습니다. |
| `tests/` | 스킬 배치, 플랫폼별 연동, 훅, 실행 흐름을 확인합니다. Markdown에는 Claude Code 테스트 실행법과 긴급 대응·매몰 비용·권위의 압박 아래서 디버깅 규칙을 지키는지 확인하는 시나리오가 있습니다. |
| `hooks/`, `scripts/`, `assets/` | 세션 시작 연동, 버전·패키징 작업, 플러그인 이미지입니다. |
| `.agents/plugins/`, `.antigravity-plugin/`, `.claude-plugin/`, `.codex-plugin/`, `.cursor-plugin/`, `.devin-plugin/`, `.hermes-plugin/`, `.kimi-plugin/`, `.muse-plugin/` | 플랫폼별 플러그인 등록과 배포 설정입니다. |
| `.opencode/`, `.pi/`, `.github/` | OpenCode 설치와 연동, Pi 확장, GitHub 이슈·PR 양식과 워크플로입니다. |

`brainstorming`은 설계가 필요한 작업에서 의도와 접근법을 합의하고 설계로 남깁니다. `writing-plans`는 계획에 수정할 파일, 실행할 명령, 기대 결과를 명시합니다. `executing-plans`는 한 세션에서 실행하고 최종 검토하는 방식이고, `subagent-driven-development`는 작업별 실행과 명세·품질 검토를 거친 뒤 전체 브랜치를 확인하는 방식입니다. 사용량이 적을 때 두 실행 방식을 비교해 보면 어떤 검토가 추가되는지 알 수 있습니다. [설계](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/brainstorming/SKILL.md) · [계획](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/writing-plans/SKILL.md) · [한 세션 실행](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/executing-plans/SKILL.md) · [작업별 실행과 검토](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/subagent-driven-development/SKILL.md)

## pstack의 폴더와 문서

| 폴더 | 역할과 문서 내용 |
| --- | --- |
| `skills/` | `poteto-mode/`가 작업 종류에 맞게 `playbooks/`의 절차를 고릅니다. `principle-*`는 상황별로 적용하는 짧은 원칙입니다. 다른 스킬은 설계, 원인 조사, 영향 범위 검증, 글 편집, 작업 인수인계 같은 구체적인 일을 맡습니다. |
| `agents/` | `poteto-agent.md`는 작업을 위임받는 에이전트의 행동을, `comment-sicko.md`는 코드 주석 검토 기준을 정의합니다. |
| `docs/guide/`, `docs/harness/` | 가이드는 설치부터 이해·설계·구현·검증·야간 실행·개인화까지 순서대로 다룹니다. `harness/claude-code.md`에는 Claude Code에서 쓰는 방법과 도구별 차이가 있습니다. |
| `automations/benny/` | Slack 이슈를 분류하고, 재현 근거와 수정 결과를 확인하는 자동화 묶음입니다. `skills/`는 설정·분류·재현 절차, 각 `references/`는 연결 규약과 예시, `templates/`는 자동화에 전달할 프롬프트를 담습니다. |
| `.cursor-plugin/`, `assets/` | 플러그인 등록 정보와 이미지입니다. |

`docs/guide/02-poteto-mode.md`를 읽고 버그 수정이나 조사 요청이 어떤 `playbooks/` 문서로 이어지는지 따라가 보세요. 야간 실행 가이드에서는 종료 조건과 중단 조건을 먼저 정하고, `show-me-your-work`가 남기는 결정·이유·증거·결과를 다음 날 검토하는 방식을 설명합니다. [작업 절차 선택](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/docs/guide/02-poteto-mode.md) · [야간 실행](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/docs/guide/07-overnight.md) · [결정 기록 스킬](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/show-me-your-work/SKILL.md)

## 공통점과 차이

| 비교할 부분 | 세 프로젝트의 공통점 | 프로젝트별 차이 |
| --- | --- | --- |
| 호출 조건 | 조사한 `SKILL.md` 104개 모두 문서 상단 YAML에 `name`과 `description`이 있습니다. 설명은 어떤 요청에 그 스킬이 맞는지 알려줍니다. | Agent Skills는 개발 단계, Superpowers는 작업 흐름의 현재 단계, pstack은 요청의 목표와 완료 조건을 중시합니다. |
| 본문과 보조 자료 | `SKILL.md`는 수행 지침을 담고, 길거나 특수한 자료는 별도 Markdown에 둘 수 있습니다. | Agent Skills는 공용 체크리스트와 평가 자료, Superpowers는 검토 프롬프트와 압박 테스트, pstack은 세부 실행 절차와 짧은 원칙 문서가 눈에 띕니다. |
| 완료 증거 | 세 프로젝트 모두 테스트, 실제 동작, 실행 결과처럼 다시 확인할 수 있는 근거를 중시합니다. | Agent Skills는 단계별 검증 기준, Superpowers는 완료 직전 재실행한 명령의 출력, pstack은 실제 기능·산출물과 야간 작업의 결정 기록을 강조합니다. |
| 테스트 주도 개발 | 실패를 드러내는 테스트로 동작을 확인하는 방식을 가르칩니다. | Agent Skills는 실패→통과→정리와 기존 테스트 체계 우선, Superpowers는 구현 전 실패를 직접 확인하는 규칙, pstack은 사용자가 요청했거나 저비용 재현이 뚜렷한 경우의 TDD를 강조합니다. |
| 스킬 자체 평가 | 스킬 문서가 실제 행동과 결과에 어떤 영향을 주는지 살핍니다. | Agent Skills에는 구조·호출·행동 평가가 있습니다. Superpowers는 스킬 적용 전후 압박 시나리오를 비교합니다. pstack의 `no-prose`는 문서 지침을 제거한 뒤 성능 변화를 가린 상태에서 비교하는 방법도 설명합니다. |

[Agent Skills의 TDD](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/test-driven-development/SKILL.md) · [Superpowers의 TDD](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/test-driven-development/SKILL.md) · [pstack의 TDD](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/tdd/SKILL.md) · [스킬 작성 평가](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/writing-skills/SKILL.md) · [지침 제거 비교 평가](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/no-prose/SKILL.md)

### 같은 버그 하나로 비교하기

예를 들어 “같은 요청을 재시도하면 CSV에 행이 중복된다”를 과제로 잡습니다.

1. **Agent Skills**의 `debugging-and-error-recovery`를 보고 재현 입력과 원인 범위를 좁힐 순서를 적습니다. `planning-and-task-breakdown`에서 재현과 수정을 어떻게 검증할지 확인합니다.
2. **Superpowers**의 `systematic-debugging`에서 데이터가 처음 잘못되는 지점을 찾고, `verification-before-completion`을 따라 수정 후 실제 테스트의 명령과 결과를 기록합니다.
3. **pstack**의 `principle-make-operations-idempotent`와 `principle-prove-it-works`를 읽고, “같은 입력으로 두 번 실행했을 때 최종 CSV에 한 행만 남는다”를 실제 산출물로 확인할 완료 조건으로 씁니다.

처음에는 이 예제를 한 번만 실행하면서 세 문서의 확인 기준을 비교하면 됩니다. 각 프로젝트를 모두 설치하거나 별도 에이전트를 여러 개 실행할 필요 없이, 같은 변경에 대한 **재현 입력 → 완료 조건 → 확인 증거** 세 칸을 채워 보세요.

## 스킬별 한글 요약

각 스킬의 호출 설명과 본문을 기준으로 어떤 일에 쓰이는지 한 줄로 정리했습니다. 스킬 이름을 누르면 조사한 커밋의 원문이 열립니다.

### Agent Skills · 26개

| 스킬 | 적용 상황과 특징 |
| --- | --- |
| [accessibility-engineering](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/accessibility-engineering/SKILL.md) | WCAG 2.2 AA를 기준으로 자동 검사와 키보드·보조 기술 수동 확인을 조합하고, 결함을 고친 뒤 다시 확인합니다. |
| [api-and-interface-design](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/api-and-interface-design/SKILL.md) | API와 모듈 사이의 계약, 입력 검증, 오류 표현과 호환성을 먼저 설계합니다. |
| [browser-testing-with-devtools](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/browser-testing-with-devtools/SKILL.md) | Chrome DevTools에서 DOM, 콘솔 오류, 네트워크와 성능 기록을 직접 확인합니다. |
| [ci-cd-and-automation](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/ci-cd-and-automation/SKILL.md) | 저장소에 맞는 빌드·테스트·검증 단계를 구성하고, 배포 파이프라인에 검증과 롤백을 연결합니다. |
| [code-review-and-quality](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/code-review-and-quality/SKILL.md) | 정확성, 보안, 성능, 유지보수성, 테스트 등 여러 관점에서 변경을 검토합니다. |
| [code-simplification](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/code-simplification/SKILL.md) | 기존 동작을 검증하면서 복잡한 분기, 중복, 읽기 어려운 구조를 줄입니다. |
| [constraint-driven-development](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/constraint-driven-development/SKILL.md) | 중요한 품질 지표와 한계값을 합의해 CONSTRAINTS.md에 기록하고 검사 비용에 맞는 단계에 배치합니다. |
| [context-engineering](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/context-engineering/SKILL.md) | 프로젝트 규칙, 관련 파일, 도구 접근을 작업에 맞게 구성해 필요한 맥락을 적시에 읽도록 합니다. |
| [debugging-and-error-recovery](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/debugging-and-error-recovery/SKILL.md) | 오류를 재현하고 범위를 줄여 원인을 고친 뒤, 같은 문제가 돌아오는지 검증합니다. |
| [deprecation-and-migration](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/deprecation-and-migration/SKILL.md) | 기존 기능·API·데이터를 단계적으로 이전하고 호환 기간, 관측, 중단·되돌리기 조건을 다룹니다. |
| [documentation-and-adrs](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/documentation-and-adrs/SKILL.md) | 결정의 배경과 대안을 ADR로 남기고, 구현 변경과 어긋난 문서를 찾아 갱신합니다. |
| [doubt-driven-development](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/doubt-driven-development/SKILL.md) | 중요한 판단의 주장과 근거를 꺼내 별도 관점으로 검토하고, 반론을 확인한 뒤 결론을 정리합니다. |
| [frontend-ui-engineering](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/frontend-ui-engineering/SKILL.md) | 컴포넌트, 상태, 반응형 화면과 접근성을 설계하고 기존 프로젝트의 도구로 동작을 확인합니다. |
| [git-workflow-and-versioning](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/git-workflow-and-versioning/SKILL.md) | 변경을 검증할 수 있는 커밋으로 나누고 브랜치, 충돌, PR과 버전 관리를 다룹니다. |
| [idea-refine](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/idea-refine/SKILL.md) | 거친 아이디어에서 여러 방향을 만든 뒤 비교하고, 구현할 수 있는 개념으로 좁힙니다. |
| [incremental-implementation](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/incremental-implementation/SKILL.md) | 작동을 확인할 수 있는 얇은 기능 단위로 구현·테스트·검증을 반복합니다. |
| [interview-me](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/interview-me/SKILL.md) | 한 번에 질문 하나로 모호한 요구의 의도, 경계와 우선순위를 밝혀냅니다. |
| [observability-and-instrumentation](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/observability-and-instrumentation/SKILL.md) | 운영 중 동작을 확인할 로그, 지표, 추적과 알림을 설계합니다. |
| [performance-optimization](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/performance-optimization/SKILL.md) | 기준값을 먼저 측정하고 병목을 찾아 바꾼 뒤 같은 조건에서 효과를 비교합니다. |
| [planning-and-task-breakdown](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/planning-and-task-breakdown/SKILL.md) | 명세를 의존관계와 수용 기준이 있는 작은 작업으로 나눠 계획과 작업 목록을 남깁니다. |
| [security-and-hardening](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/security-and-hardening/SKILL.md) | 위협을 먼저 모델링하고 입력 처리, 인증, 권한, 비밀 관리와 외부 연동을 방어적으로 검토합니다. |
| [shipping-and-launch](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/shipping-and-launch/SKILL.md) | 배포 전 검사, 운영 모니터링, 되돌리기 조건과 배포 후 확인을 정합니다. |
| [source-driven-development](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/source-driven-development/SKILL.md) | 프레임워크와 API의 공식 자료를 확인해 구현 판단의 근거를 남기고 확인하지 못한 부분을 드러냅니다. |
| [spec-driven-development](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/spec-driven-development/SKILL.md) | 목표·범위·수용 기준을 명세에 쓰고 명세, 계획, 작업, 구현의 진행 조건을 정합니다. |
| [test-driven-development](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/test-driven-development/SKILL.md) | 기존 테스트 도구를 찾고 실패→통과→정리로 동작을 개발하며 회귀를 확인합니다. |
| [using-agent-skills](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/using-agent-skills/SKILL.md) | 요청이 정의, 계획, 구현, 검증, 검토, 배포 중 어디에 해당하는지 보고 관련 스킬을 선택합니다. |

### Superpowers · 15개

| 스킬 | 적용 상황과 특징 |
| --- | --- |
| [brainstorming](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/brainstorming/SKILL.md) | 설계가 필요한 요청에서 코드와 의도를 파악하고, 접근법을 비교해 합의한 설계를 기록합니다. |
| [diagnosing-superpowers](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/diagnosing-superpowers/SKILL.md) | 대화와 실행 기록으로 스킬이 호출되지 않았거나 계획에서 벗어난 원인을 조사하고 근거를 남깁니다. |
| [dispatching-parallel-agents](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/dispatching-parallel-agents/SKILL.md) | 공유 상태나 순차 의존성이 없는 문제를 독립 작업으로 나눠 병렬 조사 후 결과를 합칩니다. |
| [executing-plans](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/executing-plans/SKILL.md) | 작성된 계획을 현재 세션에서 실행하고, 작업별 검사와 마지막 전체 검토를 진행합니다. |
| [finishing-a-development-branch](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/finishing-a-development-branch/SKILL.md) | 테스트와 실행 환경을 확인한 뒤 브랜치를 통합하거나 전달할 방식을 고릅니다. |
| [receiving-code-review](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/receiving-code-review/SKILL.md) | 리뷰 제안을 실제 코드와 요구사항에 대조해 이해하고 검증한 뒤 반영합니다. |
| [requesting-code-review](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/requesting-code-review/SKILL.md) | 검토할 변경 범위와 요구사항을 전달해 구현이나 머지 전 문제를 찾도록 합니다. |
| [subagent-driven-development](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/subagent-driven-development/SKILL.md) | 작업마다 새 실행 에이전트를 배치하고 명세·코드 품질 검토를 거친 뒤 브랜치 전체를 검토합니다. |
| [systematic-debugging](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/systematic-debugging/SKILL.md) | 원인 조사, 패턴 비교, 가설과 검증, 구현의 네 단계로 버그를 추적합니다. |
| [test-driven-development](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/test-driven-development/SKILL.md) | 구현 전에 테스트 실패를 직접 관찰한 뒤 최소 구현으로 통과시키고 정리합니다. |
| [using-git-worktrees](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/using-git-worktrees/SKILL.md) | 현재 환경이 이미 격리돼 있는지 살펴보고 필요할 때 작업 사본을 별도로 준비합니다. |
| [using-superpowers](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/using-superpowers/SKILL.md) | 대화 시작 시 적용 가능한 스킬을 발견하고 도구별 호출 방식에 맞춰 사용하는 기준입니다. |
| [verification-before-completion](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/verification-before-completion/SKILL.md) | 완료 주장 직전에 검증 명령을 실행하고 출력과 종료 상태를 확인합니다. |
| [writing-plans](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/writing-plans/SKILL.md) | 수정 위치, 테스트 코드나 명령, 기대 결과를 다른 사람이 그대로 따라갈 수 있게 단계별로 적습니다. |
| [writing-skills](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/writing-skills/SKILL.md) | 스킬 없이 먼저 실패하는 압박 사례를 확인하고, 문서를 추가한 뒤 행동이 달라지는지 비교합니다. |

### pstack · 63개

| 스킬 | 적용 상황과 특징 |
| --- | --- |
| [architect](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/architect/SKILL.md) | 구현 전에 데이터 타입, 인터페이스와 모듈 경계를 스케치하고 구현 중에 설계를 확인합니다. |
| [arena](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/arena/SKILL.md) | 같은 문제를 여러 후보가 풀게 한 뒤 비교·검토하고 강점을 모아 최종안을 만듭니다. |
| [automate-me](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/automate-me/SKILL.md) | 반복되는 사용자 선호와 협업 습관을 개인 모드 스킬로 만들거나 보완합니다. |
| [benchmark-checklist](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/benchmark-checklist/SKILL.md) | 병목, 측정 한계, 오류, 반복 가능성과 실제 작업 수행 여부를 점검합니다. |
| [blast-radius](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/blast-radius/SKILL.md) | 변경의 간접 영향을 추적하고 가장 중요한 안전 가정을 실제 실행으로 확인합니다. |
| [bro](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/bro/SKILL.md) | 직전 설명을 일상적인 말로 짧게 다시 풉니다. |
| [correct](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/correct/SKILL.md) | 반복 실수를 찾아 구조, 타입, 린트 또는 테스트로 재발을 막고 막히는 것을 확인합니다. |
| [create-formal-verification-skill](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/create-formal-verification-skill/SKILL.md) | 오류 비용이 큰 로직을 골라 적합한 모델·증명 방식으로 프로젝트 전용 검증 스킬을 만듭니다. |
| [create-verification-skill](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/create-verification-skill/SKILL.md) | 사용자처럼 실제 앱을 조작해 핵심 기능을 확인하는 프로젝트 전용 스킬과 기능 지도를 만듭니다. |
| [figure-it-out](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/figure-it-out/SKILL.md) | 정해진 절차가 맞지 않는 대형 작업에 목표, 단계, 검증, 반복과 결정 기록을 설계합니다. |
| [how](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/how/SKILL.md) | 코드의 실행 흐름, 소유 모듈, 계층 경계를 찾아 설명합니다. |
| [in-your-own-words](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/in-your-own-words/SKILL.md) | 사용자가 풀려는 문제와 목표를 자기 말로 되짚어 이해가 맞는지 확인합니다. |
| [interrogate](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/interrogate/SKILL.md) | 다른 관점으로 설계나 변경의 약점을 찾고, 제기된 반론을 근거에 대조합니다. |
| [ketchup](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/ketchup/SKILL.md) | 마지막 대화 이후 달라진 점과 사용자가 판단할 항목을 맥락과 함께 정리합니다. |
| [ketchup-video](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/ketchup-video/SKILL.md) | 진행 내역을 짧은 슬라이드 영상과 자막으로 정리하고 결정할 항목을 함께 전합니다. |
| [maintain-formal-verification-skill](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/maintain-formal-verification-skill/SKILL.md) | 검증 대상이 바뀐 커밋을 찾고 현재 코드에 맞게 모델, 검증 도구와 속성을 갱신합니다. |
| [maintain-verification-skill](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/maintain-verification-skill/SKILL.md) | 기능 지도와 검증 절차가 실제 앱에서 여전히 맞는지 확인하고 입증된 사항을 갱신합니다. |
| [make-bot-ui](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/make-bot-ui/SKILL.md) | 웹훅으로 봇을 호출하는 UI에 필요한 구성과 키를 서버 쪽에 보관하는 방법을 설명합니다. |
| [no-comments](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/no-comments/SKILL.md) | 주석 검토 담당 에이전트로 불필요하거나 코드와 어긋나는 주석을 찾고, 제약을 코드로 옮길 수 있는지 검토합니다. |
| [no-prose](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/no-prose/SKILL.md) | 문서의 강제 가능한 규칙을 타입·린트·테스트로 옮기고, 남은 지침의 효과를 비교 실험으로 확인합니다. |
| [poteto-help](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/poteto-help/SKILL.md) | 설치와 사용법을 안내하고 요청에 맞는 스킬, 원칙이나 작업 절차를 골라 줍니다. |
| [poteto-mode](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/poteto-mode/SKILL.md) | 목표와 완료 조건을 받아 작업 절차를 선택하고 관련 스킬, 검증, 보고 방식을 조합합니다. |
| [principle-attack-the-premise](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/principle-attack-the-premise/SKILL.md) | 같은 전제를 공유한 수정이 반복 실패하면, 다음 수정을 하기 전에 그 전제 자체를 검증합니다. |
| [principle-boundary-discipline](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/principle-boundary-discipline/SKILL.md) | 입력 검증과 오류 처리를 시스템 경계에 모으고 내부 로직에는 명확한 타입을 사용합니다. |
| [principle-build-the-lever](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/principle-build-the-lever/SKILL.md) | 반복 작업을 직접 되풀이하기 전에 수행하거나 검증할 도구를 만듭니다. |
| [principle-encode-lessons-in-structure](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/principle-encode-lessons-in-structure/SKILL.md) | 반복되는 지시와 교정을 문장에만 남겨 두지 않고 린트, 메타데이터나 검사로 옮깁니다. |
| [principle-exhaust-the-design-space](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/principle-exhaust-the-design-space/SKILL.md) | 전례 없는 설계에는 서로 다른 시제품을 만들어 결과를 나란히 비교합니다. |
| [principle-experience-first](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/principle-experience-first/SKILL.md) | 제품·UX의 절충이 필요할 때 사용자의 실제 경험과 완성도를 기준으로 고릅니다. |
| [principle-explain-the-number](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/principle-explain-the-number/SKILL.md) | 지표를 보고하기 전에 측정 조건, 대상과 수치가 달라진 이유를 확인합니다. |
| [principle-fix-root-causes](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/principle-fix-root-causes/SKILL.md) | 증상이 아니라 상태가 처음 잘못된 지점까지 추적해 원인을 수정합니다. |
| [principle-foundational-thinking](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/principle-foundational-thinking/SKILL.md) | 동작을 쓰기 전에 핵심 데이터 구조와 공유 상태를 정합니다. |
| [principle-guard-the-context-window](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/principle-guard-the-context-window/SKILL.md) | 단계별로 읽을 자료와 출력량을 제한하고, 본문에는 필요한 요약을 모읍니다. |
| [principle-laziness-protocol](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/principle-laziness-protocol/SKILL.md) | 추상화나 계층을 추가하기 전에 삭제와 작은 변경으로 문제가 해결되는지 봅니다. |
| [principle-make-operations-idempotent](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/principle-make-operations-idempotent/SKILL.md) | 중단 뒤 재시도가 일어나도 같은 최종 상태가 되도록 동작을 설계합니다. |
| [principle-migrate-callers-then-delete-legacy-apis](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) | 내부 API를 바꿀 때 호출부를 함께 이전하고 기존 경로를 제거합니다. |
| [principle-minimize-reader-load](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/principle-minimize-reader-load/SKILL.md) | 이해에 필요한 간접 호출과 가변 상태의 범위를 줄여 흐름을 쉽게 따라가게 합니다. |
| [principle-model-the-domain](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/principle-model-the-domain/SKILL.md) | 상태와 분기가 많은 로직에서 업무 개념의 관계와 가능한 상태를 데이터 모델에 드러냅니다. |
| [principle-never-block-on-the-human](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/principle-never-block-on-the-human/SKILL.md) | 되돌릴 수 있는 진행은 합리적인 가정을 기록하고 처리해 불필요한 대기를 줄입니다. |
| [principle-outcome-oriented-execution](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/principle-outcome-oriented-execution/SKILL.md) | 전환 작업의 최종 구조와 단계 경계를 정하고 임시 호환 코드가 목표를 흐리지 않게 합니다. |
| [principle-prove-it-works](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/principle-prove-it-works/SKILL.md) | 실제 기능을 실행하거나 산출물을 직접 확인해 완료를 입증합니다. |
| [principle-redesign-from-first-principles](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/principle-redesign-from-first-principles/SKILL.md) | 새 요구가 들어오면 기존 구조의 전제를 확인하고 전체 요구를 함께 만족하는 설계를 검토합니다. |
| [principle-separate-before-serializing-shared-state](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/principle-separate-before-serializing-shared-state/SKILL.md) | 동시 작업이 상태를 공유해야 하는지 먼저 확인하고, 공유가 필수인 지점만 순서를 제어합니다. |
| [principle-sequence-verifiable-units](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/principle-sequence-verifiable-units/SKILL.md) | 여러 변경을 하나씩 확인 가능한 단위로 나누고 의존 순서에 맞게 진행합니다. |
| [principle-subtract-before-you-add](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/principle-subtract-before-you-add/SKILL.md) | 기능을 더하거나 구조를 바꾸기 전에 죽은 코드, 중복 검사와 불필요한 참조를 제거합니다. |
| [principle-test-behavior-not-implementation](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/principle-test-behavior-not-implementation/SKILL.md) | 사용자가 관찰할 수 있는 결과를 테스트해 내부 구현만 바뀌었을 때 테스트가 깨지는 일을 줄입니다. |
| [principle-type-system-discipline](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/principle-type-system-discipline/SKILL.md) | 의미가 다른 값을 타입으로 구별하고, 외부 데이터는 경계에서 검사해 잘못된 상태를 줄입니다. |
| [recall](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/recall/SKILL.md) | 이전 채팅, 실제 작업 상태와 공유 기록에서 최근 작업 맥락을 복원합니다. |
| [reflect](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/reflect/SKILL.md) | 현재 대화에서 다시 적용할 교훈을 추려 기존 스킬에서 바꿀 위치를 찾습니다. |
| [reframe](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/reframe/SKILL.md) | 해결하려는 일을 분야에서 쓰는 용어와 유사 문제의 틀로 다시 표현합니다. |
| [reproduce-and-fix-issues](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/automations/benny/skills/reproduce-and-fix-issues/SKILL.md) | Benny의 이슈 재현 단계로, 재현 근거와 수정 전후 동작을 확인해 범위가 정해진 초안 PR을 준비합니다. |
| [setup-benny](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/automations/benny/skills/setup-benny/SKILL.md) | Benny가 사용할 Slack, 이슈 추적기, 저장소, 분류 규칙과 모델·예산 설정을 맞춥니다. |
| [setup-pstack](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/setup-pstack/SKILL.md) | 사용 가능한 모델을 확인하고 pstack 역할별 모델과 추론 수준을 지정합니다. |
| [sharpen](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/sharpen/SKILL.md) | 작업 범위는 유지하면서 중요한 부분을 더 구체적으로 검증하도록 요청문을 다듬습니다. |
| [show-me-your-work](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/show-me-your-work/SKILL.md) | 장시간 작업의 결정, 이유, 증거 위치와 결과를 TSV에 한 줄씩 남깁니다. |
| [statechart](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/statechart/SKILL.md) | TLA+ 모델이나 Lean 4 증명의 확인 결과와 상태·증명 관계를 Mermaid로 보여 줍니다. |
| [swarm](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/swarm/SKILL.md) | 여러 작업자를 병렬로 실행해 조사 범위를 넓히고 하나의 보고서로 결과를 합칩니다. |
| [tdd](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/tdd/SKILL.md) | 요청이 명시적이거나 저비용 재현 테스트가 뚜렷할 때 실패를 확인하고 수정 후 통과시킵니다. |
| [teach](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/teach/SKILL.md) | 코드가 어떻게 움직이는지와 왜 그렇게 만들었는지를 엮어 설명합니다. |
| [technical-writing](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/technical-writing/SKILL.md) | 문서 유형과 독자가 필요한 작업에 맞춰 정보 구조, 문장과 용어를 다듬습니다. |
| [triage-issue-reports](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/automations/benny/skills/triage-issue-reports/SKILL.md) | Slack 신고를 읽고, 증거와 중복 이슈를 확인한 뒤 분류 결과를 해당 스레드에 남깁니다. |
| [typescript-best-practices](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/typescript-best-practices/SKILL.md) | TypeScript 코드를 읽고 수정할 때 타입과 구현 판단의 기준을 제공합니다. |
| [unslop](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/unslop/SKILL.md) | 글에서 상투적 표현과 불필요한 말을 줄여 구체적으로 고칩니다. |
| [why](https://github.com/cursor/plugins/blob/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack/skills/why/SKILL.md) | 설계·회귀·기준값에 관한 의사결정의 배경과 절충을 출처에 근거해 설명합니다. |
