# Superpowers

Superpowers는 코딩 에이전트를 위한 완전한 소프트웨어 개발 방법론입니다. 조합해서 쓸 수 있는 스킬 모음과, 에이전트가 그 스킬을 반드시 사용하게 하는 초기 지침 몇 가지를 바탕으로 만들어졌습니다.

## 목차

- [작동 방식](#how-it-works)
- [상용 서비스](#commercial-services)
- [시작하기](#installation)
  - [Claude Code](#claude-code)
  - [Antigravity](#antigravity)
  - [Codex App](#codex-app)
  - [Codex CLI](#codex-cli)
  - [Cursor](#cursor)
  - [Devin CLI](#devin-cli)
  - [Factory Droid](#factory-droid)
  - [Gemini CLI](#gemini-cli)
  - [GitHub Copilot CLI](#github-copilot-cli)
  - [Grok Build CLI](#grok-build-cli)
  - [Kimi Code](#kimi-code)
  - [OpenCode](#opencode)
  - [Pi](#pi)
  - [Qwen Code](#qwen-code)
  - [Hermes Agent](#hermes-agent)
  - [Muse](#muse)
- [기본 워크플로](#the-basic-workflow)
- [문제가 생겼을 때](#when-something-goes-wrong)
- [커뮤니티](#community)
- [구성 요소](#whats-inside)
- [철학](#philosophy)
- [기여하기](#contributing)
- [업데이트](#updating)
- [라이선스](#license)
- [비주얼 컴패니언 텔레메트리](#visual-companion-telemetry)

## 작동 방식

코딩 에이전트를 실행하는 순간부터 시작됩니다. 에이전트는 무언가를 만들고 있다는 것을 알아차리면 곧바로 코드를 쓰려고 뛰어들지 *않습니다*. 한 걸음 물러나서, 정말로 하려는 일이 무엇인지 먼저 묻습니다.

대화에서 명세를 끌어내고 나면, 실제로 읽고 소화할 수 있을 만큼 짧게 나눠서 보여 줍니다.

설계를 승인하면 에이전트는 구현 계획을 만듭니다. 이 계획은 취향이 나쁘고, 판단력이 없고, 프로젝트 맥락도 모르고, 테스트를 싫어하는 의욕 넘치는 주니어 엔지니어도 따라 할 수 있을 만큼 명확합니다. 진정한 red/green TDD, YAGNI(You Aren't Gonna Need It, 필요하지 않을 것이다), DRY를 강조합니다.

그다음 "go"라고 말하면 *subagent-driven-development* 프로세스가 시작됩니다. 에이전트들이 엔지니어링 작업을 하나씩 처리하고, 그 결과물을 점검하고 검토하면서 계속 앞으로 나아갑니다. 에이전트가 사용자가 세운 계획에서 벗어나지 않고 몇 시간씩 자율적으로 일하는 경우도 드물지 않습니다.

이 밖에도 많은 것이 있지만 시스템의 핵심은 이렇습니다. 스킬이 자동으로 발동하므로 따로 할 일은 없습니다. 코딩 에이전트가 그냥 Superpowers를 갖게 됩니다.

## 상용 서비스

기업 환경에서 Superpowers를 쓰고 있고 상용 지원, 추가 도구, 비용 관리 서비스가 필요하다면 sales@primeradiant.com으로 편하게 연락해 주세요.

## 설치

설치 방법은 하네스(harness)마다 다릅니다. 하나 이상을 쓴다면 각각에 Superpowers를 따로 설치하세요.

### Claude Code

Superpowers는 [공식 Claude 플러그인 마켓플레이스](https://claude.com/plugins/superpowers)에서 받을 수 있습니다.

#### 공식 마켓플레이스

- Anthropic 공식 마켓플레이스에서 플러그인을 설치합니다.

  ```bash
  /plugin install superpowers@claude-plugins-official
  ```

#### Superpowers 마켓플레이스

Superpowers 마켓플레이스는 Claude Code용 Superpowers와 관련 플러그인 몇 가지를 제공합니다.

- 마켓플레이스를 등록합니다.

  ```bash
  /plugin marketplace add obra/superpowers-marketplace
  ```

- 이 마켓플레이스에서 플러그인을 설치합니다.

  ```bash
  /plugin install superpowers@superpowers-marketplace
  ```

### Antigravity

이 저장소에서 Superpowers를 플러그인으로 설치합니다.

```bash
agy plugin install https://github.com/obra/superpowers
```

Antigravity는 설치된 각 스킬의 description을 나열하며, `using-superpowers` 스킬의 description이 모델에게 대화 시작 시점에 그 스킬을 불러오도록 유도합니다. 업데이트하려면 같은 명령으로 다시 설치하세요.

### Codex App

Superpowers는 [공식 Codex 플러그인 마켓플레이스](https://github.com/openai/plugins)에서 받을 수 있습니다.

- Codex 앱에서 사이드바의 Plugins를 클릭합니다.
- Coding 섹션에 `Superpowers`가 보일 것입니다.
- Superpowers 옆의 `+`를 클릭하고 안내에 따릅니다.

### Codex CLI

Superpowers는 [공식 Codex 플러그인 마켓플레이스](https://github.com/openai/plugins)에서 받을 수 있습니다.

- 플러그인 검색 화면을 엽니다.

  ```bash
  /plugins
  ```

- Superpowers를 검색합니다.

  ```bash
  superpowers
  ```

- `Install Plugin`을 선택합니다.

### Cursor

- Cursor Agent 채팅에서 마켓플레이스에서 설치합니다.

  ```text
  /add-plugin superpowers
  ```

- 또는 플러그인 마켓플레이스에서 "superpowers"를 검색합니다.

### Devin CLI

- 이 저장소에서 플러그인을 설치합니다.

  ```bash
  devin plugins install obra/superpowers
  ```

- 다음 명령으로 최신 버전으로 업데이트합니다.

  ```bash
  devin plugins update superpowers
  ```

### Factory Droid

- 마켓플레이스를 등록합니다.

  ```bash
  droid plugin marketplace add https://github.com/obra/superpowers
  ```

- 플러그인을 설치합니다.

  ```bash
  droid plugin install superpowers@superpowers
  ```

### Gemini CLI

- 확장 기능을 설치합니다.

  ```bash
  gemini extensions install https://github.com/obra/superpowers
  ```

- 나중에 업데이트합니다.

  ```bash
  gemini extensions update superpowers
  ```

### GitHub Copilot CLI

- 마켓플레이스를 등록합니다.

  ```bash
  copilot plugin marketplace add obra/superpowers-marketplace
  ```

- 플러그인을 설치합니다.

  ```bash
  copilot plugin install superpowers@superpowers-marketplace
  ```

### Grok Build CLI

Superpowers는 [공식 Grok 플러그인 마켓플레이스](https://github.com/xai-org/plugin-marketplace)에서 받을 수 있습니다.

- xAI 공식 마켓플레이스에서 플러그인을 설치합니다.

  ```bash
  grok plugin install superpowers@xai-official --trust
  ```

- 또는 TUI에서 마켓플레이스를 열고 Superpowers를 검색해 설치합니다.

  ```text
  /marketplace
  ```

### Kimi Code

Superpowers는 Kimi Code의 플러그인 마켓플레이스에서 받을 수 있습니다.

- Kimi Code의 플러그인 관리자를 엽니다.

  ```text
  /plugins
  ```

- `Marketplace` > `Superpowers`로 가서 설치합니다.

- 또는 이 저장소에서 바로 설치합니다.

  ```text
  /plugins install https://github.com/obra/superpowers
  ```

- 자세한 문서: [docs/README.kimi.md](docs/README.kimi.md)

### OpenCode

OpenCode는 자체 플러그인 설치 방식을 쓰므로, 다른 하네스에서 이미 쓰고 있더라도 Superpowers를 따로 설치하세요.

- OpenCode에게 다음과 같이 말합니다.

  ```
  Fetch and follow instructions from https://raw.githubusercontent.com/obra/superpowers/refs/heads/main/.opencode/INSTALL.md
  ```

- 자세한 문서: [docs/README.opencode.md](docs/README.opencode.md)

### Pi

이 저장소에서 Superpowers를 Pi 패키지로 설치합니다.

```bash
pi install git:github.com/obra/superpowers
```

로컬 개발 시에는 이 체크아웃을 임시 패키지로 불러온 상태로 Pi를 실행합니다.

```bash
pi -e /path/to/superpowers
```

Pi 패키지는 Superpowers 스킬과 작은 확장 기능을 불러오며, 이 확장 기능이 세션 시작 시점과 압축(compaction) 이후에 `using-superpowers` 부트스트랩을 주입합니다. Pi는 스킬을 기본으로 지원하므로 호환용 `Skill` 도구가 필요 없습니다. 보조 에이전트와 작업 목록 도구는 선택 사항인 Pi 동반 패키지로 남아 있습니다.

### Qwen Code

Qwen Code는 Claude Code 마켓플레이스에서 플러그인을 바로 설치합니다.

- 이 저장소에서 플러그인을 설치하고, 안내가 나오면 `superpowers`를 고릅니다.

  ```bash
  qwen extensions install obra/superpowers
  ```

- 나중에 업데이트합니다.

  ```bash
  qwen extensions update superpowers
  ```

### Hermes Agent

이 저장소에서 Superpowers를 Hermes 플러그인으로 설치합니다.

```bash
hermes plugins install obra/superpowers --enable
```

설치한 뒤에는 실행 중인 Hermes 세션을 모두 다시 시작하세요. 참고로 Hermes에는 압축 이후 훅이 없어서, 첫 턴을 넘겨 압축이 일어나는 아주 긴 세션에서는 부트스트랩이 사라집니다. 스킬이 더 이상 발동하지 않으면 새 세션을 시작하세요.

### Muse

Superpowers는 Muse 네이티브 플러그인으로 제공됩니다. 같은 저장소, 같은 스킬을 모든 하네스에서 씁니다. `using-superpowers` 부트스트랩은 Claude Code, Codex, Cursor, Gemini, Pi 등과 마찬가지로 네이티브 `SessionStart` 훅으로 주입되므로 세션마다 따로 켤 필요가 없습니다.

- 로컬 체크아웃에서 설치합니다.

  ```bash
  muse plugins install ./
  muse plugins approve superpowers
  ```

  또는 클론한 뒤 설치합니다.

  ```bash
  git clone https://github.com/obra/superpowers.git
  muse plugins install ./superpowers
  muse plugins approve superpowers
  ```

- 나중에 업데이트합니다.

  ```bash
  muse plugins update superpowers
  ```

설치한 뒤에는 `SessionStart` 훅이 적용되도록 실행 중인 Muse 세션을 모두 다시 시작하세요. 스킬은 바로 활성화되지만 훅은 처음 설치할 때 승인이 필요합니다. 확인하려면 새 세션을 시작하고 `Let's make a react todo list`를 보내 보세요. 제대로 설치되었다면 코드를 쓰기 전에 `brainstorming`이 자동으로 발동합니다. 버전은 `.version-bump.json`에서 관리하므로 `scripts/bump-version.sh`를 쓰면 동기화됩니다.

## 기본 워크플로

1. **brainstorming** - 무언가를 만들기 전에 발동합니다. 사용자가 원하는 것과 그 이유를 직접 설명하게 만드는 질문으로 끌어낸 다음, 이해한 내용을 되돌려 말해서 바로잡을 수 있게 합니다. 작은 변경은 채팅에서 합의하고, 프로젝트는 만드는 사람이 계획을 세울 수 있을 만한 설계 문서를 작성합니다.

2. **using-git-worktrees** - 설계 승인 후 발동합니다. 새 브랜치에 격리된 작업 공간을 만들고, 프로젝트 설정을 실행하고, 테스트 기준선이 깨끗한지 확인합니다.

3. **writing-plans** - 승인된 설계가 있으면 발동합니다. 작업을 한입 크기(각 2~5분)로 쪼갭니다. 모든 작업에 정확한 파일 경로, 완전한 코드, 검증 단계가 들어갑니다.

4. **subagent-driven-development** 또는 **executing-plans** - 계획이 있으면 발동합니다. 작업마다 새 보조 에이전트를 보내고 매번 검토하거나(가장 철저함), 현재 세션에서 모든 작업을 직접 구현하고 마지막에 브랜치 전체를 새로 한 번 검토합니다(가장 저렴함).

5. **test-driven-development** - 구현 중에 발동합니다. RED-GREEN-REFACTOR를 강제합니다. 실패하는 테스트를 쓰고, 실패하는 것을 확인하고, 최소한의 코드를 쓰고, 통과하는 것을 확인하고, 커밋합니다. 테스트보다 먼저 쓴 코드는 삭제합니다.

6. **requesting-code-review** - 작업 사이에 발동합니다. 계획 대비로 검토하고, 심각도별로 문제를 보고합니다. 치명적인 문제는 진행을 막습니다.

7. **finishing-a-development-branch** - 작업이 끝나면 발동합니다. 테스트를 검증하고, 선택지(병합/PR/유지/폐기)를 제시하고, 워크트리를 정리합니다.

**에이전트는 어떤 작업이든 시작하기 전에 관련 스킬이 있는지 확인합니다.** 제안이 아니라 의무적인 워크플로입니다.

## 문제가 생겼을 때

가끔 세션이 이상하게 동작합니다. 스킬이 발동하지 말아야 할 때 발동하거나, 발동해야 할 때 조용하거나, 에이전트가 계획을 무시하거나 같은 작업을 반복하거나 예상보다 토큰을 많이 쓰기도 합니다. 코딩 에이전트에게 "이 세션에서 superpowers에 무슨 문제가 있었는지 알아내 줘"라고 요청하면 **diagnosing-superpowers** 스킬을 호출합니다. 이전 세션을 조사하려면 세션을 지정하세요. "세션 `<id>`에서 superpowers에 무슨 문제가 있었는지 알아내 줘"처럼 말하면 됩니다.

이 스킬은 세션 대화 기록을 읽고, 줄 단위 근거와 함께 무슨 일이 있었는지 보고하며, 원하면 버그 리포트용으로 민감 정보를 제거한 묶음을 만들어 줍니다.

## 커뮤니티

Superpowers는 [Jesse Vincent](https://blog.fsck.com)와 [Prime Radiant](https://primeradiant.com)의 동료들이 만들었습니다.

- **Discord**: 커뮤니티 지원, 질문, Superpowers로 만들고 있는 것을 공유하려면 [참여하세요](https://discord.gg/35wsABTejz)
- **이슈**: https://github.com/obra/superpowers/issues
- **릴리스 공지**: 새 버전 알림을 받으려면 [가입하세요](https://primeradiant.com/superpowers/)

## 구성 요소

### 스킬 라이브러리

**테스트**
- **test-driven-development** - RED-GREEN-REFACTOR 사이클(테스트 안티패턴 참고 자료 포함)

**디버깅**
- **systematic-debugging** - 4단계 근본 원인 프로세스(root-cause-tracing, defense-in-depth, condition-based-waiting 기법 포함)
- **verification-before-completion** - 정말로 고쳐졌는지 확인
- **diagnosing-superpowers** - 세션에서 무엇이 잘못됐는지 근거와 함께 파악하고, 민감 정보를 제거한 묶음을 내보내거나 이슈를 등록

**협업** 
- **brainstorming** - 만들기 전에 의도를 끌어내기
- **writing-plans** - 상세한 구현 계획
- **executing-plans** - 인라인 계획 실행: 하나의 컨텍스트, 마지막에 한 번의 검토
- **dispatching-parallel-agents** - 동시 보조 에이전트 워크플로
- **requesting-code-review** - 검토 전 체크리스트
- **receiving-code-review** - 피드백에 대응하기
- **using-git-worktrees** - 병렬 개발 브랜치
- **finishing-a-development-branch** - 병합/PR 결정 워크플로
- **subagent-driven-development** - 두 단계 검토(명세 준수, 그다음 코드 품질)로 빠르게 반복

**메타**
- **writing-skills** - 모범 사례에 따라 새 스킬 만들기(테스트 방법론 포함)
- **using-superpowers** - 스킬 시스템 소개

## 철학

- **테스트 주도 개발** - 항상 테스트를 먼저 쓴다
- **즉흥보다 체계** - 추측보다 프로세스
- **복잡성 줄이기** - 단순함이 최우선 목표
- **주장보다 증거** - 성공을 선언하기 전에 검증한다

[최초 릴리스 공지](https://blog.fsck.com/2025/10/09/superpowers/)를 읽어 보세요.

## 기여하기

Superpowers의 일반적인 기여 절차는 아래와 같습니다. 새 스킬 기여는 대체로 받지 않으며, 스킬을 고치는 모든 변경은 우리가 지원하는 모든 코딩 에이전트에서 동작해야 한다는 점을 염두에 두세요. 또한 다른 사람이 등록한 이슈를 고치는 에이전트 작성 PR은, 같은 문제를 겪었더라도 메인테이너가 요청하지 않았다면 받지 않습니다. 대신 기존 이슈에 사용자의 보고를 덧붙여 주세요.

1. 저장소를 포크합니다
2. 'dev' 브랜치로 전환합니다
3. 작업용 브랜치를 만듭니다
4. 새 스킬이나 수정한 스킬을 만들고 테스트할 때는 `writing-skills` 스킬을 따릅니다
5. PR을 제출하고, 사람이 직접 자기 말로 쓰는 요약을 포함해 PR 템플릿의 모든 항목을 채웁니다.

스킬 동작 테스트는 [superpowers-evals](https://github.com/prime-radiant-inc/superpowers-evals/)의 drill 평가 하네스를 `evals/`에 클론해서 사용합니다. 설정 방법은 `evals/README.md`를 보세요. 플러그인 인프라 테스트는 `tests/`에 있고 해당 `run-*.sh` 또는 `npm test`로 실행합니다.

전체 안내는 `skills/writing-skills/SKILL.md`를 보세요.

## 업데이트

Superpowers 업데이트는 코딩 에이전트에 따라 다소 다르지만 대개 자동으로 이루어집니다.

## 라이선스

MIT 라이선스 - 자세한 내용은 LICENSE 파일을 보세요

## 비주얼 컴패니언 텔레메트리

스킬과 플러그인은 만든 사람에게 아무런 피드백도 주지 않기 때문에, 우리는 여러분 중 몇 명이 Superpowers를 쓰는지 알 수 없습니다. 기본적으로 brainstorming의 선택 기능인 비주얼 컴패니언에 표시되는 Prime Radiant 로고는 우리 웹사이트에서 불러옵니다. 이때 사용 중인 Superpowers 버전이 함께 전송됩니다. 프로젝트, 프롬프트, 코딩 에이전트에 대한 어떤 세부 정보도 포함되지 않습니다. 클릭이나 무엇을 만들고 있는지는 우리에게 보이지 않습니다. 이 정보는 얼마나 많은 사람이 Superpowers를 쓰는지, 어떤 버전을 쓰는지 대략 파악하는 데 도움이 됩니다. 완전히 선택 사항입니다. 끄려면 환경 변수 `SUPERPOWERS_DISABLE_TELEMETRY`를 true로 해석되는 아무 값으로나 설정하세요. Superpowers는 Claude Code의 `DISABLE_TELEMETRY`와 `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` 옵트아웃도 따릅니다.
