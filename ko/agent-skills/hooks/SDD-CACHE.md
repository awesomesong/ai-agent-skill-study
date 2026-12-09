# sdd-cache 훅

[`source-driven-development`](../skills/source-driven-development/SKILL.md)를 위한 세션 간 인용 캐시입니다. 스킬의 "현재 문서와 대조해 검증" 보장을 약화하지 않으면서 중복된 `WebFetch` 호출을 건너뜁니다.

## 이유

`source-driven-development`는 프레임워크에 특화된 모든 결정마다 공식 문서를 가져옵니다. 세션을 넘나들며 같은 프로젝트에서 일하면 같은 페이지를 계속 반복해서 가져오게 됩니다. 내용을 로컬 메모리로 캐시하면 스킬과 모순됩니다. 문서는 바뀌는데, 오래된 캐시는 그 사실을 감추기 때문입니다.

이 훅은 가져온 내용을 디스크에 캐시하되, 재사용할 때마다 HTTP `If-None-Match` / `If-Modified-Since`로 **원본 서버에 재검증합니다**. 서버가 `304 Not Modified`로 응답할 때만 캐시에서 내용을 제공하며, 이는 기억을 읽는 것이 아니라 새로 검증한 것입니다.

## 설정

1. `.claude/settings.json`(개인용이면 `.claude/settings.local.json`)에 훅을 추가합니다.

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "WebFetch",
        "hooks": [
          {
            "type": "command",
            "command": "bash \"${CLAUDE_PROJECT_DIR}/hooks/sdd-cache-pre.sh\"",
            "timeout": 10
          }
        ]
      }
    ],
    "PostToolUse": [
      {
        "matcher": "WebFetch",
        "hooks": [
          {
            "type": "command",
            "command": "bash \"${CLAUDE_PROJECT_DIR}/hooks/sdd-cache-post.sh\"",
            "async": true,
            "timeout": 10
          }
        ]
      }
    ]
  }
}
```

   `${CLAUDE_PROJECT_DIR}`은 Claude Code를 실행한 디렉터리로 해석됩니다. 위 스니펫은 훅이 같은 프로젝트 안에 있을 때 동작합니다. `agent-skills`를 다른 곳(예: `~/agent-skills` 아래의 공유 플러그인)에 설치했다면 `${CLAUDE_PROJECT_DIR}/hooks/...`를 각 스크립트의 절대 경로로 바꿉니다.

2. `.claude/sdd-cache/`가 `.gitignore`에 들어 있는지 확인합니다(이 저장소에는 이미 포함되어 있습니다).

3. 평소처럼 `/source-driven-development`(또는 스킬)를 사용합니다. 스킬이나 에이전트의 워크플로는 바뀌지 않으며, 캐시는 투명하게 동작합니다.

## 개념 모델

URL을 키로 하는 HTTP 리소스 캐시입니다. 신선도는 `ETag` / `Last-Modified`를 통해 원본에 맡기며, TTL도 키에 들어가는 프롬프트도 없습니다.

저장되는 본문은 원본 HTML이 아닙니다. `WebFetch`는 호출자의 프롬프트를 사용해 모델로 각 응답을 후처리하므로, 캐시하는 것은 한 에이전트가 읽은 페이지의 해석입니다. 세션 간에 읽기를 재사용할 수 있도록 키는 URL만으로 유지하고, 원래 프롬프트는 메타데이터로 보관해 적중 메시지에 보여 줍니다. 그래서 다음 에이전트가 이전 해석이 맞는지 판단할 수 있습니다.

## 동작 방식

URL마다 캐시 항목 하나가 `.claude/sdd-cache/<sha>.json`에 JSON으로 저장됩니다.

| 이벤트 | 동작 |
|---|---|
| `PreToolUse WebFetch` | 항목이 있으면 `If-None-Match` / `If-Modified-Since`를 붙인 `HEAD` 요청을 보냅니다. `304`이면 가져오기를 막고, 원래 프롬프트를 메타데이터로 보여 주면서 캐시된 내용을 stderr로 에이전트에게 돌려줍니다. 그렇지 않으면 가져오기를 허용합니다. |
| `PostToolUse WebFetch` | 응답을 포착하고, `HEAD` 요청을 보내 현재 `ETag` / `Last-Modified`를 기록한 뒤 `{url, prompt, etag, last_modified, content, fetched_at}`를 저장합니다. |

**신선도 규칙:**

- 원본이 `304 Not Modified`로 확인한 경우에만 항목을 제공합니다.
- `ETag`나 `Last-Modified` 헤더가 없는 항목은 캐시하지 않습니다. 검증자(validator)가 없으면 훅이 나중에 신선도를 확인할 수 없고, 캐시한다는 것은 기억을 믿는다는 뜻이 되기 때문입니다.
- 훅은 이름이 있는 공개 호스트의 `https://` URL에만 `HEAD` 요청을 보내며, 리디렉션은 따라가지 않습니다. 이 요청은 자동으로 실행되므로, 일반 `http`, IP 리터럴, `localhost`, 내부 이름(`*.local`, `*.internal`, `metadata.*`)인 URL은 조회하지도 캐시하지도 않습니다. 리디렉션되는 URL은 평소처럼 가져오지만 캐시하지 않습니다. 이 검사는 URL 텍스트를 읽을 뿐 해석된 주소를 보지는 않습니다.
- 캐시 키는 `sha256(url)`입니다. 같은 URL을 다른 프롬프트로 요청해도 같은 항목에 적중합니다. 캐시된 본문은 처음 가져올 때 쓴 프롬프트를 반영하며, 에이전트가 재사용할지 직접 다시 가져올지 판단할 수 있도록 그 프롬프트가 적중과 함께 표시됩니다.

