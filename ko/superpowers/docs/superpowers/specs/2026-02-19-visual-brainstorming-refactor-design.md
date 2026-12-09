# 시각적 브레인스토밍 리팩터링: 브라우저는 표시, 터미널은 명령

**날짜:** 2026-02-19
**상태:** 승인됨
**범위:** `lib/brainstorm-server/`, `skills/brainstorming/visual-companion.md`, `tests/brainstorm-server/`

## 문제

시각적 브레인스토밍 중에 Claude는 `wait-for-feedback.sh`를 백그라운드 작업으로 실행하고 `TaskOutput(block=true, timeout=600s)`에서 대기합니다. 이 때문에 TUI가 완전히 점유되어, 시각적 브레인스토밍이 진행되는 동안 사용자는 Claude에게 입력할 수 없습니다. 브라우저가 유일한 입력 채널이 됩니다.

Claude Code의 실행 모델은 턴 기반입니다. Claude가 한 턴 안에서 두 채널을 동시에 듣는 방법은 없습니다. 블로킹 `TaskOutput` 패턴은 잘못된 기본 요소였습니다. 플랫폼이 지원하지 않는 이벤트 기반 동작을 흉내 낸 것이기 때문입니다.

## 설계

### 핵심 모델

**브라우저 = 인터랙티브 디스플레이.** 목업을 보여 주고 사용자가 클릭해 옵션을 선택하게 합니다. 선택은 서버 쪽에 기록됩니다.

**터미널 = 대화 채널.** 항상 막힘이 없고 항상 사용할 수 있습니다. 사용자는 여기서 Claude와 대화합니다.

### 루프

1. Claude가 세션 디렉터리에 HTML 파일을 씁니다
2. 서버가 chokidar로 이를 감지하고 브라우저에 WebSocket 리로드를 푸시합니다(변경 없음)
3. Claude가 턴을 끝내고, 사용자에게 브라우저를 확인한 뒤 터미널에서 응답하라고 안내합니다
4. 사용자는 브라우저를 보고, 필요하면 클릭해 옵션을 선택한 뒤 터미널에 피드백을 입력합니다
5. 다음 턴에 Claude는 `$SCREEN_DIR/.events`에서 브라우저 상호작용 스트림(클릭, 선택)을 읽고 터미널 텍스트와 합칩니다
6. 반복하거나 다음 단계로 넘어갑니다

백그라운드 작업도, `TaskOutput` 블로킹도, 폴링 스크립트도 없습니다.

### 핵심 삭제: `wait-for-feedback.sh`

완전히 삭제합니다. 이 스크립트의 목적은 "서버가 이벤트를 stdout에 기록한다"와 "Claude가 그 이벤트를 받아야 한다" 사이를 잇는 것이었습니다. 이제 `.events` 파일이 그 역할을 대신합니다. 서버가 사용자 상호작용 이벤트를 직접 쓰고, Claude는 플랫폼이 제공하는 파일 읽기 수단으로 이를 읽습니다.

### 핵심 추가: `.events` 파일(화면별 이벤트 스트림)

서버는 모든 사용자 상호작용 이벤트를 한 줄에 JSON 객체 하나씩 `$SCREEN_DIR/.events`에 씁니다. 이로써 Claude는 최종 선택뿐 아니라 사용자의 탐색 경로(A를 클릭하고, B를 클릭하고, C로 결정)까지 현재 화면의 전체 상호작용 스트림을 얻습니다.

사용자가 옵션을 탐색한 뒤의 파일 내용 예시는 다음과 같습니다.

```jsonl
{"type":"click","choice":"a","text":"Option A - Preset-First Wizard","timestamp":1706000101}
{"type":"click","choice":"c","text":"Option C - Manual Config","timestamp":1706000108}
{"type":"click","choice":"b","text":"Option B - Hybrid Approach","timestamp":1706000115}
```

- 한 화면 안에서는 추가만 가능합니다(append-only). 사용자 이벤트마다 새 줄로 덧붙입니다.
- chokidar가 새 HTML 파일(새 화면 푸시)을 감지하면 파일을 지워(삭제해) 이전 이벤트가 넘어오지 않게 합니다.
- Claude가 읽을 때 파일이 없으면 브라우저 상호작용이 없었던 것이므로, Claude는 터미널 텍스트만 사용합니다.
- 파일에는 사용자 이벤트(`click` 등)만 담고, 서버 수명 주기 이벤트(`server-started`, `screen-added`)는 담지 않습니다. 이렇게 하면 파일이 작고 초점이 분명하게 유지됩니다.
- Claude는 전체 스트림을 읽고 사용자의 탐색 패턴을 파악할 수도 있고, 마지막 `choice` 이벤트만 보고 최종 선택을 알 수도 있습니다.

