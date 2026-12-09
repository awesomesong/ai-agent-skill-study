# 시각 동반자 가이드

목업, 다이어그램, 선택지를 보여 주는 브라우저 기반 시각적 브레인스토밍 동반자입니다.

## 사용 시점

세션 단위가 아니라 질문 단위로 판단합니다. 기준은 **사용자가 읽는 것보다 보는 것으로 더 잘 이해할까?** 입니다.

내용 자체가 시각적이면 **브라우저**를 사용합니다.

- **UI 목업** — 와이어프레임, 레이아웃, 내비게이션 구조, 컴포넌트 디자인
- **아키텍처 다이어그램** — 시스템 구성 요소, 데이터 흐름, 관계도
- **나란히 놓고 시각적으로 비교** — 레이아웃 둘, 색상 구성 둘, 디자인 방향 둘의 비교
- **디자인 다듬기** — 느낌과 분위기, 간격, 시각적 위계에 관한 질문
- **공간적 관계** — 다이어그램으로 그린 상태 기계, 흐름도, 엔티티 관계

내용이 텍스트나 표라면 **터미널**을 사용합니다.

- **요구 사항과 범위 질문** — "X가 무슨 뜻인가?", "어떤 기능이 범위에 들어가는가?"
- **개념적인 A/B/C 선택** — 말로 설명된 접근법 중에서 고르기
- **트레이드오프 목록** — 장단점, 비교표
- **기술적 결정** — API 설계, 데이터 모델링, 아키텍처 접근법 선택
- **확인 질문** — 답이 시각적 선호가 아니라 말인 모든 경우

UI 주제에 *관한* 질문이 곧 시각적 질문은 아닙니다. "어떤 종류의 마법사 화면을 원하나요?"는 개념적 질문이므로 터미널을 씁니다. "이 마법사 레이아웃 중 어느 쪽이 맞는 것 같나요?"는 시각적 질문이므로 브라우저를 씁니다.

## 작동 방식

서버는 디렉터리의 HTML 파일을 감시하다가 가장 최근 파일을 브라우저에 제공합니다. 여러분이 `screen_dir`에 HTML 내용을 쓰면 사용자는 브라우저에서 그것을 보고 클릭해서 선택지를 고를 수 있습니다. 선택 내용은 `state_dir/events`에 기록되며 다음 차례에 읽습니다.

**콘텐츠 조각과 전체 문서:** HTML 파일이 `<!DOCTYPE` 또는 `<html`로 시작하면 서버가 (도우미 스크립트만 주입하고) 그대로 제공합니다. 그렇지 않으면 서버가 내용을 자동으로 프레임 템플릿으로 감싸서 헤더, CSS 테마, 연결 상태, 모든 상호작용 기반 요소를 붙여 줍니다. **기본적으로 콘텐츠 조각을 쓰세요.** 페이지를 완전히 제어해야 할 때만 전체 문서를 씁니다.

## 세션 시작

```bash
# Start AFTER the user approves the companion. --open auto-opens their browser on
# the first screen; --project-dir persists mockups and enables same-port restart.
bash scripts/start-server.sh --project-dir /path/to/project --open

# Returns: {"type":"server-started","port":52341,
#           "url":"http://localhost:52341/?key=ab12…",
#           "screen_dir":"/path/to/project/.superpowers/brainstorm/12345-1706000000/content",
#           "state_dir":"/path/to/project/.superpowers/brainstorm/12345-1706000000/state"}
```

응답에서 `screen_dir`과 `state_dir`을 저장합니다. `--open`을 쓰면 첫 화면을 내보낼 때 브라우저가 스스로 열리므로 사용자에게 열어 달라고 요청할 필요는 없습니다. 다만 (헤드리스/원격 환경은 자동으로 열리지 않으므로) 대비책으로 URL도 함께 알려 주세요.

**URL에는 세션 키(`?key=…`)가 들어 있습니다.** 서버는 키가 없는 요청을 모두 거부하므로, 항상 `url` 필드의 **전체** URL을 사용자에게 전달하세요. 쿼리 문자열을 지우거나 `http://host:port`만 건네서는 안 됩니다. 이 키는 HTTP와 WebSocket 접근을 막아, 우연히 열린 브라우저 탭이나 네트워크의 다른 기기가 화면을 읽거나 이벤트를 주입하지 못하게 합니다. 처음 로드한 뒤에는 브라우저가 쿠키로 키를 기억하므로 새로 고침과 `/files/*` 자산은 키를 반복하지 않아도 동작합니다.

