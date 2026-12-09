# 시각적 브레인스토밍 동반자 구현 계획

> **에이전트 작업자용:** 필수 하위 스킬: 이 계획을 작업 단위로 구현하려면 superpowers:executing-plans를 사용합니다.

**목표:** Claude에게 브레인스토밍 세션용 브라우저 기반 시각적 동반자를 제공합니다. 터미널 대화와 나란히 목업, 프로토타입, 상호작용형 선택지를 보여 줍니다.

**아키텍처:** Claude가 HTML을 임시 파일에 씁니다. 로컬 Node.js 서버가 그 파일을 감시하고, 자동으로 주입되는 헬퍼 라이브러리와 함께 제공합니다. 사용자 상호작용은 WebSocket을 거쳐 서버 stdout으로 전달되고, Claude는 백그라운드 작업 출력에서 이를 확인합니다.

**기술 스택:** Node.js, Express, ws (WebSocket), chokidar (파일 감시)

---

## 작업 1: 서버 기반 만들기

**파일:**
- 생성: `lib/brainstorm-server/index.js`
- 생성: `lib/brainstorm-server/package.json`

**1단계: package.json 만들기**

```json
{
  "name": "brainstorm-server",
  "version": "1.0.0",
  "description": "Visual brainstorming companion server for Claude Code",
  "main": "index.js",
  "dependencies": {
    "chokidar": "^3.5.3",
    "express": "^4.18.2",
    "ws": "^8.14.2"
  }
}
```

**2단계: 시작만 되는 최소 서버 만들기**

```javascript
const express = require('express');
const http = require('http');
const WebSocket = require('ws');
const chokidar = require('chokidar');
const fs = require('fs');
const path = require('path');

const PORT = process.env.BRAINSTORM_PORT || 3333;
const SCREEN_FILE = process.env.BRAINSTORM_SCREEN || '/tmp/brainstorm/screen.html';
const SCREEN_DIR = path.dirname(SCREEN_FILE);

// 화면 디렉터리가 있는지 확인
if (!fs.existsSync(SCREEN_DIR)) {
  fs.mkdirSync(SCREEN_DIR, { recursive: true });
}

// 화면 파일이 없으면 기본 화면 생성
if (!fs.existsSync(SCREEN_FILE)) {
  fs.writeFileSync(SCREEN_FILE, `<!DOCTYPE html>
