# Agent Skills에 기여하기

관심을 가져 주셔서 감사합니다! 이 프로젝트는 AI 코딩 에이전트를 위한 프로덕션 수준의 엔지니어링 스킬 모음입니다.

처음이신가요? [docs/developer-onboarding.md](docs/developer-onboarding.md)는 저장소의 구성(다섯 개 계층, 검증 루프, 기여 경로)을 안내하는 투어 문서이며, 이 문서와 [skill-anatomy.md](docs/skill-anatomy.md), [evals/README.md](evals/README.md)를 언제 읽어야 하는지도 알려 줍니다. 이 파일은 공식 규칙서이고, 온보딩 가이드는 지도입니다.

## 새 스킬 추가하기

### 새 스킬을 제안하기 전에

이 팩은 이미 개발 수명 주기 대부분을 다루고 있어서, 기존 스킬이나 열려 있는 다른 PR과 겹치는 제안이 많습니다. 검토자가 중복 건을 분류하느라 시간을 쓰지 않도록, PR을 열기 전에 다음을 확인하세요.

1. **카탈로그를 검색하세요.** [README의 스킬 목록](README.md)을 둘러보고 `skills/`를 훑어서, 아이디어의 전부 또는 일부를 이미 다루는 스킬이 있는지 확인하세요.
2. **열려 있는 PR을 확인하세요.** `gh pr list --state open`을 실행하거나(또는 PR 탭을 둘러보고) 같은 주제의 제안이 있는지 찾아보세요. 비슷한 스킬이 이미 여러 개 몰려 있으니 거기에 더 보태지 마세요.
3. **반려된 제안을 확인하세요.** [스킬 변경 반려 기록부](evals/skill-impact.md)에서 아이디어와 겹치는 이전 제안을 검색하고, 같은 작업을 되풀이하기 전에 그 평가(eval) 근거를 검토하세요.
4. **구조 문서를 읽으세요.** 아이디어가 [docs/skill-anatomy.md](docs/skill-anatomy.md)의 형식, 즉 모호한 조언이 아니라 검증이 포함된 실행 가능한 워크플로에 맞는지 확인하세요.
5. **PR 설명에서 빈틈을 정당화하세요.** 기존 스킬, 열려 있는 PR, 이전에 반려된 제안이 왜 이 내용을 다루지 못하는지 명시하세요. 겹친다면 새 스킬을 추가하는 대신 기존 스킬을 확장하는 방안을 제안하세요.
6. **모델 특화 우회책을 제거하세요.** 모델 이름, 모델 버전, 또는 특정 에이전트 고유의 도구 이름을 언급하지 않고는 정당화할 수 없는 단계라면 스킬에 넣지 마세요. 대신 그 기능(capability)을 설명하세요([우회책이 아니라 절차를 쓰세요](docs/skill-anatomy.md#write-the-procedure-not-the-workaround) 참고).

아이디어가 기존 스킬의 개선이라면, 새 디렉터리를 만들기보다 그 스킬을 집중적으로 수정하는 편이 좋습니다.

### 스킬 만들기

1. `skills/` 아래에 kebab-case 이름으로 디렉터리를 만듭니다
2. [docs/skill-anatomy.md](docs/skill-anatomy.md)의 형식을 따라 `SKILL.md`를 추가합니다
3. `name`과 `description` 필드가 있는 YAML 머리말을 넣고, 최상위에는 벤더 키나 런타임 키를 넣지 않습니다(그런 키는 `metadata` 아래나 에이전트별 어댑터 파일에 둡니다. [docs/advanced-per-agent-configuration.md](docs/advanced-per-agent-configuration.md) 참고)
4. `description`은 스킬이 하는 일(3인칭)로 시작하고, 이어서 `Use when` 트리거 조건을 하나 이상 포함해야 합니다

### 스킬 품질 기준

스킬은 다음을 갖추어야 합니다.

- **구체적** — 모호한 조언이 아니라 실행 가능한 단계
- **검증 가능** — 증거 요구 사항이 포함된 명확한 종료 기준
- **실전 검증됨** — 이론적 이상이 아니라 실제 엔지니어링 워크플로에 기반
- **최소한** — 에이전트를 올바르게 이끄는 데 필요한 내용만

### 구조

모든 새 스킬에는 다음이 있어야 합니다.

- 스킬 디렉터리 안의 `SKILL.md`
- 유효한 `name`과 `description`이 있는 YAML 머리말
- `evals/cases/<skill-name>.json`의 평가 케이스 파일 — 긍정 트리거 3개 이상, 부정 트리거 2개 이상(가능하면 `owner` 포함), 행동 평가(behavioral eval) 1개 이상. 실행 평가는 `evals/fixtures/` 아래의 실제 파일을 바탕으로 해야 합니다. 대화형 스킬은 대신 검토자 승인을 받는 `kind: "dialogue"` 평가를 쓸 수 있습니다([evals/README.md](evals/README.md) 참고). CI가 이 요구 사항을 강제합니다.

새 스킬은 대체로 표준 구조를 따라야 합니다.

- **개요(Overview)** — 이 스킬이 하는 일과 중요한 이유
- **사용 시점(When to Use)** — 발동 조건
- **프로세스(Process)** — 단계별 워크플로
- **흔한 착각 → 바로잡기(Common Rationalizations)** — 에이전트가 단계를 건너뛰려고 대는 핑계와 그에 대한 반박
- **위험 신호(Red Flags)** — 스킬이 잘못 적용되고 있다는 경고 징후
- **검증(Verification)** — 스킬이 제대로 적용됐는지 확인하는 방법

위의 머리말 필드는 필수입니다. 섹션 구조는 권장 패턴이며, 같은 의도를 담고 스킬을 따라가기 쉽게 유지한다면 `How It Works`, `Workflow`, `Core Process` 같은 동등한 제목도 괜찮습니다.

### 하지 말아야 할 것

- 스킬 사이에 내용을 중복하지 마세요 — 다른 스킬을 참조하세요
- 실행 가능한 프로세스가 아니라 모호한 조언인 스킬을 추가하지 마세요
- 내용이 100줄을 넘지 않는다면 보조 파일을 만들지 마세요
- 다른 스킬과 모양만 맞추려고 빈 `scripts/` 디렉터리를 만들지 마세요 — 스킬에 실행 가능한 도우미가 있을 때만 `scripts/`를 추가하세요
- 공유 참고 자료를 스킬 디렉터리 안에 직접 넣지 마세요 — `references/`에 추가한 뒤 `node scripts/sync-shared-references.js`를 실행해, 그것을 링크한 스킬들로 복사되게 하세요

## 기존 스킬 수정하기

변경을 제안하기 전에, [스킬 변경 반려 기록부](evals/skill-impact.md)에서 같은 스킬에 영향을 준 이전 시도를 검색하고 그 평가 근거를 검토하세요.

- 변경은 집중적이고 최소한으로 유지하세요
- 기존 구조와 어조를 유지하세요
- 수정 후에도 YAML 머리말이 유효한지 테스트하세요

평가 결과에 따라 스킬이나 설명 변경이 반려되면, 기록부에 날짜, 대상 스킬, 시도한 변경의 간단한 설명, 1순위 점수의 변화(이전→이후), 반려된 PR 링크와 결과를 담은 행을 하나 추가하세요. 이 기록부 갱신은 별도로 기본 브랜치에 반영하세요. 반려된 제안 브랜치에만 남겨 두면 안 됩니다. 그 제안을 닫거나 강제 푸시할 때 기록이 사라질 수 있기 때문입니다.

## 호스트 가이드 추가하기

README의 설치 섹션에는 메인테이너가 현재 릴리스를 설치하고 실행해 본 호스트만 나열합니다. 그 밖의 호스트는 [docs/other-hosts.md](docs/other-hosts.md)에 한 줄만 추가합니다. 호스트 이름과 설치 명령입니다. 전용 설정 페이지, 벤더 링크, 로고, 이모지, 스크린샷은 넣지 않습니다.

- 호스트를 만든 회사에서 일한다면 PR에 그렇게 밝히세요.
- 메인테이너가 직접 실행해 보고 그 항목을 계속 최신으로 유지할 의향이 있으면, 해당 호스트는 README로 옮겨 갑니다.
- 호스트 가이드는 열린 순서대로 검토합니다.

## 저장소 범위 파일

루트의 `AGENTS.md`와 `CLAUDE.md`는 [`addyosmani/agent-skills`](https://github.com/addyosmani/agent-skills) 저장소 자체에서 작업하는 에이전트를 위한 설정 파일입니다. 설정 가이드나 문서를 쓸 때, 사용자에게 이 파일들을 자신의 프로젝트나 전역 에이전트 설정에 복사하라고 안내하지 마세요. 재사용할 자산은 `skills/`에 있는 스킬입니다.

## 번역

문서(README, `docs/`)나 스킬과 그 내용의 번역은 받지 않습니다. 스킬과 문서가 바뀔 때마다 번역본은 원본과 어긋나게 되는데, 에이전트 번역과 커뮤니티 교정에 기대지 않고는 장기적으로 유지할 방법이 없어 유지 비용만 늘고 얻는 가치는 적습니다. 모든 스킬, 문서, 기여물은 영어로 유지하세요.

## 훅 테스트

세션 시작 스크립트(`hooks/session-start.sh`)는 호스트의 `SessionStart` 훅에 연결되면 `using-agent-skills` 메타 스킬을 주입합니다. Claude Code 플러그인은 이 스크립트를 등록하지 않습니다. Claude Code는 스킬을 자체적으로 라우팅하고, 항상 켜져 있는 주입은 같은 작업에 라우터를 둘 만들게 되기 때문입니다([docs/getting-started.md](docs/getting-started.md) 참고). 이 스크립트는 네이티브 스킬 라우팅이 없는 호스트를 위해 남겨 두었습니다. 회귀(regression) 테스트인 `hooks/session-start-test.sh`는 `jq`가 있을 때와 없을 때 모두 스크립트의 JSON 페이로드를 검증합니다.

다음 파일을 건드리는 PR을 열기 전에 반드시 실행하세요.

- `hooks/session-start.sh`
- `skills/using-agent-skills/SKILL.md` (훅이 내장하는 메타 스킬 내용)

```bash
bash hooks/session-start-test.sh
```

기대 출력: `session-start JSON payload OK`. 어떤 단언이든 실패하면 스크립트는 0이 아닌 값으로 종료합니다.

### jq 없는 폴백 재현하기

`jq`가 `PATH`에 없어도 훅은 같은 `hookSpecificOutput` 봉투를 내보내며, `additionalContext`에 `jq`가 필요하다는 설명을 담습니다. 이 분기를 로컬에서 실행해 보려면 테스트를 호출할 때 `PATH`에서 `jq`가 있는 디렉터리를 제거하세요.

```bash
JQ_DIR=$(dirname "$(command -v jq)")
PATH=$(echo "$PATH" | tr ':' '\n' | grep -v "^${JQ_DIR}$" | tr '\n' ':' | sed 's/:$//') \
  bash hooks/session-start-test.sh
```

`jq`가 자기만의 디렉터리에 있을 때(예: Homebrew의 `/opt/homebrew/bin`, 수동 설치의 `/usr/local/bin`) 이 방법이 깔끔하게 동작합니다. `jq`가 테스트가 의존하는 다른 도구(예: `/usr/bin`의 `mktemp`)와 같은 시스템 bin 디렉터리를 쓴다면, 별도의 패키지 관리자로 `jq`를 설치해 자기 bin 디렉터리를 갖게 한 뒤 다시 실행하는 편이 간단합니다.

`PATH`를 걷어낸 상태에서는 훅의 `command -v jq` 확인이 실패하고 jq 없음 폴백이 실행됩니다. 테스트는 메타 스킬 본문 대신 `additionalContext`에 `jq is required` 안내가 있는지 단언합니다.

## 이슈 보고

다음을 발견하면 이슈를 열어 주세요.

- 잘못되었거나 오래된 지침을 주는 스킬
- 흔한 엔지니어링 워크플로에 대한 누락된 내용
- 스킬 사이의 불일치

스킬의 지침이 틀렸거나, 오래되었거나, 프로젝트에 맞지 않았다면(예: Maven이나 Gradle 저장소에서 `npm test`를 가정한 경우) [Skill gap](https://github.com/addyosmani/agent-skills/issues/new?template=skill-gap.yml) 이슈 양식을 사용하세요. 이 양식은 해당 스킬, 관련 발췌, 프로젝트 맥락, 대신 취한 조치를 묻기 때문에, 자유 형식 글 없이도 메인테이너가 분류할 수 있습니다.

## 라이선스

기여함으로써, 여러분의 기여물이 MIT 라이선스로 배포되는 데 동의하는 것으로 간주합니다.