## 파일별 변경 사항

### `index.js`(서버)

**A. 사용자 이벤트를 `.events` 파일에 쓴다.**

WebSocket `message` 핸들러에서 이벤트를 stdout에 기록한 뒤, `fs.appendFileSync`로 이벤트를 JSON 한 줄로 `$SCREEN_DIR/.events`에 덧붙입니다. 서버 수명 주기 이벤트는 쓰지 않고, 사용자 상호작용 이벤트(`source: 'user-event'`인 것)만 씁니다.

**B. 새 화면이 나오면 `.events`를 지운다.**

chokidar의 `add` 핸들러(새 `.html` 파일 감지)에서 `$SCREEN_DIR/.events`가 있으면 삭제합니다. 이것이 "새 화면"을 가리키는 확실한 신호이며, 새로고침할 때마다 발생하는 GET `/`에서 지우는 방식보다 낫습니다.

**C. `wrapInFrame`의 콘텐츠 주입 방식을 교체한다.**

현재 정규식은 제거될 `<div class="feedback-footer">`를 기준으로 삼습니다. 이를 주석 자리표시자로 바꿉니다. `#claude-content` 안의 기존 기본 콘텐츠(`<h2>Visual Brainstorming</h2>`과 부제 문단)를 지우고 `<!-- CONTENT -->` 표시 하나로 대체합니다. 콘텐츠 주입은 `frameTemplate.replace('<!-- CONTENT -->', content)`가 됩니다. 더 단순하고, 템플릿 서식이 바뀌어도 깨지지 않습니다.

### `frame-template.html`(UI 프레임)

**제거:**
- `feedback-footer` div(텍스트 영역, 보내기 버튼, 레이블, `.feedback-row`)
- 관련 CSS(`.feedback-footer`, `.feedback-footer label`, `.feedback-row`, 그 안의 텍스트 영역과 버튼 스타일)

**추가:**
- `#claude-content` 안에 기본 텍스트를 대신하는 `<!-- CONTENT -->` 자리표시자
- 푸터가 있던 자리에 두 가지 상태를 가진 선택 표시줄
  - 기본: "위에서 옵션을 클릭한 뒤 터미널로 돌아오세요"
  - 선택 후: "옵션 B 선택됨 — 터미널로 돌아가 계속하세요"
- 표시줄용 CSS(눈에 띄지 않게, 기존 헤더와 비슷한 시각적 무게)

**그대로 유지:**
- "Brainstorm Companion" 제목과 연결 상태가 있는 헤더 표시줄
- `.main` 래퍼와 `#claude-content` 컨테이너
- 모든 컴포넌트 CSS(`.options`, `.cards`, `.mockup`, `.split`, `.pros-cons`, 자리표시자, 목업 요소)
- 다크/라이트 테마 변수와 미디어 쿼리

### `helper.js`(클라이언트 측 스크립트)

**제거:**
- `sendToClaude()` 함수와 "Sent to Claude" 페이지 전환
- `window.send()` 함수(제거되는 보내기 버튼에 묶여 있었음)
- 폼 제출 핸들러 — 피드백 텍스트 영역이 없으면 쓸모가 없고 로그만 지저분해짐
- 입력 변경 핸들러 — 같은 이유
- `pageshow` 이벤트 리스너(텍스트 영역 내용 유지 문제를 고치려고 추가했는데, 이제 텍스트 영역이 없음)

**유지:**
- WebSocket 연결, 재연결 로직, 이벤트 큐
- 리로드 핸들러(서버가 푸시하면 `window.location.reload()`)
- 선택 강조용 `window.toggleSelect()`
- `window.selectedChoice` 추적
- `window.brainstorm.send()`와 `window.brainstorm.choice()` — 제거되는 `window.send()`와는 별개입니다. 이 둘은 WebSocket으로 서버에 기록하는 `sendEvent`를 호출합니다. 맞춤형 전체 문서 페이지에 유용합니다.

**좁히기:**
- 클릭 핸들러: 모든 버튼/링크가 아니라 `[data-choice]` 클릭만 캡처합니다. 넓게 캡처한 것은 브라우저가 피드백 채널이었을 때 필요했고, 지금은 선택 추적용일 뿐입니다.

