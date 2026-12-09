# Antigravity CLI(agy)에서 agent-skills 사용하기

`agent-skills` 패키지는 Antigravity CLI(`agy`)에 네이티브 플러그인으로 설치할 수 있으며, 에이전트가 구조화된 워크플로와 페르소나를 쓸 수 있게 해 줍니다.

## 설정

### 옵션 1: 네이티브 플러그인 설치(권장)

Antigravity CLI에는 스킬과 에이전트를 등록하는 일급 [플러그인 시스템](https://www.agy.dev/docs/plugins/)이 있습니다. 이 저장소에는 예전 방식의 명령 TOML도 들어 있지만, 영향을 받는 `agy` 릴리스에서는 변환된 래퍼가 노출되지 않습니다. 자세한 내용은 [라이프사이클 워크플로와 명령 호환성](#lifecycle-workflows-and-command-compatibility)을 참고하세요.

**원격 저장소에서 설치합니다.**

```bash
agy plugin install https://github.com/addyosmani/agent-skills.git
```

**로컬 클론에서 설치합니다.**

1. 저장소를 클론합니다.
   ```bash
   git clone https://github.com/addyosmani/agent-skills.git
   ```
2. `agy`로 플러그인을 설치합니다.
   ```bash
   agy plugin install /path/to/agent-skills
   ```

이 과정에서 플러그인을 검증한 뒤 전역 Antigravity 설정 디렉터리(`~/.gemini/config/plugins/agent-skills/`)에 설치합니다.

> **참고:** 최신 agy 릴리스에서는 플러그인이 이전 버전에서 쓰던 `~/.gemini/antigravity-cli/plugins/` 경로가 아니라 `~/.gemini/config/plugins/`에 설치됩니다. 이전 경로에서 플러그인이 보이지 않으면 먼저 `~/.gemini/config/plugins/agent-skills/`를 확인하세요.

### 옵션 2: Gemini CLI에서 가져오기

예전 Gemini CLI 설치본에 `agent-skills`를 이미 설치했다면 바로 가져올 수 있습니다.
```bash
agy plugin import gemini
```

설치한 뒤에는 활성 플러그인을 확인합니다.
```bash
agy plugin list
```

---

## 라이프사이클 워크플로와 명령 호환성

Antigravity의 [마이그레이션 도구](https://www.agy.dev/docs/cli/gcli-migration/)는 `commands/*.toml`에 있는 예전 정의 10개를 "스킬로 변환됨"이라고 보고합니다. 영향을 받는 `agy` 1.1.x 릴리스에서는 검증은 성공하지만 변환된 래퍼가 슬래시 명령이나 스킬 목록에 나타나지 않습니다. 따라서 `agy plugin validate`가 성공해도 파일 형식이 올바르다는 사실만 확인될 뿐, `/build` 같은 짧은 래퍼를 쓸 수 있다는 뜻은 아닙니다. 이 문제는 [agent-skills #445](https://github.com/addyosmani/agent-skills/issues/445)와 업스트림 [antigravity-cli #788](https://github.com/google-antigravity/antigravity-cli/issues/788)에서 추적하고 있습니다.

이 가져오기 한계가 남아 있는 동안에는 네이티브 플러그인 스킬을 직접 호출하세요.

| 의도한 래퍼 | Antigravity 직접 호출 | 비고 |
|------------------|-------------------------------|-------|
| `/spec` | `/agent-skills:spec-driven-development` | 코드를 쓰기 전에 구조화된 명세를 작성합니다 |
| `/constraints` | `/agent-skills:constraint-driven-development` | 프로젝트의 품질 기준을 정의하고 강제합니다 |
| `/planning` | `/agent-skills:planning-and-task-breakdown` | Antigravity에 내장된 `/planning` 명령은 별개의 계획 모드 제어입니다 |
| `/build` | `/agent-skills:incremental-implementation` | `/agent-skills:test-driven-development`도 함께 호출하세요. 래퍼 전용 `/build auto` 오케스트레이션은 쓸 수 없습니다 |
| `/test` | `/agent-skills:test-driven-development` | 레드-그린-리팩터 워크플로를 실행합니다 |
| `/review` | `/agent-skills:code-review-and-quality` | 다섯 축 검토 워크플로를 실행합니다 |
| `/code-simplify` | `/agent-skills:code-simplification` | 동작을 바꾸지 않고 단순화합니다 |
| `/ship` | `/agent-skills:shipping-and-launch` | 래퍼의 자동 페르소나 분산 실행은 쓸 수 없으므로 전문 에이전트를 따로 호출하세요 |
| `/webperf` | `/agents`에서 `web-performance-auditor` 선택 | 이 워크플로는 스킬이 아니라 페르소나입니다 |
| `/a11y` | `/agent-skills:accessibility-engineering` | 인터페이스를 WCAG 2.2 AA 기준으로 점검하고 발견한 위반을 고칩니다 |

우회 방법으로 TOML 파일에 YAML 머리말을 추가하지 마세요. Gemini CLI는 병행 TOML 명령 형식을 엄격한 파서로 읽으며, `---` 머리말이 있으면 TOML이 유효하지 않게 되고 Antigravity의 변환 동작은 바뀌지 않습니다.

---

## 스킬과 탐색

Antigravity는 플러그인의 `skills/` 디렉터리 안에 있는 스킬을 자동으로 찾아냅니다.
* Antigravity는 사용자의 작업과 의도를 관련 스킬에 필요할 때 맞춰 줍니다.
* 작업이 어떤 스킬과 맞으면 에이전트가 그 스킬을 불러오고, 실행하기 전에 사용자에게 권한을 묻습니다.

---

## 검증

로컬 플러그인의 구조가 올바르고 모든 스킬이 들어 있는지 확인하려면 다음을 실행합니다.
```bash
agy plugin validate /path/to/agent-skills
```

그런 다음 새 세션을 시작해 `/agent-skills:`를 입력하면 네임스페이스가 붙은 스킬 목록을 볼 수 있습니다. 검증기가 명령이 변환되었다고 보고하는데도 `/build`가 `No matches`를 반환하면 위의 직접 호출 방식을 쓰세요. 다시 설치하거나 TOML에 `name` 필드를 추가해도 이 알려진 가져오기 한계는 해결되지 않습니다.

---

## 작동 방식

### 1. 필요할 때 스킬 활성화
Antigravity CLI는 설치된 플러그인의 `skills/` 디렉터리에 있는 `SKILL.md` 파일을 자동으로 찾아냅니다. 각 스킬 머리말의 트리거 설명을 바탕으로, 에이전트는 개발자의 의도와 맞는 워크플로를 그때그때 활성화합니다.

예를 들어 에이전트에게 다음과 같이 요청하면 아래처럼 동작합니다.
- **새 시스템 설계** &rarr; `spec-driven-development`를 제안하거나 활성화합니다.
- **기능 구현** &rarr; `incremental-implementation`과 `test-driven-development`를 활성화합니다.
- **버그 수정** &rarr; `debugging-and-error-recovery`를 활성화합니다.

### 2. 전문 에이전트 페르소나
플러그인은 `agents/` 디렉터리의 재사용 가능한 보조 에이전트 정의를 등록합니다.
- `code-reviewer.md`
- `security-auditor.md`
- `test-engineer.md`

세션 안에서 이 페르소나를 직접 호출하거나, 보조 에이전트로 작업을 위임할 때 쓸 수 있습니다.

---

## 설정과 사용자 지정

### 프로젝트별 강제 규칙(`AGENTS.md`)
스킬 준수를 엄격하게 강제하려면(예: 코드를 쓰기 전에 명세나 계획을 요구) 작업 공간 루트에 프로젝트 전용 `AGENTS.md`를 만드세요. 여기에 프로젝트의 관례, 테스트 명령, 필수 스킬 워크플로를 적습니다.

이 저장소 루트의 `AGENTS.md`와 `CLAUDE.md`는 Agent Skills 자체에 기여하는 에이전트를 위한 설정입니다. 이 파일들을 프로젝트나 전역 에이전트 설정에 복사하거나 링크하지 마세요. 재사용할 수 있는 자산은 `skills/`에 있는 스킬입니다. [저장소 범위 파일](../CONTRIBUTING.md#repo-scoped-files)을 참고하세요.

### 샌드박스 모드
스킬이나 스크립트를 제한된 터미널 권한으로 실행하려면(서드파티 검증 테스트를 돌릴 때 안전을 위해) 다음과 같이 CLI를 실행합니다.

```bash
agy --sandbox
```

---

## 사용 팁

1. **플러그인을 최신으로 유지하세요:** 다음 명령으로 CLI를 업데이트하거나 플러그인의 새 버전을 확인할 수 있습니다.
   ```bash
   agy update
   ```
2. **실행하기 전에 검토하세요:** 에이전트가 이 스킬로 복잡한 리팩터링 작업을 실행할 때는 `Ctrl+r`로 **Artifact Review** 화면에 들어가 커밋하기 전에 코드를 검토, 수정, 승인하세요.
3. **권한을 관리하세요:** `--dangerously-skip-permissions` 플래그는 수동 도구 승인 프롬프트를 건너뛰고 싶은 신뢰할 수 있는 로컬 프로젝트에서만 쓰세요.
