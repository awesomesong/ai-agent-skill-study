# 시각적 컴패니언 최종 보안 강화 후속 수정 설계

**날짜:** 2026-06-11
**상태:** Drew 검토용 초안

## 목표

PR #1720의 시각적 컴패니언 보안 강화 작업을 마무리해, 브랜치가 깔끔한 보안 동작, 결정적인 테스트, 컴패니언 작업만 담긴 PR diff를 갖추고 Jesse의 검토를 받을 수 있는 상태가 되게 합니다.

이는 기존 인증 강화 설계 위에 얹는 후속 수정입니다. 컴패니언을 다시 설계하거나 기능 범위를 넓히지 않습니다.

## 배경

앞선 강화 작업에서는 키가 있는 세션, 동일 출처 WebSocket 검사, URL 키 제거, `/files/*` 격리, 유출 감소 헤더, IPv6 URL 서식, Windows 수명 주기 커버리지, PR 증거 갱신을 추가했습니다.

최종 검토에서 남은 문제 다섯 가지를 찾았습니다.

1. 루트 `GET /` 화면 선택 경로가 여전히 `content/` 아래에서 콘텐츠 디렉터리 밖을 가리키는 심볼릭 링크나 하드 링크를 제공할 수 있습니다.
2. 선호 포트가 사용 중일 때 대체(fallback) 서버가 저장된 `.last-token`을 재사용해, 같은 프로젝트의 컴패니언 서버 두 개가 동일한 베어러(bearer) 키로 동시에 살아 있을 수 있습니다.
3. 강력한 소유권 증명이 없을 때 `stop-server.sh`가 무관한 `node server.cjs` 프로세스에 신호를 보낼 수 있습니다.
4. 일부 테스트는 잘못된 대체 프로세스를 상대로 통과하거나, 실패 시 백그라운드 프로세스를 남기거나, Windows 계열 호스트에서 심볼릭 링크를 지원한다고 가정할 수 있습니다.
5. 별도로 처리된 이전 `evals` 서브모듈 갱신이 브랜치에 들어 있어 PR이 현재 충돌 상태입니다.

## 비목표

- 이번 작업에서 HTTPS 터널이나 `wss://` 출처 의미론을 추가하지 않습니다.
- 옵트아웃, 자유 텍스트, 대비(contrast) 헬퍼 컴패니언 기능을 구현하지 않습니다.
- Alpine, Three.js 등 다른 JavaScript 라이브러리를 번들로 넣지 않습니다.
- 에이전트가 작성한 악의적인 화면 HTML을 샌드박스로 격리하려 하지 않습니다.
- Drew가 그 절충을 명시적으로 승인하지 않는 한, 오래된 stop-server PID 파일에 대한 하위 호환성은 추가하지 않습니다.

## 계승하는 보안 불변 조건

이 후속 수정은 이미 설계하고 구현한 인증 강화를 그대로 유지합니다.

- `.last-token`과 `state/server-info`는 소유자 전용의 민감한 상태로 유지됩니다.
- 대체 토큰은 시작 JSON과 `state/server-info`에 나타날 수 있지만 `.last-token`에는 기록되어서는 안 됩니다.
- 쿠키는 계속 포트 이름이 붙고, `HttpOnly`, `SameSite=Strict`이며, `/`로 범위가 지정됩니다.
- WebSocket 업그레이드는 여전히 유효한 키 또는 쿠키를 요구합니다.
- 브라우저가 `Origin` 헤더를 보내면 WebSocket `Origin` 검사는 계속 강제됩니다.
- `Origin`이 없는 직접 클라이언트는 세션 키를 가진 경우에만 계속 허용됩니다.
- 생성된 동일 출처 화면 JavaScript와 앞으로 번들될 동일 출처 라이브러리는 신뢰합니다. 악의적인 화면 HTML의 샌드박스 격리는 계속 미뤄 둡니다.

## 설계

### 1. 현재 `dev` 위로 리베이스

구현 작업 전에 `brainstorming-companion`을 현재 `origin/dev` 위로 리베이스합니다. `evals` 서브모듈 충돌은 `dev` 쪽을 취해 해결합니다.

리베이스 후:

- `evals`가 PR diff에 나타나서는 안 됩니다.
- PR #1720은 다른 곳에서 실행한 eval 증거를 여전히 언급할 수 있지만, 정확한 외부 증거를 포함해야 합니다. eval 저장소 커밋, 시나리오 경로, 명령, 결과 아티팩트 경로 또는 ID, RED/GREEN 결과입니다.
- PR 본문은 evals 서브모듈 갱신이 이 PR의 일부인 것처럼 암시해서는 안 됩니다.
- 서브모듈 갱신이 포함되어 있다고 암시하는 이전 PR 본문 문구나 댓글은 최종 PR 본문의 증거로 대체되어야 합니다.