**추가:**
- `data-choice`를 클릭하면 선택 표시줄 텍스트를 갱신해 어느 옵션이 선택되었는지 보여 줍니다.

**`window.brainstorm` API에서 제거:**
- `brainstorm.sendToClaude` — 더는 존재하지 않음

### `visual-companion.md`(스킬 지침)

**"The Loop" 섹션을 다시 써서** 위에서 설명한 논블로킹 흐름으로 바꿉니다. 다음에 대한 언급을 모두 제거합니다.
- `wait-for-feedback.sh`
- `TaskOutput` 블로킹
- 타임아웃/재시도 로직(600초 타임아웃, 30분 상한)
- `send-to-claude` JSON을 설명하는 "User Feedback Format" 섹션

**대신 다음을 넣습니다.**
- 새 루프(HTML 쓰기 → 턴 종료 → 사용자가 터미널에서 응답 → `.events` 읽기 → 반복)
- `.events` 파일 형식 문서
- 터미널 메시지가 주된 피드백이고, `.events`는 추가 맥락을 위해 브라우저 상호작용 전체 스트림을 제공한다는 안내

**유지:**
- 서버 시작/종료 지침
- 콘텐츠 조각(fragment)과 전체 문서에 대한 안내
- CSS 클래스 참조와 사용 가능한 컴포넌트
- 디자인 팁(질문에 맞게 충실도 조절, 화면당 옵션 2~4개 등)

### `wait-for-feedback.sh`

**완전히 삭제합니다.**

### `tests/brainstorm-server/server.test.js`

업데이트가 필요한 테스트:
- 조각(fragment) 응답에 `feedback-footer`가 있는지 검사하는 테스트 — 선택 표시줄 또는 `<!-- CONTENT -->` 치환을 검사하도록 갱신
- `helper.js`에 `send`가 있는지 검사하는 테스트 — 좁아진 API에 맞게 갱신
- `sendToClaude`의 CSS 변수 사용을 검사하는 테스트 — 제거(함수가 더는 없음)

## 플랫폼 호환성

서버 코드(`index.js`, `helper.js`, `frame-template.html`)는 완전히 플랫폼 중립적입니다. 순수 Node.js와 브라우저 JavaScript이며 Claude Code 전용 참조가 없습니다. 백그라운드 터미널 상호작용을 통해 Codex에서도 동작함이 이미 입증되었습니다.

스킬 지침(`visual-companion.md`)이 플랫폼 적응 계층입니다. 각 플랫폼의 Claude는 자기 도구로 서버를 시작하고 `.events`를 읽습니다. 논블로킹 모델은 특정 플랫폼의 블로킹 기본 요소에 의존하지 않으므로 여러 플랫폼에서 자연스럽게 동작합니다.

## 이것으로 가능해지는 것

- 시각적 브레인스토밍 중에도 **TUI가 항상 응답함**
- **혼합 입력** — 브라우저에서 클릭하고 터미널에 입력하면 자연스럽게 합쳐짐
- **우아한 성능 저하** — 브라우저가 꺼져 있거나 사용자가 열지 않아도 터미널은 동작함
- **더 단순한 아키텍처** — 백그라운드 작업, 폴링 스크립트, 타임아웃 관리가 없음
- **플랫폼 간 호환** — 같은 서버 코드가 Claude Code, Codex, 앞으로 나올 어떤 플랫폼에서도 동작함

## 포기하는 것

- **브라우저만으로 끝나는 피드백 흐름** — 계속하려면 사용자가 터미널로 돌아와야 합니다. 선택 표시줄이 안내하지만, 예전의 "보내기 클릭 후 대기" 흐름보다 한 단계가 늘어납니다.
- **브라우저에서의 인라인 텍스트 피드백** — 텍스트 영역이 사라집니다. 모든 텍스트 피드백은 터미널을 거칩니다. 의도한 것입니다. 프레임 안의 작은 텍스트 영역보다 터미널이 더 나은 텍스트 입력 채널입니다.
- **브라우저에서 보내기를 누르는 즉시 응답** — 예전 시스템은 사용자가 보내기를 누르는 순간 Claude가 응답했습니다. 이제는 사용자가 터미널로 옮겨 가는 동안 간격이 생깁니다. 실제로는 몇 초이고, 사용자는 터미널 메시지에 맥락을 덧붙일 수 있습니다.