<html>
<head>
  <title>Brainstorm Companion</title>
  <style>
    body { font-family: system-ui, sans-serif; padding: 2rem; max-width: 800px; margin: 0 auto; }
    h1 { color: #333; }
    p { color: #666; }
  </style>
</head>
<body>
  <h1>Brainstorm Companion</h1>
  <p>Waiting for Claude to push a screen...</p>
</body>
</html>`);
}

const app = express();
const server = http.createServer(app);
const wss = new WebSocket.Server({ server });

// 새로고침 알림을 보낼 수 있도록 연결된 브라우저를 추적
const clients = new Set();

wss.on('connection', (ws) => {
  clients.add(ws);
  ws.on('close', () => clients.delete(ws));

  ws.on('message', (data) => {
    // 사용자 상호작용 이벤트 - Claude가 볼 수 있도록 stdout에 기록
    const event = JSON.parse(data.toString());
    console.log(JSON.stringify({ type: 'user-event', ...event }));
  });
});

// helper.js를 주입해 현재 화면을 제공
app.get('/', (req, res) => {
  let html = fs.readFileSync(SCREEN_FILE, 'utf-8');

  // </body> 앞에 헬퍼 스크립트 주입
  const helperScript = fs.readFileSync(path.join(__dirname, 'helper.js'), 'utf-8');
  const injection = `<script>\n${helperScript}\n</script>`;

  if (html.includes('</body>')) {
    html = html.replace('</body>', `${injection}\n</body>`);
  } else {
    html += injection;
  }

  res.type('html').send(html);
});

// 화면 파일 변경 감시
chokidar.watch(SCREEN_FILE).on('change', () => {
  console.log(JSON.stringify({ type: 'screen-updated', file: SCREEN_FILE }));
  // 모든 브라우저에 새로고침 알림
  clients.forEach(ws => {
    if (ws.readyState === WebSocket.OPEN) {
      ws.send(JSON.stringify({ type: 'reload' }));
    }
  });
});

server.listen(PORT, '127.0.0.1', () => {
  console.log(JSON.stringify({ type: 'server-started', port: PORT, url: `http://localhost:${PORT}` }));
});
```

**3단계: npm install 실행**

실행: `cd lib/brainstorm-server && npm install`
예상 결과: 의존성 설치됨

**4단계: 서버가 시작되는지 테스트**

실행: `cd lib/brainstorm-server && timeout 3 node index.js || true`
예상 결과: `server-started`와 포트 정보가 담긴 JSON이 보임

**5단계: 커밋**

```bash
git add lib/brainstorm-server/
git commit -m "feat: add brainstorm server foundation"
```

---

## 작업 2: 헬퍼 라이브러리 만들기

**파일:**
- 생성: `lib/brainstorm-server/helper.js`

**1단계: 이벤트 자동 캡처가 있는 helper.js 만들기**

```javascript
(function() {
  const WS_URL = 'ws://' + window.location.host;
  let ws = null;
  let eventQueue = [];

  function connect() {
    ws = new WebSocket(WS_URL);

    ws.onopen = () => {
      // 대기 중이던 이벤트를 모두 전송
      eventQueue.forEach(e => ws.send(JSON.stringify(e)));
      eventQueue = [];
    };

    ws.onmessage = (msg) => {
      const data = JSON.parse(msg.data);
      if (data.type === 'reload') {
        window.location.reload();
      }
    };

    ws.onclose = () => {
      // 1초 후 재연결
      setTimeout(connect, 1000);
    };
  }

  function send(event) {
    event.timestamp = Date.now();
    if (ws && ws.readyState === WebSocket.OPEN) {
      ws.send(JSON.stringify(event));
    } else {
      eventQueue.push(event);
    }
  }

  // 상호작용 요소에 대한 클릭을 자동 캡처
  document.addEventListener('click', (e) => {
    const target = e.target.closest('button, a, [data-choice], [role="button"], input[type="submit"]');
    if (!target) return;

    // 일반 링크 이동은 캡처하지 않음
    if (target.tagName === 'A' && !target.dataset.choice) return;

    e.preventDefault();

    send({
      type: 'click',
      text: target.textContent.trim(),
      choice: target.dataset.choice || null,
      id: target.id || null,
      className: target.className || null
    });
  });

  // 폼 제출을 자동 캡처
  document.addEventListener('submit', (e) => {
    e.preventDefault();
    const form = e.target;
    const formData = new FormData(form);
    const data = {};
    formData.forEach((value, key) => { data[key] = value; });

    send({
      type: 'submit',
      formId: form.id || null,
      formName: form.name || null,
      data: data
    });
  });

  // 입력 변경을 자동 캡처(디바운스)
  let inputTimeout = null;
  document.addEventListener('input', (e) => {
    const target = e.target;
    if (!target.matches('input, textarea, select')) return;

    clearTimeout(inputTimeout);
    inputTimeout = setTimeout(() => {
      send({
        type: 'input',
        name: target.name || null,
        id: target.id || null,
        value: target.value,
        inputType: target.type || target.tagName.toLowerCase()
      });
    }, 500); // 500ms 디바운스
  });

  // 필요하면 명시적으로 쓸 수 있도록 노출
  window.brainstorm = {
    send: send,
    choice: (value, metadata = {}) => send({ type: 'choice', value, ...metadata })
  };

  connect();
})();
```

**2단계: helper.js 문법이 올바른지 확인**

실행: `node -c lib/brainstorm-server/helper.js`
예상 결과: 문법 오류 없음

**3단계: 커밋**

```bash
git add lib/brainstorm-server/helper.js
git commit -m "feat: add browser helper library for event capture"
```

---

## 작업 3: 서버 테스트 작성

**파일:**
- 생성: `tests/brainstorm-server/server.test.js`
- 생성: `tests/brainstorm-server/package.json`

**1단계: 테스트용 package.json 만들기**

```json
{
  "name": "brainstorm-server-tests",
  "version": "1.0.0",
  "scripts": {
    "test": "node server.test.js"
  }
}
```

**2단계: 서버 테스트 작성**

```javascript
const { spawn } = require('child_process');
const http = require('http');
const WebSocket = require('ws');
const fs = require('fs');
const path = require('path');
const assert = require('assert');