**에이전트에게 보이는 것:**

- 캐시 적중: `WebFetch`가 종료 코드 2로 차단됩니다. Claude Code는 훅의 stderr 페이로드를 도구 오류로 에이전트에게 전달하며, 이는 실패가 아니라 캐시 적중을 알리는 의도된 신호입니다. 페이로드는 `[sdd-cache] Cache hit for <url>`로 시작하고, 캐시된 본문을 `----- BEGIN CACHED CONTENT -----` / `----- END CACHED CONTENT -----` 표식 사이에 감싸서, 에이전트가 `WebFetch`가 방금 돌려준 것처럼 쓸 수 있게 합니다.
- 캐시 미스 또는 오래됨: `WebFetch`가 정상적으로 실행되고, 결과는 다음을 위해 저장됩니다.

스킬 자체는 바뀌지 않습니다. 계속 `DETECT → FETCH → IMPLEMENT → CITE`를 따릅니다. 훅은 `FETCH`가 실행될 때 내부적으로 일어나는 일만 바꿉니다.

## 로컬 테스트

### 1. 스크립트를 직접 스모크 테스트하기

```bash
# Simulate a PostToolUse payload: cache a page
echo '{
  "tool_input": {
    "url": "https://react.dev/reference/react/useActionState",
    "prompt": "extract the signature"
  },
  "tool_response": "useActionState(action, initialState) returns [state, formAction, isPending]"
}' | bash hooks/sdd-cache-post.sh

# Inspect the stored entry
ls .claude/sdd-cache/
cat .claude/sdd-cache/*.json | jq .

# Simulate the next PreToolUse on the same URL + prompt
echo '{
  "tool_input": {
    "url": "https://react.dev/reference/react/useActionState",
    "prompt": "extract the signature"
  }
}' | bash hooks/sdd-cache-pre.sh
echo "exit=$?"
```

기대 결과:

- 첫 번째 명령은 `.claude/sdd-cache/` 아래에 파일 하나를 만듭니다(서버가 `ETag`나 `Last-Modified`를 돌려준 경우에만).
- 두 번째 명령은 원본이 `304`로 응답하면 stderr에 캐시된 내용을 내고 종료 코드 `2`로 끝나고, 그렇지 않으면 조용히 종료 코드 `0`으로 끝납니다.

### 2. 실제 세션에서 처음부터 끝까지 확인하기

