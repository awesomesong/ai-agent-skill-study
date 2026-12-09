# 의존성 없는 브레인스토밍 서버

브레인스토밍 컴패니언 서버가 번들로 포함한 node_modules(express, ws, chokidar — 추적되는 파일 714개)를 Node.js 내장 모듈만 쓰는 의존성 없는 단일 `server.js`로 교체합니다.

## 동기

node_modules를 git 저장소에 번들로 넣으면 공급망 위험이 생깁니다. 고정된 의존성은 보안 패치를 받지 못하고, 서드파티 코드 714개 파일이 감사 없이 커밋되며, 번들된 코드를 수정해도 평범한 커밋처럼 보입니다. 실제 위험은 낮지만(localhost 전용 개발 서버) 이를 없애는 일은 어렵지 않습니다.

## 아키텍처

`http`, `crypto`, `fs`, `path`만 사용하는 단일 `server.js` 파일(약 250~300줄)입니다. 이 파일은 두 가지 역할을 합니다.

- **직접 실행할 때**(`node server.js`): HTTP/WebSocket 서버를 시작합니다
- **require할 때**(`require('./server.js')`): 단위 테스트용으로 WebSocket 프로토콜 함수를 내보냅니다

### WebSocket 프로토콜

텍스트 프레임에 한해 RFC 6455를 구현합니다.

**핸드셰이크:** 클라이언트의 `Sec-WebSocket-Key`에 SHA-1과 RFC 6455 매직 GUID를 사용해 `Sec-WebSocket-Accept`를 계산합니다. 101 Switching Protocols를 반환합니다.

**프레임 디코딩(클라이언트 → 서버):** 마스킹된 세 가지 길이 인코딩을 처리합니다.
- 작음: 페이로드 126바이트 미만
- 중간: 126~65535바이트(16비트 확장)
- 큼: 65535바이트 초과(64비트 확장)

4바이트 마스크 키로 페이로드를 XOR 언마스킹합니다. `{ opcode, payload, bytesConsumed }`를 반환하고, 버퍼가 불완전하면 `null`을 반환합니다. 마스킹되지 않은 프레임은 거부합니다.

**프레임 인코딩(서버 → 클라이언트):** 같은 세 가지 길이 인코딩을 쓰는 마스킹 없는 프레임입니다.

**처리하는 opcode:** TEXT(0x01), CLOSE(0x08), PING(0x09), PONG(0x0A). 인식할 수 없는 opcode에는 상태 1003(Unsupported Data)의 close 프레임을 보냅니다.

**의도적으로 건너뛴 것:** 바이너리 프레임, 분할 메시지, 확장(permessage-deflate), 서브프로토콜. localhost 클라이언트 사이의 작은 JSON 텍스트 메시지에는 필요하지 않습니다. 확장과 서브프로토콜은 핸드셰이크에서 협상되므로, 알리지 않으면 활성화되지 않습니다.

**버퍼 누적:** 각 연결은 버퍼를 하나씩 유지합니다. `data`가 오면 버퍼에 덧붙이고, `decodeFrame`이 null을 반환하거나 버퍼가 빌 때까지 반복합니다.

### HTTP 서버

경로는 세 가지입니다.

1. **`GET /`** — 화면 디렉터리에서 mtime이 가장 최신인 `.html`을 제공합니다. 전체 문서와 조각을 구분해, 조각은 프레임 템플릿으로 감싸고 helper.js를 주입합니다. `text/html`을 반환합니다. `.html` 파일이 없으면 helper.js를 주입한 하드코딩된 대기 페이지("Waiting for Claude to push a screen...")를 제공합니다.
2. **`GET /files/*`** — 화면 디렉터리의 정적 파일을 제공하며, MIME 유형은 하드코딩된 확장자 맵(html, css, js, png, jpg, gif, svg, json)에서 찾습니다. 없으면 404를 반환합니다.
3. **그 밖의 모든 경로** — 404.

WebSocket 업그레이드는 요청 핸들러와 별개로 HTTP 서버의 `'upgrade'` 이벤트에서 처리합니다.

### 설정

환경 변수(모두 선택 사항):

