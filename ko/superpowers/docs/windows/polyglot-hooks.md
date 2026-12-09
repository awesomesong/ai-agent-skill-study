# Claude Code용 크로스 플랫폼 폴리글롯 훅

Claude Code 플러그인에는 Windows, macOS, Linux에서 모두 동작하는 훅이 필요합니다. 이 문서는 `hooks/run-hook.cmd`에 쓰인 단일 범용 디스패처 패턴을 설명합니다.

> **기준이 되는 출처:** `hooks/run-hook.cmd`가 정본 구현입니다. 이 문서와 코드가 어긋나면 코드를 믿으세요.

## 문제

Claude Code는 훅 명령을 셸을 통해 실행합니다.
- **macOS/Linux**: bash 또는 sh
- **Git Bash가 설치된 Windows**: Git Bash
- **Git Bash가 없는 Windows**: PowerShell (이전 버전은 CMD.exe)

Windows의 두 대체 셸 모두 우리의 명령 문자열을 파싱하지 못합니다. PowerShell은
앞에 따옴표로 묶인 경로를 문자열 식으로 취급하고 그다음 베어워드에서 오류를 내며,
CMD.exe의 `/c` 따옴표 규칙은 경로에 `(` 같은 메타문자가 있으면 바깥 따옴표를
벗겨 냅니다. 그래서 우리의 훅은 `"shell": "bash"`를 선언합니다
(Claude Code 2.1.81부터 지원되며, 이전 버전은 이 키를 무시함). 이는
Git Bash 경로를 강제하고, Git Bash가 없을 때는 셸 파서 실패 대신 실행 가능한
"Git for Windows를 설치하세요" 오류를 내게 합니다.

이는 몇 가지 과제를 만듭니다.

1. **스크립트 실행**: Windows CMD는 `.sh` 파일을 직접 실행할 수 없습니다
2. **경로 형식**: Windows는 백슬래시(`C:\path`)를, Unix는 슬래시(`/path`)를 씁니다
3. **환경 변수**: `$VAR` 문법은 CMD에서 동작하지 않습니다
4. **`.sh` 자동 앞붙임**: Windows의 Claude Code는 경로에 `.sh`가 들어 있는 모든 명령 앞에 `bash`를 자동으로 붙입니다. 스크립트에 확장자가 있으면 이것이 디스패처를 방해합니다

## 해법: 확장자 없는 스크립트 + 단일 범용 디스패처

이 저장소는 모든 훅에 범용 `run-hook.cmd` 디스패처 하나를 사용합니다. 훅 스크립트는 **확장자가 없습니다**(`session-start.sh`가 아니라 `session-start`). 이는 의도적이며, Claude Code의 Windows 자동 감지가 디스패처 명령 앞에 `bash`를 붙여 망가뜨리는 것을 막습니다.

### 파일 구조

```
hooks/
├── hooks.json          # Points to run-hook.cmd with extensionless script name
├── run-hook.cmd        # Cross-platform dispatcher (the polyglot wrapper)
└── session-start       # Actual hook logic — extensionless bash script
```

### hooks.json

```json
{
  "hooks": {
    "SessionStart": [
      {
        "matcher": "startup|clear|compact",
        "hooks": [
          {
            "type": "command",
            "command": "\"${CLAUDE_PLUGIN_ROOT}/hooks/run-hook.cmd\" session-start",
            "powershell": "& \"${CLAUDE_PLUGIN_ROOT}/hooks/run-hook.cmd\" session-start",
            "shell": "bash",
            "async": false
          }
        ]
      }
    ]
  }
}
```

`${CLAUDE_PLUGIN_ROOT}`에 공백이 들어 있을 수 있으므로 경로는 따옴표로 묶습니다.

### `powershell` 키