### 2. 루트 화면 격리

루트 화면 경로는 `/files/*`와 같은 격리 경계를 사용해야 합니다.

`getNewestScreen()`은 "콘텐츠 디렉터리 안의 일반 파일" 가드를 통과하지 못하는 `.html` 후보를 무시해야 합니다. 이 가드는 실제 경로(real path)를 해석해 제공할 파일이 `CONTENT_DIR` 안에 있는지 확인해야 합니다. 또한 플랫폼이 링크 수를 보고하는 경우, 링크 수가 정확히 1이 아닌 파일을 거부하는 기존 하드 링크 보호를 유지해야 합니다.

기대 동작:

- `content/` 아래에서 `content/` 밖을 가리키는 심볼릭 링크는 무시합니다.
- `content/` 아래에서 `state/server-info`로 가는 하드 링크는 `fs.linkSync`가 성공하고 `lstat.nlink > 1`이면 무시합니다.
- 안전한 화면 파일이 하나도 남지 않으면 대기 페이지를 제공합니다.
- 기존 `/files/*` 격리 동작은 바뀌지 않습니다. 빈 이름, 점 파일(dotfile), 심볼릭 링크, 하드 링크, 디렉터리는 계속 404를 반환합니다.

### 3. 대체 토큰 격리

포트 대체는 저장된 `.last-token`에서 불러온 토큰을 재사용해서는 안 됩니다.

토큰의 출처는 코드에서 명시적이어야 합니다.

- 환경의 `BRAINSTORM_TOKEN`은 운영자/테스트가 의도한 오버라이드입니다. 명시적 환경 토큰이 설정된 상태에서 선호 포트가 사용 중이면, 점유 중인 서버가 같은 명시적 토큰을 쓰고 있을 수 있으므로 서버는 대체하지 않고 안전하게 실패(fail closed)해야 합니다.
- `.last-token`은 같은 포트에서 재연결하는 편의를 위한 저장 상태입니다. 선호 포트가 사용 중이라 서버가 대체 포트로 가면, 불러온 토큰은 버리고 대체 프로세스용으로 저장하지 않는 새 토큰을 생성합니다.
- `.last-token`에서 불러오지 않고 새로 생성한 토큰은 같은 프로세스 안에서 재사용할 수 있습니다. 그 토큰을 가진 다른 살아 있는 프로세스가 없다고 알려져 있기 때문입니다.

대체 서버는 계속 `.last-port`와 `.last-token`을 덮어쓰지 않아야 합니다.

### 4. stop-server 소유권 증명

`start-server.sh`는 시작할 때마다 서버 인스턴스 ID를 만들어 Node에 아무 영향 없는(inert) 명령줄 인자로 넘겨야 합니다. 예를 들면 다음과 같습니다.

```text
node server.cjs --brainstorm-server-id=<id>
```

ID는 인증 자격 증명이 아닙니다. 로컬 수명 주기 스크립트를 위한 프로세스 소유권 증거일 뿐입니다. `server.cjs`는 이 인자를 무시해도 됩니다.

ID는 셸/MSYS에서 안전한 문자 집합, 예를 들어 `^[A-Za-z0-9_-]{32,64}$`를 써야 합니다. 소유자 전용 권한으로 `state/server-instance-id`에 저장합니다.

`stop-server.sh`는 상태에서 기대하는 ID를 읽고, 대상 프로세스의 argv에 정확한 인자 `--brainstorm-server-id=<id>`가 느슨한 부분 문자열이 아니라 argv 토큰 전체로 들어 있을 때만 그 PID에 신호를 보내야 합니다. 가능하면 `/proc/<pid>/cmdline`을 우선하고, 안 되면 넓은 폭의 `ps` 출력으로 대체합니다. 인스턴스 ID가 일치하면 `server-info`가 없거나 `lsof`를 쓸 수 없더라도 충분한 증명입니다. 기존의 포트-PID 검사는 추가 증거로 남겨 둘 수 있습니다.

소유권을 증명할 수 없으면 안전하게 실패해야 합니다.

- PID 파일 없음
- 서버 ID가 없거나 형식이 잘못됨
- 대상 명령줄을 알 수 없음
- 대상 명령줄에 기대하는 ID가 없음
- 새 ID가 없는 오래된 세션 메타데이터

이는 무관한 프로세스를 죽이는 것보다 오래된 프로세스가 계속 실행되도록 두는 쪽을 의도적으로 택한 것입니다.