- `BRAINSTORM_PORT` — 바인딩할 포트(기본값: 49152~65535 사이의 임의의 높은 포트)
- `BRAINSTORM_HOST` — 바인딩할 인터페이스(기본값: `127.0.0.1`)
- `BRAINSTORM_URL_HOST` — 시작 JSON의 URL에 쓸 호스트 이름(기본값: 호스트가 `127.0.0.1`이면 `localhost`, 아니면 호스트와 같음)
- `BRAINSTORM_DIR` — 화면 디렉터리 경로(기본값: `/tmp/brainstorm`)

### 시작 순서

1. `SCREEN_DIR`이 없으면 만듭니다(`mkdirSync` recursive)
2. `__dirname`에서 프레임 템플릿과 helper.js를 불러옵니다
3. 설정된 호스트/포트로 HTTP 서버를 시작합니다
4. `SCREEN_DIR`에 `fs.watch`를 시작합니다
5. listen에 성공하면 `server-started` JSON을 stdout에 기록합니다: `{ type, port, host, url_host, url, screen_dir }`
6. 같은 JSON을 `SCREEN_DIR/.server-info`에도 써서, stdout이 보이지 않을 때(백그라운드 실행) 에이전트가 접속 정보를 찾을 수 있게 합니다

### 애플리케이션 수준 WebSocket 메시지

클라이언트에서 TEXT 프레임이 도착하면 다음과 같이 처리합니다.

1. JSON으로 파싱합니다. 파싱에 실패하면 stderr에 기록하고 계속합니다.
2. `{ source: 'user-event', ...event }`로 stdout에 기록합니다.
3. 이벤트에 `choice` 속성이 있으면 JSON을 `SCREEN_DIR/.events`에 덧붙입니다(이벤트마다 한 줄).

### 파일 감시

`fs.watch(SCREEN_DIR)`가 chokidar를 대체합니다. HTML 파일 이벤트에 대한 처리는 다음과 같습니다.

- 새 파일(파일이 존재하는 상태의 `rename` 이벤트): `.events` 파일이 있으면 삭제(`unlinkSync`)하고, `screen-added`를 JSON으로 stdout에 기록합니다
- 파일 변경(`change` 이벤트): `screen-updated`를 JSON으로 stdout에 기록합니다(`.events`는 지우지 **않음**)
- 두 이벤트 모두: 연결된 모든 WebSocket 클라이언트에 `{ type: 'reload' }`를 보냅니다

중복 이벤트를 막기 위해 파일 이름별로 약 100ms 디바운스를 둡니다(macOS와 Linux에서 흔함).

### 오류 처리

- WebSocket 클라이언트가 보낸 잘못된 JSON: stderr에 기록하고 계속
- 처리되지 않은 opcode: 상태 1003으로 close
- 클라이언트 연결 종료: 브로드캐스트 집합에서 제거
- `fs.watch` 오류: stderr에 기록하고 계속
- 우아한 종료 로직 없음 — 프로세스 수명 주기는 셸 스크립트가 SIGTERM으로 처리

## 바뀌는 것

| 이전 | 이후 |
|---|---|
| `index.js` + `package.json` + `package-lock.json` + `node_modules` 파일 714개 | `server.js`(단일 파일) |
| express, ws, chokidar 의존성 | 없음 |
| 정적 파일 제공 없음 | `/files/*`가 화면 디렉터리에서 제공 |

## 그대로인 것

- `helper.js` — 변경 없음
- `frame-template.html` — 변경 없음
- `start-server.sh` — 한 줄 수정: `index.js`를 `server.js`로
- `stop-server.sh` — 변경 없음
- `visual-companion.md` — 변경 없음
- 기존 서버의 모든 동작과 외부 계약

## 플랫폼 호환성

- `server.js`는 플랫폼 간 호환되는 Node 내장 모듈만 사용합니다
- `fs.watch`는 단일 평면 디렉터리에서 macOS, Linux, Windows 모두 안정적입니다
- 셸 스크립트에는 bash가 필요합니다(Windows에서는 Git Bash이며, Claude Code에 필수입니다)

## 테스트

**단위 테스트**(`ws-protocol.test.js`): `server.js`의 export를 직접 require해서 WebSocket 프레임 인코딩/디코딩, 핸드셰이크 계산, 프로토콜 엣지 케이스를 테스트합니다.

**통합 테스트**(`server.test.js`): HTTP 제공, WebSocket 통신, 파일 감시, 브레인스토밍 워크플로까지 서버 전체 동작을 테스트합니다. 테스트 전용 클라이언트 의존성으로 `ws` npm 패키지를 사용합니다(최종 사용자에게는 배포되지 않음).