**접속 정보 찾기:** 서버는 시작 JSON을 `$STATE_DIR/server-info`에 씁니다. 서버를 백그라운드로 띄우고 표준 출력을 캡처하지 않았다면 이 파일을 읽어 URL과 포트를 얻으세요. `--project-dir`을 썼다면 `<project>/.superpowers/brainstorm/`에서 세션 디렉터리를 확인합니다.

**참고:** 프로젝트 루트를 `--project-dir`로 넘기면 목업이 `.superpowers/brainstorm/`에 남아 서버를 재시작해도 유지됩니다. 넘기지 않으면 파일이 `/tmp`로 가서 정리됩니다. `.superpowers/`가 `.gitignore`에 없다면 추가하라고 사용자에게 알려 주세요.

**플랫폼별 서버 실행:**

**Claude Code:**
```bash
# Default mode works — the script backgrounds the server itself.
bash scripts/start-server.sh --project-dir /path/to/project --open
```

Windows에서는 스크립트가 이를 자동 감지해 포그라운드 모드로 전환합니다(도구 호출이 막힙니다). Bash 도구 호출에 `run_in_background: true`를 써서 서버가 대화 턴을 넘어 살아 있게 한 다음, 다음 턴에 `$STATE_DIR/server-info`를 읽어 URL과 포트를 얻으세요.

**Codex:**
```bash
# Codex reaps background processes. The script auto-detects CODEX_CI and
# switches to foreground mode. Run it normally — no extra flags needed.
bash scripts/start-server.sh --project-dir /path/to/project --open
```

**Gemini CLI:**
```bash
# Use --foreground and set is_background: true on your shell tool call
# so the process survives across turns
bash scripts/start-server.sh --project-dir /path/to/project --open --foreground
```

**Copilot CLI:**
```bash
# Start it with Copilot CLI's non-blocking/background shell mechanism so the
# server survives across turns. Keep --foreground so the harness, not the
# script, owns backgrounding. The launcher is a .sh, so invoke it via bash
# (on Windows, call Git Bash's bash.exe from the PowerShell tool).
bash scripts/start-server.sh --project-dir /path/to/project --open --foreground
```

**그 밖의 환경:** 서버가 대화 턴을 넘어 백그라운드에서 계속 실행되어야 합니다. 환경이 분리된 프로세스를 정리해 버린다면 `--foreground`를 쓰고 해당 플랫폼의 백그라운드 실행 방식으로 명령을 띄우세요.

브라우저에서 URL에 접근할 수 없다면(원격/컨테이너 환경에서 흔합니다) 루프백이 아닌 호스트에 바인딩하세요.

```bash
bash scripts/start-server.sh \
  --project-dir /path/to/project \
  --host 0.0.0.0 \
  --url-host localhost
```

`--url-host`로 반환되는 URL JSON에 출력될 호스트 이름을 정할 수 있습니다.

## 반복 루프

1. **서버가 살아 있는지 확인**한 뒤 `screen_dir`의 새 파일에 **HTML을 씁니다**.
   - **필수: URL을 언급하거나 화면을 내보내기 전에 서버가 살아 있는지 확인합니다.** `$STATE_DIR/server-info`가 있고 `$STATE_DIR/server-stopped`는 없는지 확인하세요. 서버가 꺼졌다면 **같은 `--project-dir`**로 `start-server.sh`를 실행해 재시작합니다. 같은 포트를 다시 쓰므로 사용자가 열어 둔 탭이 알아서 다시 연결되고(서버가 꺼진 동안은 "일시 중지" 오버레이가 표시됩니다), 새 URL을 보낼 필요가 없습니다. 서버는 4시간 동안 유휴 상태면 자동 종료됩니다(`--idle-timeout-minutes`로 조정 가능).
   - `platform.html`, `visual-style.html`, `layout.html`처럼 의미 있는 파일 이름을 씁니다.
   - **파일 이름을 재사용하지 마세요.** 화면마다 새 파일을 씁니다.
   - 파일 생성 도구를 쓰세요. **cat/heredoc은 쓰지 마세요**(터미널에 잡음이 쌓입니다).
   - 서버는 가장 최근 파일을 자동으로 제공합니다.