운영자에게 보이는 결과는 명시적이어야 합니다.

- PID 파일이 없으면 `not_running`을 반환
- 서버 ID가 없거나 형식이 잘못되면 `stale_pid`를 반환
- 명령줄을 알 수 없으면 `stale_pid`를 반환
- argv의 ID가 틀렸거나 없으면 `stale_pid`를 반환
- 중지에 성공하면 `stopped`를 반환

`stale_pid`와 `stopped` 결과에서는 이후의 중지 시도가 같은 모호한 프로세스를 계속 겨냥하지 않도록 `server.pid`와 `server-instance-id`를 제거합니다. 영속적인 세션 콘텐츠는 제거하지 않습니다.

### 5. 테스트 강화

테스트는 macOS와 검증에 쓰는 Windows Git Bash 호스트 모두에서 결정적이어야 합니다.

필요한 변경:

- 고정 포트 스위트는 서버가 대체 포트를 보고하면 즉시 실패하거나, 모든 클라이언트를 보고된 시작 포트로 구동해야 합니다.
- `stop-server.test.sh`는 백그라운드 프로세스를 시작하기 전에 최상위 정리 trap이 필요합니다.
- 심볼릭 링크 관련 단언은 심볼릭 링크 지원 여부를 확인하고, 호스트가 쓸 만한 테스트용 심볼릭 링크를 만들 수 없을 때에만 그 단언만 건너뛰어야 합니다.
- 사칭 프로세스(impostor)를 만드는 테스트는 수명 주기 메타데이터가 없거나 불충분할 때 사칭 프로세스가 살아남는지 단언해야 합니다.
- Windows/MSYS start-server 테스트는 Windows 계열 감지가 여전히 `BRAINSTORM_OWNER_PID`를 비우고, 적절한 경우 여전히 자동으로 포그라운드 실행하며, 인스턴스 ID argv를 정확히 그대로 넘기는지 단언해야 합니다.

### 6. 문서와 PR 일관성

Jesse가 검토하기 전에 검토자에게 보이는 문서와 PR 메타데이터를 맞춥니다.

- 이슈 카탈로그를 갱신해, 처분(disposition)이 이 PR이 실제로 내놓는 것과 일치하게 합니다.
- 자동 열기 문서가 구현된 `--open` 동작과 일치하게 유지합니다.
- 기본 유휴 타임아웃 4시간이 모든 곳에서 일관되게 문서화되게 합니다.
- 리베이스 후 PR 본문을 템플릿과 대조해 검토합니다.
- macOS, Windows, 브라우저/수동, 외부 eval 증거를 구체적인 명령과 결과와 함께 PR 본문에 기록합니다.

## 테스트 전략

동작 변경마다 TDD를 사용합니다.

1. 초점을 맞춘 회귀 테스트를 추가하거나 강화합니다.
2. 실행해서 예상한 이유로 실패하는지 확인합니다.
3. 가장 작은 수정을 구현합니다.
4. 초점을 맞춘 테스트를 다시 실행합니다.
5. brainstorm-server 전체 스위트를 다시 실행합니다.

필요한 초점 회귀:

