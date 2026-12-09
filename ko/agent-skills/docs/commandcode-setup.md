# Command Code에서 agent-skills 사용하기

[Command Code](https://commandcode.ai)에는 네이티브 스킬 시스템이 있습니다. 내장 `cmd skills` 명령은 GitHub 저장소를 클론하고, 모든 `SKILL.md`를 재귀적으로 찾아낸 뒤, 고른 스킬을 설치합니다.

Command Code 바이너리는 `cmd`로 제공됩니다(Windows에서는 `cmdc`, 그 밖에 `command-code`라는 별칭도 있습니다). 아래 예시는 `cmd`를 씁니다.

## 설치

**프로젝트 범위**(현재 git 루트의 `.commandcode/skills/`에 설치하며, 기본값입니다):

```bash
cmd skills add addyosmani/agent-skills
```

대화형 터미널에서는 다중 선택 화면이 나타나 26개 스킬 중 설치할 스킬을 고를 수 있습니다. 파이프나 비대화형으로 호출하면 찾아낸 스킬을 모두 설치합니다.

**특정 스킬 설치:**

```bash
cmd skills add addyosmani/agent-skills -s spec-driven-development
```

**사용자 범위**(`~/.commandcode/skills/`에 설치하며 모든 프로젝트에서 쓸 수 있습니다):

```bash
cmd skills add addyosmani/agent-skills --global
```

**그 밖에 지원하는 형식:**

```bash
cmd skills add addyosmani/agent-skills@main            # 특정 브랜치
cmd skills add addyosmani/agent-skills/skills/interview-me   # 저장소 안의 특정 경로
cmd skills add addyosmani/agent-skills --force         # 이미 설치되어 있으면 덮어쓰기 / 업데이트
```

## 관리

```bash
cmd skills list                       # 설치된 스킬 목록(프로젝트 + 사용자 + 번들)
cmd skills remove spec-driven-development           # 프로젝트 범위 스킬 제거
cmd skills remove spec-driven-development --global  # 사용자 범위 스킬 제거
```

`add`에 `--force`를 주면 기존 스킬을 다시 가져와 덮어씁니다. 최신 버전으로 업데이트하는 방법이 바로 이것입니다.

## 사용

설치된 스킬은 자동으로 찾아내며 TUI 슬래시 메뉴에 `[skill]` 태그와 함께 나타납니다.

```
/spec-driven-development   [skill] Write a spec before writing code…
```

`/`를 입력해 둘러보거나 스킬 이름을 입력하기 시작해 걸러 낼 수 있습니다. `/skills`로 스킬을 켜고 끕니다.

## 스킬이 위치하는 곳

Command Code는 다음 위치에서 스킬을 찾습니다(프로젝트 항목은 가장 가까운 git 루트를 기준으로 해석됩니다).

| 범위 | 경로 |
|-------|------|
| 프로젝트 | `.commandcode/skills/<name>/SKILL.md` |
| 프로젝트(agents 호환) | `.agents/skills/<name>/SKILL.md` |
| 사용자 | `~/.commandcode/skills/<name>/SKILL.md` |
| 사용자(agents 호환) | `~/.agents/skills/<name>/SKILL.md` |

`cmd skills add`는 `.commandcode/skills/`(프로젝트) 또는 `~/.commandcode/skills/`(`--global`)에 씁니다.