const SERVER_PATH = path.join(__dirname, '../../lib/brainstorm-server/index.js');
const TEST_PORT = 3334;
const TEST_SCREEN = '/tmp/brainstorm-test/screen.html';

// 테스트 디렉터리 정리
function cleanup() {
  if (fs.existsSync(path.dirname(TEST_SCREEN))) {
    fs.rmSync(path.dirname(TEST_SCREEN), { recursive: true });
  }
}

async function sleep(ms) {
  return new Promise(resolve => setTimeout(resolve, ms));
}

async function fetch(url) {
  return new Promise((resolve, reject) => {
    http.get(url, (res) => {
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => resolve({ status: res.statusCode, body: data }));
    }).on('error', reject);
  });
}

async function runTests() {
  cleanup();

  // 서버 시작
  const server = spawn('node', [SERVER_PATH], {
    env: { ...process.env, BRAINSTORM_PORT: TEST_PORT, BRAINSTORM_SCREEN: TEST_SCREEN }
  });

  let stdout = '';
  server.stdout.on('data', (data) => { stdout += data.toString(); });
  server.stderr.on('data', (data) => { console.error('Server stderr:', data.toString()); });

  await sleep(1000); // 서버가 시작될 때까지 대기

  try {
    // 테스트 1: 서버가 시작되고 JSON을 출력함
    console.log('Test 1: Server startup message');
    assert(stdout.includes('server-started'), 'Should output server-started');
    assert(stdout.includes(TEST_PORT.toString()), 'Should include port');
    console.log('  PASS');

    // 테스트 2: GET /가 헬퍼가 주입된 HTML을 반환함
    console.log('Test 2: Serves HTML with helper injected');
    const res = await fetch(`http://localhost:${TEST_PORT}/`);
    assert.strictEqual(res.status, 200);
    assert(res.body.includes('brainstorm'), 'Should include brainstorm content');
    assert(res.body.includes('WebSocket'), 'Should have helper.js injected');
    console.log('  PASS');

    // 테스트 3: WebSocket 연결과 이벤트 중계
    console.log('Test 3: WebSocket relays events to stdout');
    stdout = ''; // stdout 캡처 초기화
    const ws = new WebSocket(`ws://localhost:${TEST_PORT}`);
    await new Promise(resolve => ws.on('open', resolve));

    ws.send(JSON.stringify({ type: 'click', text: 'Test Button' }));
    await sleep(100);

    assert(stdout.includes('user-event'), 'Should relay user events');
    assert(stdout.includes('Test Button'), 'Should include event data');
    ws.close();
    console.log('  PASS');

    // 테스트 4: 파일 변경이 새로고침 알림을 일으킴
    console.log('Test 4: File change notifies browsers');
    const ws2 = new WebSocket(`ws://localhost:${TEST_PORT}`);
    await new Promise(resolve => ws2.on('open', resolve));

    let gotReload = false;
    ws2.on('message', (data) => {
      const msg = JSON.parse(data.toString());
      if (msg.type === 'reload') gotReload = true;
    });

    // 화면 파일 수정
    fs.writeFileSync(TEST_SCREEN, '<html><body>Updated</body></html>');
    await sleep(500);

    assert(gotReload, 'Should send reload message on file change');
    ws2.close();
    console.log('  PASS');

    console.log('\nAll tests passed!');

  } finally {
    server.kill();
    cleanup();
  }
}

runTests().catch(err => {
  console.error('Test failed:', err);
  process.exit(1);
});
```

**3단계: 테스트 실행**

실행: `cd tests/brainstorm-server && npm install ws && node server.test.js`
예상 결과: 모든 테스트 통과

**4단계: 커밋**

```bash
git add tests/brainstorm-server/
git commit -m "test: add brainstorm server integration tests"
```

---

## 작업 4: 브레인스토밍 스킬에 시각적 동반자 추가

**파일:**
- 수정: `skills/brainstorming/SKILL.md`
- 생성: `skills/brainstorming/visual-companion.md` (보조 문서)

**1단계: 보조 문서 만들기**

`skills/brainstorming/visual-companion.md`를 만듭니다.

```markdown
# Visual Companion Reference

## Starting the Server

Run as a background job:

