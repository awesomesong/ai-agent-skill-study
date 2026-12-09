# 에이전트 스킬 학습 가이드

세 프로젝트를 **Agent Skills → Superpowers → pstack** 순서로 읽어 보세요. Agent Skills에서 개발 단계별로 어떤 스킬을 고르는지 익히고, Superpowers에서 설계가 실행 계획과 검증으로 이어지는 과정을 따라간 뒤, pstack에서 목표와 완료 조건으로 작업 절차를 고르는 방식을 살펴봅니다. 학습 중 다른 경로가 궁금하면 [전체 폴더 구조](FOLDER-STRUCTURE.md)에서 숨김 폴더와 모든 하위 폴더를 확인할 수 있습니다.

각 폴더의 역할, 문서의 공통점과 차이, 스킬 104개의 한글 설명은 [Markdown 조사 가이드](MARKDOWN-STUDY.md)에 있습니다. 원본 Markdown 439개의 경로와 내용은 [Markdown 문서 목록](MARKDOWN-INDEX.md)에서 찾아볼 수 있습니다.

## 1. Agent Skills · 개발 단계에 맞는 스킬 고르기

```text
agent-skills/
├── skills/                              # 개발 단계별 스킬
│   ├── using-agent-skills/SKILL.md       # 현재 작업에 맞는 스킬 찾기
│   └── planning-and-task-breakdown/SKILL.md
├── .claude/commands/                    # Claude Code의 작업 명령
├── .codex-plugin/plugin.json            # Codex 플러그인 설정
├── references/                          # 참고 자료
├── evals/                               # 평가 자료
└── docs/                                # 도구별 설치·사용 안내
```