2. **사용자에게 무엇이 보일지 알려 주고 차례를 마칩니다.**
   - URL을 다시 알려 줍니다(처음만이 아니라 매 단계마다).
   - 화면 내용을 짧게 글로 요약합니다(예: "홈페이지 레이아웃 3가지를 보여 드리고 있습니다").
   - 터미널에서 답해 달라고 요청합니다. "살펴보시고 의견을 알려 주세요. 원하시면 클릭해서 선택지를 고르셔도 됩니다."

3. **다음 차례에** 사용자가 터미널에서 답한 뒤:
   - `$STATE_DIR/events`가 있으면 읽습니다. 브라우저에서의 상호작용(클릭, 선택)이 JSON 줄로 담겨 있습니다.
   - 사용자의 터미널 텍스트와 합쳐 전체 그림을 파악합니다.
   - 터미널 메시지가 주된 피드백이고, `state_dir/events`는 구조화된 상호작용 데이터를 제공합니다.

4. **다듬거나 다음 단계로 진행합니다.** 피드백으로 현재 화면이 바뀌어야 하면 새 파일(예: `layout-v2.html`)을 씁니다. 현재 단계가 확정된 뒤에만 다음 질문으로 넘어갑니다.

5. **터미널로 돌아갈 때는 화면을 비웁니다.** 다음 단계에 브라우저가 필요 없으면(예: 확인 질문, 트레이드오프 논의) 대기 화면을 내보내 낡은 내용을 지웁니다.

   ```html
   <!-- filename: waiting.html (or waiting-2.html, etc.) -->
   <div style="display:flex;align-items:center;justify-content:center;min-height:60vh">
     <p class="subtitle">Continuing in terminal...</p>
   </div>
   ```

   이렇게 하면 대화가 이미 넘어갔는데도 사용자가 결론 난 선택지를 계속 바라보는 일을 막을 수 있습니다. 다음 시각적 질문이 나오면 평소처럼 새 콘텐츠 파일을 내보냅니다.

6. 끝날 때까지 반복합니다.

## 콘텐츠 조각 쓰기

페이지 안에 들어갈 내용만 씁니다. 서버가 프레임 템플릿(헤더, 테마 CSS, 연결 상태, 모든 상호작용 기반 요소)으로 자동으로 감싸 줍니다.

**최소 예시:**

```html
<h2>Which layout works better?</h2>
<p class="subtitle">Consider readability and visual hierarchy</p>

<div class="options">
  <div class="option" data-choice="a" onclick="toggleSelect(this)">
    <div class="letter">A</div>
    <div class="content">
      <h3>Single Column</h3>
      <p>Clean, focused reading experience</p>
    </div>
  </div>
  <div class="option" data-choice="b" onclick="toggleSelect(this)">
    <div class="letter">B</div>
    <div class="content">
      <h3>Two Column</h3>
      <p>Sidebar navigation with main content</p>
    </div>
  </div>
</div>
```

이게 전부입니다. `<html>`도, CSS도, `<script>` 태그도 필요 없습니다. 서버가 모두 제공합니다.

## 사용할 수 있는 CSS 클래스

프레임 템플릿은 콘텐츠에 쓸 수 있는 다음 CSS 클래스를 제공합니다.

### 옵션 (A/B/C 선택)

```html
<div class="options">
  <div class="option" data-choice="a" onclick="toggleSelect(this)">
    <div class="letter">A</div>
    <div class="content">
      <h3>Title</h3>
      <p>Description</p>
    </div>
  </div>
</div>
```

**다중 선택:** 컨테이너에 `data-multiselect`를 추가하면 사용자가 여러 옵션을 선택할 수 있습니다. 클릭할 때마다 해당 항목의 선택 스타일이 토글됩니다.

```html
<div class="options" data-multiselect>
  <!-- same option markup — users can select/deselect multiple -->
</div>
```

### 카드 (시각 디자인)

```html
<div class="cards">
  <div class="card" data-choice="design1" onclick="toggleSelect(this)">
    <div class="card-image"><!-- mockup content --></div>
    <div class="card-body">
      <h3>Name</h3>
      <p>Description</p>
    </div>
  </div>
</div>
```

