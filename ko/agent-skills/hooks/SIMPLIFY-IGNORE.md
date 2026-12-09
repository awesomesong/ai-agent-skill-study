# simplify-ignore 훅

`/code-simplify`를 위한 블록 단위 보호 기능입니다. 단순화해서는 안 되는 코드에 표시하면 모델에게 그 코드가 보이지 않습니다.

## 설정

1. 보호하려는 블록에 주석을 붙입니다.

```js
/* simplify-ignore-start: perf-critical */
// manually unrolled XOR — 3x faster than a loop
result[0] = buf[0] ^ key[0];
result[1] = buf[1] ^ key[1];
result[2] = buf[2] ^ key[2];
result[3] = buf[3] ^ key[3];
/* simplify-ignore-end */
```

2. `.claude/settings.json`에 훅을 추가합니다.

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Read",
        "hooks": [{ "type": "command", "command": "bash \"${CLAUDE_PROJECT_DIR}/hooks/simplify-ignore.sh\"" }]
      }
    ],
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [{ "type": "command", "command": "bash \"${CLAUDE_PROJECT_DIR}/hooks/simplify-ignore.sh\"" }]
      }
    ],
    "Stop": [
      {
        "hooks": [{ "type": "command", "command": "bash \"${CLAUDE_PROJECT_DIR}/hooks/simplify-ignore.sh\"" }]
      }
    ]
  }
}
```

3. `/code-simplify`를 실행하면 보호된 블록이 `/* BLOCK_de115a1d: perf-critical */` 같은 자리표시자로 바뀝니다. 모델은 보호된 구현을 보지 못한 채 주변 코드를 이해하며 작업합니다.

> **참고:** 훅은 임시 백업을 `.claude/.simplify-ignore-cache/`에 저장합니다. 이 경로가 `.gitignore`에 들어 있는지 확인합니다.

## 동작 방식

스크립트 하나가 세 가지 훅 이벤트를 처리합니다.

| 이벤트 | 동작 |
|---|---|
| `PreToolUse Read` | 파일을 백업하고, 블록을 `BLOCK_<hash>` 자리표시자로 제자리에서 바꿉니다 |
| `PostToolUse Edit\|Write` | 자리표시자를 실제 코드로 되돌리고, 모델이 바꾼 내용을 저장한 뒤 다시 필터링합니다 |
| `Stop` | 디스크에 있는 각 파일에 남은 자리표시자를 펼쳐서 `Edit`/`Write` 밖에서 한 변경도 살립니다. 파일이 통째로 복원된 경우(`git checkout`/`stash` 되돌리기, 실행 취소)에는 오래된 백업 대신 그 파일을 유지합니다. 자리표시자가 하나도 남지 않았을 때만 백업으로 돌아갑니다 |

각 블록은 내용 해시(`shasum`/`sha1sum`으로 16진수 8자)로 식별하므로, 모델이 자리표시자를 복제하거나 순서를 바꿔도 왕복 변환이 모호하지 않습니다. 캐시는 프로젝트 단위여서 세션 간 간섭을 막습니다.

## 주석 문법

```js
/* simplify-ignore-start */           // 기본 — 블록을 숨깁니다
/* simplify-ignore-start: reason */   // 이유 포함 — 자리표시자에 표시됩니다
/* simplify-ignore-end */
```

어떤 주석 스타일이든 됩니다(`//`, `/*`, `#`, `<!--`). 파일당 여러 블록과 한 줄짜리 블록도 지원합니다. 자리표시자는 원래 주석 문법을 유지합니다(예: Python은 `# BLOCK_xxx`, HTML은 `<!-- BLOCK_xxx -->`).

## 충돌 복구

Claude Code가 Stop 훅을 실행하지 못하고 비정상 종료되면, 디스크의 파일에 `BLOCK_<hash>` 자리표시자가 남아 있을 수 있습니다. 수동으로 복원하려면 다음을 실행합니다.

```bash
echo '{}' | bash hooks/simplify-ignore.sh
```

백업은 프로젝트 디렉터리 안의 `.claude/.simplify-ignore-cache/`에 저장됩니다.
훅이 활성인 동안 변경이 되돌려지면, 대체된 세션 백업이 그곳에 `<id>.superseded.<pid>`로 남습니다. 검토한 뒤 더는 필요 없으면 지웁니다.

## 알려진 제약

- **한 줄짜리 블록은 줄 전체를 숨깁니다.** `simplify-ignore-start`와 `simplify-ignore-end`가 다른 코드와 같은 줄에 있으면, 주석 처리한 부분만이 아니라 줄 전체가 모델에게 숨겨집니다. 주석은 별도의 줄에 씁니다.
- **주석 접미사 감지는 `*/`와 `-->`만 다룹니다.** 비표준 주석 닫힘 문자를 쓰는 템플릿 엔진(ERB `%>`, Blade `--}}`)에서는 자리표시자가 짝이 맞지 않을 수 있습니다. 대신 `#`나 `//` 스타일 주석을 씁니다.
- **대체 펼치기는 정확하지 않고 단계적입니다.** 모델이 자리표시자 서식을 바꾸면(예: 이유 텍스트 변경), 훅은 점점 단순한 일치를 시도합니다. 전체 자리표시자 → 접두사+해시+접미사 → 해시만 순서입니다. 해시만으로 대체하면 잔여물(예: 남은 `:`나 이유 텍스트)이 생길 수 있습니다. 이때는 stderr에 경고가 출력됩니다.
- **제거된 자리표시자는 백업으로 대체됩니다.** 편집이 `BLOCK_<hash>` 줄을 삭제하거나 무언가가 파일 전체를 바꿔 버리면, 훅은 보호된 블록이 어디에 속하는지 더는 알 수 없습니다. 이렇게 하는 `Edit`나 `Write`는 복원해야 할 자리표시자와 함께 모델에게 보고되며(종료 코드 2), 백업은 갱신되지 않습니다. `Stop` 시점에도 자리표시자가 없으면 훅은 백업을 복원하고 경고를 출력합니다. 변경된 파일은 사라지지 않고 캐시에 `.claude/.simplify-ignore-cache/<id>.recovered`로 보관되며, 경고에 그 경로가 출력되므로 직접 병합합니다. 자리표시자는 그대로 두는 변경(`Bash` 편집, 포매터, 외부 편집기)은 파일 자체에 유지됩니다.
- **파일 이름을 바꾸면 자리표시자가 남습니다.** 모델이 셸 명령으로 파일 이름을 바꾸거나 옮기면 새 파일에 `BLOCK_<hash>` 자리표시자가 남습니다. 원래 코드는 세션이 멈출 때 `<old-filename>.recovered`로 저장됩니다. 복구된 코드를 새 파일에 직접 복원해야 합니다.

## 요구 사항

- `jq`, `shasum` 또는 `sha1sum`(자동 감지), Bash 3.2+