```bash
node ${PLUGIN_ROOT}/lib/brainstorm-server/index.js
```

Tell the user: "I've started a visual companion at http://localhost:3333 - open it in a browser."

## Pushing Screens

Write HTML to `/tmp/brainstorm/screen.html`. The server watches this file and auto-refreshes the browser.

## Reading User Responses

Check the background task output for JSON events:

```json
{"type":"user-event","type":"click","text":"Option A","choice":"optionA","timestamp":1234567890}
{"type":"user-event","type":"submit","data":{"notes":"My feedback"},"timestamp":1234567891}
```

Event types:
- **click**: User clicked button or `data-choice` element
- **submit**: User submitted form (includes all form data)
- **input**: User typed in field (debounced 500ms)

## HTML Patterns

### Choice Cards

```html
<div class="options">
  <button data-choice="optionA">
    <h3>Option A</h3>
    <p>Description</p>
  </button>
  <button data-choice="optionB">
    <h3>Option B</h3>
    <p>Description</p>
  </button>
</div>
```

### Interactive Mockup

```html
<div class="mockup">
  <header data-choice="header">App Header</header>
  <nav data-choice="nav">Navigation</nav>
  <main data-choice="main">Content</main>
</div>
```

### Form with Notes

```html
<form>
  <label>Priority: <input type="range" name="priority" min="1" max="5"></label>
  <textarea name="notes" placeholder="Additional thoughts..."></textarea>
  <button type="submit">Submit</button>
</form>
```

### Explicit JavaScript

```html
<button onclick="brainstorm.choice('custom', {extra: 'data'})">Custom</button>
```
```

**2단계: 브레인스토밍 스킬에 시각적 동반자 섹션 추가**

`skills/brainstorming/SKILL.md`의 "Key Principles" 뒤에 추가합니다.

```markdown

## Visual Companion (Optional)

When brainstorming involves visual elements - UI mockups, wireframes, interactive prototypes - use the browser-based visual companion.

**When to use:**
- Presenting UI/UX options that benefit from visual comparison
- Showing wireframes or layout options
- Gathering structured feedback (ratings, forms)
- Prototyping click interactions

**How it works:**
1. Start the server as a background job
2. Tell user to open http://localhost:3333
3. Write HTML to `/tmp/brainstorm/screen.html` (auto-refreshes)
4. Check background task output for user interactions

The terminal remains the primary conversation interface. The browser is a visual aid.

**Reference:** See `visual-companion.md` in this skill directory for HTML patterns and API details.
```

**3단계: 편집 내용 확인**

실행: `grep -A5 "Visual Companion" skills/brainstorming/SKILL.md`
예상 결과: 새 섹션이 보임

**4단계: 커밋**

```bash
git add skills/brainstorming/
git commit -m "feat: add visual companion to brainstorming skill"
```

---

## 작업 5: 플러그인 ignore에 서버 추가 (선택적 정리)

**파일:**
- `lib/brainstorm-server`의 node_modules 제외를 `.gitignore`에 넣어야 하는지 확인

**1단계: 현재 gitignore 확인**

실행: `cat .gitignore 2>/dev/null || echo "No .gitignore"`

**2단계: 필요하면 node_modules 추가**

아직 없다면 다음을 추가합니다.
```
lib/brainstorm-server/node_modules/
```

**3단계: 변경되었다면 커밋**

```bash
git add .gitignore
git commit -m "chore: ignore brainstorm-server node_modules"
```

---

## 요약

모든 작업을 마치면 다음이 갖춰집니다.

1. `lib/brainstorm-server/`의 **서버** - HTML 파일을 감시하고 이벤트를 중계하는 Node.js 서버
2. 자동으로 주입되는 **헬퍼 라이브러리** - 클릭, 폼, 입력을 캡처
3. `tests/brainstorm-server/`의 **테스트** - 서버 동작을 검증
4. 시각적 동반자 섹션과 `visual-companion.md` 참조 문서가 추가된 **브레인스토밍 스킬**

**사용 방법:**
1. 서버를 백그라운드 작업으로 시작: `node lib/brainstorm-server/index.js &`
2. 사용자에게 `http://localhost:3333`을 열라고 안내
3. `/tmp/brainstorm/screen.html`에 HTML 쓰기
4. 작업 출력에서 사용자 이벤트 확인