### 목업 컨테이너

```html
<div class="mockup">
  <div class="mockup-header">Preview: Dashboard Layout</div>
  <div class="mockup-body"><!-- your mockup HTML --></div>
</div>
```

### 분할 보기 (나란히)

```html
<div class="split">
  <div class="mockup"><!-- left --></div>
  <div class="mockup"><!-- right --></div>
</div>
```

### 장단점

```html
<div class="pros-cons">
  <div class="pros"><h4>Pros</h4><ul><li>Benefit</li></ul></div>
  <div class="cons"><h4>Cons</h4><ul><li>Drawback</li></ul></div>
</div>
```

### 목 요소 (와이어프레임 구성 요소)

```html
<div class="mock-nav">Logo | Home | About | Contact</div>
<div style="display: flex;">
  <div class="mock-sidebar">Navigation</div>
  <div class="mock-content">Main content area</div>
</div>
<button class="mock-button">Action Button</button>
<input class="mock-input" placeholder="Input field">
<div class="placeholder">Placeholder area</div>
```

### 타이포그래피와 섹션

- `h2` — 페이지 제목
- `h3` — 섹션 제목
- `.subtitle` — 제목 아래의 보조 텍스트
- `.section` — 아래쪽 여백이 있는 콘텐츠 블록
- `.label` — 작은 대문자 레이블 텍스트

## 브라우저 이벤트 형식

사용자가 브라우저에서 옵션을 클릭하면 상호작용이 `$STATE_DIR/events`에 (한 줄에 JSON 객체 하나씩) 기록됩니다. 새 화면을 내보내면 이 파일은 자동으로 비워집니다.

```jsonl
{"type":"click","choice":"a","text":"Option A - Simple Layout","timestamp":1706000101}
{"type":"click","choice":"c","text":"Option C - Complex Grid","timestamp":1706000108}
{"type":"click","choice":"b","text":"Option B - Hybrid","timestamp":1706000115}
```

전체 이벤트 흐름은 사용자가 살펴본 경로를 보여 줍니다. 최종 선택에 이르기 전에 여러 옵션을 클릭했을 수도 있습니다. 마지막 `choice` 이벤트가 보통 최종 선택이지만, 클릭 패턴에는 망설임이나 선호가 드러날 수 있으니 물어볼 만합니다.

`$STATE_DIR/events`가 없으면 사용자가 브라우저에서 아무것도 하지 않은 것이므로 터미널 텍스트만 사용합니다.

## 디자인 팁

- **충실도는 질문에 맞춥니다.** 레이아웃에는 와이어프레임을, 다듬기 질문에는 완성도 높은 화면을 씁니다
- **페이지마다 질문을 설명합니다.** 그냥 "하나를 고르세요"가 아니라 "어느 레이아웃이 더 전문적으로 느껴지나요?"처럼 묻습니다
- **진행하기 전에 다듬습니다.** 피드백으로 현재 화면이 바뀌어야 하면 새 버전을 씁니다
- **화면당 옵션은 최대 2~4개**입니다
- **중요할 때는 실제 콘텐츠를 씁니다.** 사진 포트폴리오라면 실제 이미지(Unsplash)를 쓰세요. 자리표시 콘텐츠는 디자인 문제를 가립니다
- **목업은 단순하게 유지합니다.** 픽셀 단위 완성도가 아니라 레이아웃과 구조에 집중합니다

## 파일 이름 규칙

- `platform.html`, `visual-style.html`, `layout.html`처럼 의미 있는 이름을 씁니다
- 파일 이름을 재사용하지 않습니다. 화면마다 새 파일이어야 합니다
- 수정본에는 `layout-v2.html`, `layout-v3.html`처럼 버전 접미사를 붙입니다
- 서버는 수정 시각이 가장 최근인 파일을 제공합니다

## 정리

```bash
bash scripts/stop-server.sh $SESSION_DIR
```

세션이 `--project-dir`을 썼다면 목업 파일은 나중에 참고할 수 있도록 `.superpowers/brainstorm/`에 남습니다. `/tmp` 세션만 중지할 때 삭제됩니다.

## 참고

- 프레임 템플릿(CSS 참고): `scripts/frame-template.html`
- 도우미 스크립트(클라이언트 측): `scripts/helper.js`