1. `using-agent-skills`에서 요구사항이 모호할 때와 명세가 이미 있을 때 각각 어느 스킬로 연결되는지 찾습니다. [스킬 선택 기준](https://github.com/addyosmani/agent-skills/blob/main/skills/using-agent-skills/SKILL.md)
2. `planning-and-task-breakdown`에서 작업마다 완료 조건을 붙이는 방식을 읽습니다. 실습 과제를 구현 전에 확인할 수 있는 항목 두 개로 쪼개 보세요. [작업 분해 스킬](https://github.com/addyosmani/agent-skills/blob/main/skills/planning-and-task-breakdown/SKILL.md)
3. Codex에서 스킬이 어디서 들어오는지 궁금하면 `plugin.json`의 `skills` 값이 가리키는 폴더를 확인합니다. [저장소 구조](https://github.com/addyosmani/agent-skills/tree/main) · [Codex 설정](https://github.com/addyosmani/agent-skills/blob/main/.codex-plugin/plugin.json)

## 2. Superpowers · 설계에서 완료 검증까지 따라가기

```text
superpowers/
├── skills/
│   ├── brainstorming/SKILL.md                 # 요구사항과 설계 합의
│   ├── writing-plans/SKILL.md                  # 파일·테스트 단위로 계획 작성
│   ├── executing-plans/SKILL.md                # 현재 세션에서 계획 실행
│   └── verification-before-completion/SKILL.md # 완료를 뒷받침할 실행 결과 확인
├── hooks/                                      # 도구별 시작 훅과 실행 파일
├── tests/                                      # 프로젝트 테스트
└── .codex-plugin/plugin.json                  # Codex 플러그인 설정
```

1. `brainstorming`에서 구현 전 확인해야 할 질문을 찾고, 실습의 입력과 결과를 두세 문장으로 씁니다. [설계 스킬](https://github.com/obra/superpowers/blob/main/skills/brainstorming/SKILL.md)
2. `writing-plans`를 보며 수정할 파일, 먼저 실패할 테스트, 구현 뒤 다시 실행할 명령을 적습니다. 필요하면 `executing-plans`에서 현재 세션으로 계획을 실행하는 방식도 읽어 보세요. [계획 작성](https://github.com/obra/superpowers/blob/main/skills/writing-plans/SKILL.md) · [현재 세션에서 실행](https://github.com/obra/superpowers/blob/main/skills/executing-plans/SKILL.md)
3. 완료라고 말하기 직전에 어떤 명령을 다시 실행하고 어떤 결과를 확인할지 정합니다. [완료 검증 스킬](https://github.com/obra/superpowers/blob/main/skills/verification-before-completion/SKILL.md) · [저장소 구조](https://github.com/obra/superpowers/tree/main)

## 3. pstack · 목표에 맞는 작업 절차와 검증 기준 살펴보기

```text
cursor/plugins/pstack/
├── .cursor-plugin/plugin.json           # Cursor 플러그인 설정
├── skills/
│   ├── poteto-mode/                     # 작업 절차 선택 및 실행 지침
│   ├── principle-prove-it-works/        # 실제 동작을 확인하는 원칙
│   └── principle-guard-the-context-window/ # 읽는 자료와 출력 범위를 조절하는 원칙
├── agents/                              # 에이전트 역할 정의
├── automations/benny/                   # 자동화용 스킬과 템플릿
└── docs/guide/                          # 사용법과 실전 예시
```

1. 가이드에서 `/poteto-mode`가 목표와 완료 조건을 보고 작업 절차를 고르는 예시를 읽습니다. 실습에서도 한 문장 목표와 확인 가능한 결과를 적어 보세요. [pstack 가이드](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/README.md) · [`poteto-mode` 스킬](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/SKILL.md)
2. `principle-prove-it-works`를 읽고 확인할 실제 출력을 하나 정합니다. `principle-guard-the-context-window`에서는 파일 범위와 출력량을 제한하는 방식을 살펴보세요. [동작 검증 원칙](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-prove-it-works/SKILL.md) · [컨텍스트 관리 원칙](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-guard-the-context-window/SKILL.md)
3. 야간 작업이 궁금하면 가이드 7장의 완료 조건, 중단 조건, 결정 기록을 먼저 읽습니다. 이 세 가지는 현재 쓰는 Codex 작업에도 적용할 수 있습니다. [야간 실행 가이드](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/07-overnight.md) · [플러그인 구조](https://github.com/cursor/plugins/tree/main/pstack)

## 한 가지 과제로 45분 실습

**과제** — 문자열 배열에서 앞뒤 공백을 제거하고, 빈 항목과 중복을 빼되 처음 등장한 순서와 대소문자 구분은 유지합니다. 예를 들어 `[" B ", "", "a", "B", " b ", "a"]`의 결과는 `["B", "a", "b"]`입니다.

| 시간 | 해볼 일 | 남길 것 |
| --- | --- | --- |
| 15분 | Agent Skills 방식으로 요구사항을 검증 가능한 작업 두 개로 쪼갭니다. | 각 작업의 입력과 예상 출력 |
| 15분 | Superpowers 방식으로 중복·순서를 검증할 테스트를 먼저 적고, 구현 후 같은 테스트를 다시 실행합니다. | 테스트 명령과 실행 결과 |
| 15분 | pstack 방식으로 목표와 완료 조건을 한 문장씩 쓰고, 예시 입력을 실제 함수에 넣어 결과를 확인합니다. | 실제 출력과 작성한 완료 조건 |

정리한 내용에서 반복해서 쓸 절차 하나를 고른 뒤, 한 파일짜리 `SKILL.md`로 적어 보세요. `name`과 `description`에 호출할 상황을 쓰고, 본문에는 수행 순서와 완료를 증명할 방법을 남깁니다. 세 프로젝트를 읽을 때도 **언제 호출되는가 → 무엇을 시키는가 → 무엇을 확인하는가**를 같은 기준으로 보면 차이가 드러납니다.

## 컴퓨터를 끄고 실행하기

다음에 전원을 끈 뒤에도 계속할 일은 Codex에서 `Work in` → `Cloud` → `Default environment`를 선택해 시작할 수 있습니다. 기본 환경에서는 저장소를 지정하지 않고 작업을 시작할 수 있습니다. 이 프로젝트처럼 공개 링크만으로 충분한 작업이라면 요청에 링크와 결과물 형식을 적어 두세요. [Codex Cloud 실행 안내](https://learn.chatgpt.com/docs/cloud)

사용량이 중요할 때는 한 번의 요청에 읽을 경로, 결과 분량, 완료 조건을 적어 주세요. 이 학습이라면 `각 README와 대표 SKILL.md만 읽고, 한글 Markdown 한 파일에 폴더 구조와 45분 실습을 정리한 뒤 종료` 정도면 충분합니다. Plus에서는 로컬과 클라우드가 사용량 한도를 공유하며, 작업에 따라 클라우드가 더 많은 한도를 사용할 수 있습니다. [Codex 사용량 안내](https://learn.chatgpt.com/docs/pricing#included-usage)

## 출처와 라이선스

`.sources/`의 영어 원문과 `ko/`의 한글 번역본은 아래 프로젝트의 문서를 조사한 커밋 그대로 옮기고 번역한 것입니다. 세 프로젝트 모두 MIT 라이선스이며, 각 라이선스 전문을 함께 둡니다.

| 프로젝트 | 원본 | 라이선스 |
| --- | --- | --- |
| Agent Skills | [addyosmani/agent-skills · 57d90c8](https://github.com/addyosmani/agent-skills/tree/57d90c8b288b6d87787e6451f24af6e095ef4488) | [MIT](.sources/agent-skills/LICENSE) |
| Superpowers | [obra/superpowers · 22f0b46](https://github.com/obra/superpowers/tree/22f0b463e7a5e579904dd6211a520321035526f7) | [MIT](.sources/superpowers/LICENSE) |
| pstack | [cursor/plugins의 pstack/ · fed69df](https://github.com/cursor/plugins/tree/fed69df5f88e94d4915417e88d6f7c37759625b6/pstack) | [MIT](.sources/pstack/LICENSE) |
