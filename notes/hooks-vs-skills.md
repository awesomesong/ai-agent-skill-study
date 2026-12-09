# Claude Code: Hook과 Skill 정리

> 💡 **한 줄 요약**
> **Hook**은 시간이 되면 울리는 **알람**이고, **Skill**은 필요할 때 꺼내 보는 **설명서**다.

---

## 1. 한눈에 비교

| 구분 | Hook 🪝 | Skill 📘 |
|---|---|---|
| 비유 | 자동 센서, 알람 | 요리책, 설명서 |
| 실행 주체 | 프로그램(Claude Code)이 자동으로 실행 | Claude가 판단해서, 또는 내가 `/이름`으로 실행 |
| 실행 시점 | 정해진 순간이 오면 **매번** | **필요하다고 판단될 때만** |
| 빠질 수 있나 | ❌ 절대 안 빠짐 | ⭕ 필요 없다고 보면 안 씀 |
| 내용 | 셸 명령, 스크립트 | 자연어 지침 + 참고 자료 |
| 토큰 비용 | 거의 없음 | 펼쳐 읽을 때 발생 |
| 동작 막기 | 가능 (`PreToolUse`) | 불가 |
| 설정 위치 | `settings.json` | `.claude/skills/폴더/SKILL.md` |
| 핵심 용도 | "**반드시** 일어나게" 만들기 | "**어떻게** 할지" 알려주기 |

---

## 2. Hook이란?

집에 단 **자동 센서**와 같다.

- 🚪 문이 열리면 → 불이 켜짐
- 🔥 연기가 나면 → 경보가 울림

한 번 달아 두면 신경 쓰지 않아도 그 상황이 올 때마다 알아서 작동한다.
Claude Code에서는 이런 식이다.

- ✏️ Claude가 파일을 고치면 → 자동으로 코드 정리
- 💬 Claude가 대답을 끝내면 → 알림 소리
- ⛔ Claude가 위험한 명령을 쓰려 하면 → 미리 막기

### Q. settings.json의 hooks는 자동으로 실행되나?

**네.** 다만 "아무 때나"가 아니라 **미리 정해 둔 상황**에서만 실행된다.
"파일 수정할 때"로 정한 hook은 파일을 읽기만 할 때는 실행되지 않는다.

### 설정 예시

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [{ "type": "command", "command": "./format.sh" }]
      }
    ]
  }
}
```

→ Claude가 파일을 **고치거나 만들 때만** `format.sh`가 실행된다.

---

## 3. Hook 이벤트: 언제 실행되나

### 대화 한 번의 흐름

```
① Claude Code를 켠다               → SessionStart
② 내가 메시지를 보낸다              → UserPromptSubmit
③ Claude가 도구를 쓰기 직전         → PreToolUse
④ Claude가 도구를 쓴 직후           → PostToolUse
   (③~④는 도구를 쓸 때마다 반복)