| 동작 | 테스트 파일 | 초점 명령 | 예상 RED | 예상 GREEN |
| --- | --- | --- | --- | --- |
| 루트 경로가 심볼릭 링크 탈출을 무시함 | `tests/brainstorm-server/server.test.js` | `node tests/brainstorm-server/server.test.js` | 인증된 `GET /`가 콘텐츠 밖의 링크 대상을 제공함 | 응답이 대기 페이지 또는 안전한 화면을 제공함 |
| 루트 경로가 지원되는 하드 링크 탈출을 무시함 | `tests/brainstorm-server/server.test.js` | `node tests/brainstorm-server/server.test.js` | 인증된 `GET /`가 하드 링크된 `server-info`를 제공함 | `nlink > 1`이면 하드 링크 후보를 무시함 |
| `/files/*` 격리는 그대로 유지됨 | `tests/brainstorm-server/server.test.js` | `node tests/brainstorm-server/server.test.js` | 기존 격리 테스트가 회귀함 | 빈 이름, 점 파일, 디렉터리, 심볼릭 링크, 하드 링크 사례가 계속 404임 |
| 저장된 토큰의 대체 시 토큰이 교체됨 | `tests/brainstorm-server/lifecycle.test.js` | `node tests/brainstorm-server/lifecycle.test.js` | 대체 URL 키가 저장된 선호 포트 키와 같음 | 대체 URL 키가 다르고 `.last-token`에 기록되지 않음 |
| 명시적 토큰이면 대체 시 안전하게 실패함 | `tests/brainstorm-server/lifecycle.test.js` | `node tests/brainstorm-server/lifecycle.test.js` | `BRAINSTORM_TOKEN`이 설정된 채로 서버가 대체 포트로 감 | 프로세스가 0이 아닌 코드로 종료하고 대체 서버를 시작하지 않음 |
| 대체 키로 원래 서버에 인증할 수 없음 | `tests/brainstorm-server/lifecycle.test.js` | `node tests/brainstorm-server/lifecycle.test.js` | 대체 키가 원래 포트에서 200을 받음 | 원래 포트가 대체 키를 거부함 |
| 올바른 인스턴스 ID는 중지를 허용함 | `tests/brainstorm-server/stop-server.test.sh` | `bash tests/brainstorm-server/stop-server.test.sh` | 실제 start-server로 실행한 서버가 살아남음 | 중지가 `stopped`를 반환하고 프로세스가 종료됨 |
| 틀렸거나 없거나 형식이 잘못되었거나 오래된 ID는 안전함 | `tests/brainstorm-server/stop-server.test.sh` | `bash tests/brainstorm-server/stop-server.test.sh` | 사칭 프로세스에 신호가 감 | 중지가 `stale_pid`를 반환하고 사칭 프로세스가 살아남음 |
| 고정 포트 스위트가 대체 포트를 거쳐 통과할 수 없음 | `tests/brainstorm-server/server.test.js`, `tests/brainstorm-server/auth.test.js` | 각각의 `node` 명령 | 테스트가 조용히 대체 포트와 통신함 | 테스트가 분명하게 실패하거나 보고된 포트를 의도적으로 사용함 |
| 셸 정리 trap이 실패 시에도 실행됨 | `tests/brainstorm-server/stop-server.test.sh` | `bash tests/brainstorm-server/stop-server.test.sh` | 실패가 자식 프로세스를 남김 | trap이 백그라운드 자식 프로세스를 정리함 |
| Windows/MSYS 시작 동작이 수명 주기 불변 조건을 유지함 | `tests/brainstorm-server/start-server.test.sh`, `tests/brainstorm-server/windows-lifecycle.test.sh` | macOS와 `ballmer`에서 `bash` 테스트 명령 | 소유자 PID나 argv 처리가 회귀함 | 소유자 PID가 비워지고, 포그라운드 감지가 유지되며, ID argv가 존재함 |

각 RED/GREEN 주기는 PR 본문에 쓸 짧은 증거 메모를 남겨야 합니다. 초점 명령, 수정 전에 실패한 단언, 수정 후에 통과한 단언, 그리고 증거를 macOS와 Windows 중 어디서 수집했는지입니다.

## 검증

후속 수정을 완료했다고 하기 전에 다음을 실행합니다.

- `git fetch origin dev && git rebase origin/dev`
- `git diff --quiet origin/dev...HEAD -- evals`
- `gh pr view 1720 --json mergeStateStatus,statusCheckRollup,headRefOid`
- `cd tests/brainstorm-server && npm test`
- TDD 중에 사용한 관련 초점 테스트 명령
- `git diff --check`
- 수정한 JavaScript 파일의 Node 구문 검사
- 수정한 셸 파일의 셸 린트
- `ballmer`에서의 Windows 검증: 실행 가능한 brainstorm-server 전체 스위트와 독립 실행형 Windows 수명 주기 프로브

수동/브라우저 테스트는 자동화 검증이 모두 통과한 뒤에만 합니다.

## 수락 기준

- PR #1720이 현재 `dev` 위로 깔끔하게 리베이스됩니다.
- `evals`가 PR diff에 없습니다.
- 루트 화면 제공이 심볼릭 링크나 지원되는 하드 링크 탈출을 통해 `content/` 밖을 읽을 수 없습니다.
- `/files/*` 격리 보호는 바뀌지 않습니다.
- 점유된 선호 포트 서버와 공유될 수 있는 토큰으로 실행되는 대체 서버가 없습니다.
- 소유권 증명이 없거나 모호할 때 `stop-server.sh`가 무관한 프로세스에 신호를 보내지 않습니다.
- `server-info`나 `lsof`를 쓸 수 없어도, 인스턴스 ID가 일치하는 정당한 서버는 `stop-server.sh`가 여전히 중지할 수 있습니다.
- 각 회귀에 대한 초점 RED/GREEN 증거가 기록됩니다.
- macOS와 Windows 검증 증거가 PR 본문에 기록됩니다.
- PR 본문이 브랜치에 무엇이 들어 있는지와 어떤 증거를 외부에서 수집했는지를 정확히 기술합니다.