Windows의 GitHub Copilot(CLI와 VS Code)은 `shell` 키와 관계없이 훅 명령을
PowerShell로 실행하며(#2189), 거기서는 앞에 따옴표로 묶인 경로가 문자열 식으로 파싱되고
뒤따르는 베어워드는 오류가 됩니다("Unexpected token 'session-start'").
Copilot은 `powershell` 키가 있으면 `command` 대신 그것을 사용하며,
`&` 호출 연산자로 같은 디스패치를 합니다. Claude Code는 이 키를 무시합니다.

## `run-hook.cmd`가 대략 동작하는 방식

`run-hook.cmd`는 폴리글롯 스크립트입니다. Windows는 첫 블록을 배치 명령으로 처리하고,
Unix 셸은 그 블록을 아무 일도 하지 않는 히어독으로 취급한 뒤 그 이후부터 계속합니다.

이 문서에서 구현을 복사하지 마세요. 디스패처를 바꿀 때는
`hooks/run-hook.cmd`를 직접 읽고, 그 뒤에 `tests/hooks/test-session-start.sh`를 실행하세요.

### Windows(CMD.exe)에서의 동작

1. 배치 섹션은 스크립트 이름을 검증하고 디스패처 자신의 위치에서
   훅 디렉터리를 확인합니다.
2. bash를 네 곳에서 순서대로 시도합니다.
   - `C:\Program Files\Git\bin\bash.exe`
   - `C:\Program Files (x86)\Git\bin\bash.exe`
   - `%LOCALAPPDATA%\Programs\Git\bin\bash.exe`(사용자별 Git for Windows
     설치), `LOCALAPPDATA`가 설정된 경우에만
   - `PATH`의 `bash`(MSYS2, Cygwin, 또는 기본이 아닌 Git 설치). 현재 디렉터리에서
     `where`나 `bash`를 가져오지 않도록 `%SystemRoot%\System32\where.exe $PATH:bash`를
     실행해 찾습니다. WSL 런처(`System32`, `Sysnative`, 또는
     `%LOCALAPPDATA%\Microsoft\WindowsApps`의 `bash.exe`)와 확장자 없는 일치 항목은
     건너뜁니다. 런처는 Linux 배포판이 설치되어 있지 않으면 실패하기 때문입니다.
3. bash를 찾으면 훅 디렉터리에서 지정된 확장자 없는 훅 스크립트를 실행하고,
   스크립트의 종료 코드로 종료합니다.
4. bash를 찾지 못하면 디스패처는 조용히 `0`으로 종료합니다. 플러그인은
   계속 동작하고 훅만 건너뜁니다.
5. `exit /b`가 CMD가 Unix 섹션에 도달하기 전에 멈춥니다.

### Unix(bash/sh)에서의 동작

1. `: << 'CMDBLOCK'`이 아무 일도 하지 않는 명령 위에서 히어독을 엽니다.
2. CMD 배치 블록 전체가 히어독에 소비되어 무시됩니다.
3. `CMDBLOCK` 뒤에서 bash가 스크립트 디렉터리를 확인하고 지정된
   확장자 없는 스크립트를 직접 `exec`합니다.

### 핵심 설계 결정

| 결정 | 이유 |
|----------|-----|
| 확장자 없는 스크립트 | Claude Code의 Windows `.sh` 자동 앞붙임이 디스패처 명령을 방해하는 것을 막음 |
| `-l`(로그인 셸) 없음 | 필요 없음. 훅 스크립트는 자기 완결적이어야 하며 로그인 셸의 PATH 설정에 의존해서는 안 됨 |
| `cygpath` 없음 | bash는 Windows 경로를 그대로 받아 올바르게 처리함. `cygpath`는 직접 exec가 아니라 예전의 `-c "..."` 호출 패턴에 필요했음 |
| bash가 없으면 조용히 종료 | Git for Windows가 없는 사용자에게 플러그인이 깨지는 것을 피함. 훅의 컨텍스트 주입은 문제없이 건너뜀 |

## 크로스 플랫폼 훅 스크립트 작성

훅 로직은 확장자 없는 스크립트 파일에 넣습니다. 몇 가지 이식 가능한 패턴입니다.

### 할 것
- 가능하면 순수 bash 내장 명령을 사용합니다
- 백틱 대신 `$(command)`를 사용합니다
- 모든 변수 확장을 따옴표로 묶습니다: `"$VAR"`

### 피할 것
- 대체 수단 없이 PATH에 의존하는 도구에 기대는 것(훅은 `-l` 없이 실행되므로 로그인 셸의 PATH가 설정되지 않음)
- 스크립트에 `.sh` 확장자를 붙이는 것 — Claude Code의 Windows 자동 앞붙임이 작동합니다

### 예: 외부 도구 없이 JSON 이스케이프

```bash
escape_for_json() {
    local input="$1"
    local output=""
    local i char
    for (( i=0; i<${#input}; i++ )); do
        char="${input:$i:1}"
        case "$char" in
            $'\\') output+='\\' ;;
            '"') output+='\"' ;;
            $'\n') output+='\n' ;;
            $'\r') output+='\r' ;;
            $'\t') output+='\t' ;;
            *) output+="$char" ;;
        esac
    done
    printf '%s' "$output"
}
```

## 문제 해결

### "bash is not recognized"

CMD가 디스패처가 시도하는 네 곳 어디에서도 bash를 찾지 못했습니다. 디스패처는 오류를 내지 않고 조용히(0) 종료하므로 훅은 건너뜁니다. Git for Windows를 설치하거나(시스템 전체 또는 사용자별) WSL이 아닌 `bash`가 `PATH`에 있도록 하세요.

### 훅이 Unix에서는 실행되지만 Windows에서는 아무것도 하지 않음

`hooks.json`에서 스크립트 파일 이름이 **확장자가 없는지** 확인하세요. `run-hook.cmd session-start.sh` 같은 명령은 Claude Code의 `.sh` 자동 감지를 일으켜 의도한 CMD 디스패처 경로를 우회하거나, 존재하지 않는 `session-start.sh` 스크립트를 실행하려 할 수 있습니다.

### 훅이 아예 실행되지 않음

`hooks.json`의 `matcher`가 하네스가 내보내는 이벤트 유형과 일치하는지 확인하세요. Claude Code는 `startup|clear|compact`를, Cursor는 `sessionStart`를 사용합니다. Cursor 변형은 `hooks-cursor.json`을 확인하세요.

## 관련 이슈

- [anthropics/claude-code#9758](https://github.com/anthropics/claude-code/issues/9758) — Windows에서 `.sh` 스크립트가 편집기에서 열림
- [anthropics/claude-code#3417](https://github.com/anthropics/claude-code/issues/3417) — 훅이 Windows에서 동작하지 않음
