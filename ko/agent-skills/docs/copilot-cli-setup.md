# GitHub Copilot CLI에서 agent-skills 사용하기

독립 실행형 `copilot` 명령줄 도구는 이 저장소를 플러그인으로 설치하고 `skills/`의 모든 스킬을 검색합니다. VS Code 안의 Copilot을 쓴다면 설정과 호출 방식이 다르므로 [copilot-setup.md](copilot-setup.md)를 대신 보세요.

## 설치

**이 저장소의 마켓플레이스에서** — 먼저 등록한 뒤 거기서 설치합니다. `addy-agent-skills`는 이 저장소가 선언한 마켓플레이스 이름이지 GitHub 전체 레지스트리가 아니며, 이 이름은 `marketplace add`를 한 뒤에야 해석됩니다.

```bash
copilot plugin marketplace add addyosmani/agent-skills
copilot plugin install agent-skills@addy-agent-skills
```

**저장소에서 직접**, 마켓플레이스를 등록하지 않고 설치합니다.

```bash
copilot plugin install addyosmani/agent-skills
```

**로컬 클론에서**, 세션 범위의 개발용 설치입니다.

```bash
git clone https://github.com/addyosmani/agent-skills.git
copilot --plugin-dir /path/to/agent-skills
```

`--plugin-dir`은 해당 세션에서만 플러그인을 불러오며 영구적으로 설치하지 않습니다. 스킬을 수정하는 동안 사용하세요.

## 확인

```bash
copilot plugin list   # agent-skills@addy-agent-skills
copilot skill list    # the plugin's skills, alongside the built-in ones
```

대화형 세션에서는 `/skills list`로 같은 목록을 볼 수 있습니다.

## 얻을 수 있는 것과 없는 것

루트의 `plugin.json`은 Copilot CLI가 읽는 매니페스트입니다. Claude Code용인 `.claude-plugin/plugin.json`보다 우선합니다. 이 파일의 `$schema` 줄은 [Agent Plugins 1.0.0](https://agent-plugins.org) 매니페스트임을 선언하며, 이로 인해 CLI가 Agent Plugins 모드로 전환됩니다. 매니페스트에는 구성 요소 경로가 지정되어 있지 않으므로 기본값으로 대체됩니다.

- **스킬: 사용 가능.** 명시적인 경로가 없으면 CLI는 관례상의 `skills/` 디렉터리를 쓰고, 스킬이 거기서 검색됩니다.
- **수명 주기 명령: 사용 불가.** Agent Plugins 모드에서 CLI는 `com.github.copilot/commands/`에서만 명령을 읽는데 이 저장소에는 그 디렉터리가 없으므로, `/spec`, `/plan`, `/build`, `/test`, `/review`, `/ship`을 등록하는 것이 없습니다. 이 파일들은 `.claude/commands/`에 있으며 Claude Code 명령입니다.

매니페스트 우선순위와 구성 요소별 기본 경로는 [CLI 플러그인 레퍼런스](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-plugin-reference)와 [플러그인 만들기](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/plugins-creating)를 참고하세요.

## 사용법

원하는 스킬의 이름을 말하거나, 작업을 설명하고 에이전트가 알맞은 스킬로 연결하게 하세요.

> Use the spec-driven-development skill to write a spec for [the feature].

> Use the test-driven-development skill: write a failing test for this bug first, then fix it.

> Use the code-review-and-quality skill to review my staged changes.

## 문제 해결

| 증상 | 확인할 것 |
|---------|---------------|
| `plugin install`이 `agent-skills@addy-agent-skills`를 해석하지 못함 | 먼저 `copilot plugin marketplace add addyosmani/agent-skills`를 실행하세요. 이 이름은 마켓플레이스가 등록된 뒤에야 해석됩니다. 또는 저장소에서 직접 설치하세요. |
| 플러그인은 설치됐는데 스킬이 없음 | `copilot plugin list`로 플러그인을 확인한 다음 `copilot skill list`(세션에서는 `/skills list`)로 무엇이 검색됐는지 보세요. 목록이 비어 있다면 루트 `plugin.json`을 [1.0.0 스키마](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json)와 대조해 보세요. Agent Plugins 모드에서는 스키마 오류가 하나라도 있으면(예: `author`가 객체가 아니라 문자열) 치명적이며 CLI가 스킬을 하나도 불러오지 않습니다. |
| `/spec`, `/build` 등이 없다고 나옴 | 설치가 잘못된 것이 아니라 예상된 동작입니다. 루트 매니페스트는 명령을 등록하지 않습니다. 대신 스킬 이름으로 요청하세요. |
| 로컬에서 스킬을 바꿨는데 CLI가 이전 사본을 보여 줌 | 새 세션을 시작하거나, 클론을 가리키는 `--plugin-dir`로 실행하세요. |