1. 위와 같이 `.claude/settings.local.json`에 훅을 등록합니다.
2. 이 저장소에서 Claude Code 세션을 시작합니다.
3. 에이전트에게 문서 페이지를 가져오라고 요청합니다(예: "fetch `https://react.dev/reference/react/useActionState` and summarize").
4. `.claude/sdd-cache/` 아래에 파일이 생겼는지 확인합니다.
5. 에이전트에게 같은 프롬프트로 같은 페이지를 다시 가져오라고 요청합니다.
6. 두 번째 `WebFetch`가 차단되고 캐시된 내용이 반환되는지 확인합니다(세션 기록에 `[sdd-cache]` 접두사가 붙은 도구 오류로 보입니다).

### 3. 신선도 검증

문서가 바뀔 때 캐시가 무효화되는지 확인하려면 `ETag` 불일치를 강제로 만듭니다. 항목 하나를 구체적으로 고릅니다. 캐시에 파일이 둘 이상이면 `*.json`은 안전하지 않습니다.

```bash
# Pick the entry you want to corrupt (swap in the actual filename)
ENTRY=.claude/sdd-cache/e49c9f378670cfbb1d7d871b6dee16d9.json

# Patch its ETag to something the origin will not recognize
jq '.etag = "W/\"stale-etag-forced\""' "$ENTRY" > "$ENTRY.tmp" && mv "$ENTRY.tmp" "$ENTRY"

# Next PreToolUse should miss (server returns 200, not 304)
echo '{"tool_input":{"url":"...", "prompt":"..."}}' | bash hooks/sdd-cache-pre.sh
echo "exit=$?"   # expect 0 (fetch allowed through)
```

### 4. 디버깅

디버그 모드가 켜져 있으면 두 훅 모두 타임스탬프가 붙은 이벤트를 `.claude/sdd-cache/.debug.log`에 기록합니다. 다음 중 하나로 켭니다.

```bash
# Option A: env var (per-session)
SDD_CACHE_DEBUG=1 claude

# Option B: sentinel file (persistent)
mkdir -p .claude/sdd-cache && touch .claude/sdd-cache/.debug
# …disable with: rm .claude/sdd-cache/.debug
```

로그에는 URL, 감지된 `tool_response` 형태, HEAD 상태, 각 호출이 적중 또는 미스가 된 이유가 담깁니다. 캐시 미스가 예상 밖일 때(보통 원본이 검증자를 내보내지 않게 된 경우) 유용합니다.

## 알려진 제약

- **본문이 프롬프트에 좌우됩니다.** 적중하면 이전 에이전트가 읽은 페이지의 해석이 돌아오며, 현재 에이전트가 적용할 수 있는지 판단하도록 원래 프롬프트가 함께 표시됩니다. 적용할 수 없으면 `.claude/sdd-cache/` 아래의 파일을 삭제해서 다시 가져오게 합니다.
- **캐시를 쓸 때마다 HEAD 요청이 한 번 더 듭니다.** Claude Code는 `WebFetch`가 이미 받은 응답 헤더를 노출하지 않으므로, post 훅이 `ETag` / `Last-Modified`를 얻으려고 원본에 다시 질의합니다. 미스마다 왕복이 한 번 늘어나는데, 코어를 바꾸지 않는 순수 훅으로 유지하는 대가입니다.
- **`ETag`나 `Last-Modified`가 없는 서버는 캐시하지 않습니다.** 대부분의 공식 문서 사이트(react.dev, docs.djangoproject.com, developer.mozilla.org)는 검증자를 내보냅니다. 그렇지 않은 사이트는 항상 다시 가져옵니다.
- **오작동하는 서버가 잘못된 `304`를 줄 수 있습니다.** 이는 진단해야 할 서버 버그이지 캐시가 지켜야 할 불변 조건이 아니며, TTL로 덮어 가리지 않습니다. 오래된 항목을 발견하면 해당 항목을 삭제합니다.
- **캐시는 로컬이며 프로젝트별입니다.** 팀 전체가 공유하는 캐시는 없습니다. 이를 추가하려면 서명된 콘텐츠 주소 지정 저장 계층이 필요한데, 이 범위를 벗어납니다.

## 요구 사항

- `jq`
- `curl`
- `shasum` 또는 `sha256sum`(자동 감지)
- Bash 3.2+