⑤ Claude가 나에게 허락을 구한다     → Notification
⑥ Claude가 대답을 끝낸다            → Stop
⑦ 긴 대화를 요약하기 직전           → PreCompact
```

### 이벤트별 정리

| 이벤트 | 언제? | 활용 예 |
|---|---|---|
| `SessionStart` | 프로그램을 켜거나 이전 대화를 이어 열 때 | "오늘 할 일" 메모를 Claude에게 미리 보여주기 |
| `UserPromptSubmit` | 내가 메시지를 보낼 때마다 | 메시지에 날짜·규칙을 자동으로 덧붙이기 |
| `PreToolUse` | Claude가 무언가 하기 **직전** | 위험한 명령(`rm -rf` 등) **미리 막기** |
| `PostToolUse` | Claude가 무언가 한 **직후** | 고친 코드 자동 정리 |
| `Notification` | Claude가 나를 부를 때 | "확인 필요!" 알림 소리 |
| `Stop` | Claude가 대답을 끝냈을 때 | "작업 끝!" 알림 |
| `SubagentStop` | 보조 일꾼(서브에이전트)이 일을 끝냈을 때 | 보조 작업 결과 기록 |
| `PreCompact` | 긴 대화를 요약하기 직전 | 요약 전에 대화 백업 |

### matcher = "어떤 경우에만?"을 정하는 필터

| 설정 | 실행되는 경우 |
|---|---|
| `PreToolUse` + `Bash` | 터미널 명령을 실행할 때**만** |
| `PreToolUse` + `Edit\|Write` | 파일을 고치거나 만들 때**만** |
| `SessionStart` + `resume` | 이전 대화를 **이어서 열 때만** |
| `SessionStart` + `startup` | **새로 켤 때만** |
| `PreCompact` + `manual` / `auto` | 직접 요약할 때 / 자동 요약될 때 |

- matcher가 없는 이벤트(`UserPromptSubmit`, `Stop` 등)는 그 상황이 오면 **매번** 실행된다.
- "특정 확장자만" 같은 더 세밀한 조건은 matcher로 걸 수 없다. 스크립트 안에서 직접 걸러야 한다.

---

## 4. Skill이란?

필요할 때 꺼내 보는 **설명서(요리책)**다.

```
.claude/skills/humanize-korean/
├── SKILL.md       ← 이름, 설명, 작업 지침
├── references/    ← 필요할 때 읽는 상세 문서
└── scripts/       ← 보조 스크립트
```

### Skill이 실행되는 과정

1. Claude Code를 켜면 Skill들의 **이름과 설명만** 미리 봐 둔다. (본문은 아직 안 읽음)
2. 내가 메시지를 보내면 실행 여부를 판단한다.
   - `/스킬이름`을 직접 입력했으면 → **바로 실행**
   - 아니면 Claude가 판단 → "이 일이 그 Skill 설명과 맞네?" → **본문을 펼쳐 읽고 그대로 작업**
   - 관계없으면 → **안 씀**

> ⚠️ Claude가 판단하기 때문에, Skill의 **설명(description)을 잘 써야** 원할 때 호출된다.

---

## 5. 둘을 한 흐름에서 보기

```
① Claude Code를 켠다
     🪝 SessionStart hook 실행
     📘 Skill들의 이름+설명만 미리 봐 둠

② 내가 메시지를 보낸다
     🪝 UserPromptSubmit hook 실행
     📘 Skill을 쓸지 이 시점에 판단

③ Claude가 작업한다 (Skill을 펼쳤다면 그 지침대로)
     🪝 도구 쓰기 직전 → PreToolUse
     🪝 도구 쓴 직후  → PostToolUse

④ Claude가 대답을 끝낸다
     🪝 Stop hook 실행
```

### 예시: "README 고쳐줘"라고 보냈을 때

- **Hook** (`PostToolUse` + `Edit`에 정리 스크립트를 걸어 둔 경우)
  → 파일을 고칠 때마다 **무조건** 정리 스크립트가 돈다.
- **Skill** (`humanize-korean` 윤문 스킬)
  → README 수정은 윤문과 관계없으니 **안 쓴다.**
  → "이 글 AI 티 없애줘"라고 하면 그때 **펼쳐서 쓴다.**

---

## 6. 언제 무엇을 쓸까

| 이런 요구라면 | 선택 |
|---|---|
| "앞으로 X할 때마다 **꼭** Y해줘" (예외 없음) | **Hook** |
| "이런 종류의 일은 **이렇게** 해" (판단·노하우 필요) | **Skill** |
| 방법도 알려주고 결과 검사도 확실히 하고 싶다 | **둘 다** (Skill로 작업 → Hook으로 검사) |

> 📝 메모리나 CLAUDE.md에 "매번 이렇게 해"라고 적어도 Claude가 잊을 수 있다. **꼭 지켜야 하는 일은 Hook**으로 만든다.

---

## 7. 알아두면 좋은 점 (Hook)

- **설정 파일 위치 = 적용 범위**
  - `~/.claude/settings.json` → 모든 프로젝트
  - `.claude/settings.json` → 이 프로젝트 (팀과 공유)
  - `.claude/settings.local.json` → 이 프로젝트, 나만
  - 여러 파일의 hook은 합쳐져서 **모두** 실행된다.
- **세션 중 수정은 바로 반영되지 않을 수 있다.** 시작할 때 설정을 읽어 두기 때문에, 새 세션을 열어야 적용될 수 있다. (보안 장치)
- `"disableAllHooks": true` → 모든 hook을 끈다.
- Hook은 **내 권한으로 셸 명령을 실행**한다. 남이 만든 프로젝트의 hook은 내용을 확인하고 쓰자.
