# 플랫폼 중립적인 README 순서 — C단계 설계

## 배경

A단계와 B단계(`2026-05-05-platform-neutral-prose-design.md`와 `2026-05-05-platform-neutral-config-refs-design.md` 참조)에서 README의 일반적인 Claude 관련 문구와 설정 파일 참조는 이미 중립화했습니다. 남은 플랫폼 편향 신호는 배치입니다. README의 두 플랫폼 목록은 Claude Code를 맨 앞에 두며, 다른 부분에서도 엄격한 알파벳 순이 아닙니다.

이 단계에서는 순서를 바로잡습니다. 문구 변경은 없습니다.

## 범위 안

1. **퀵스타트 플랫폼 목록**(`README.md:7`) — 지원하는 하네스의 인라인 링크 목록
2. **설치 섹션 순서**(`README.md:35–152`) — 하네스별 설치 하위 섹션

## 범위 밖

- 문구, 마켓플레이스 이름, 플러그인 ID, URL — 모두 지금 그대로 사실에 맞습니다.
- Claude Code 섹션의 시각적 비중(하위 섹션이 둘 있음 — 공식 Anthropic 마켓플레이스와 Superpowers 마켓플레이스). 둘 다 실제 설치 경로이므로, 합치면 정확한 정보가 가려집니다.
- 각 설치 블록의 섹션 제목과 내용 — 블록의 순서만 바뀝니다.

## 치환

두 목록 모두 엄격한 알파벳 순으로 재배열합니다.

| 이전 순서 | 새 순서 |
|-----------|-----------|
| Claude Code | Claude Code |
| Codex CLI | Codex App |
| Codex App | Codex CLI |
| Factory Droid | Cursor |
| Gemini CLI | Factory Droid |
| OpenCode | Gemini CLI |
| Cursor | GitHub Copilot CLI |
| GitHub Copilot CLI | OpenCode |

이동은 세 가지입니다. Codex App과 Codex CLI가 서로 자리를 바꾸고, Cursor가 두 칸 올라가고, GitHub Copilot CLI가 한 칸 올라갑니다.

Claude Code는 알파벳 순서상 우연히(`Cl…`이 `Co…`보다 앞) 계속 맨 앞입니다.

## 커밋 계획

두 목록을 모두 포함하는 원자적 커밋 하나입니다. 하나만 바꾸면 퀵스타트와 설치 섹션 사이에 불일치가 생기기 때문입니다.

## 검증

- 퀵스타트 앵커(`#claude-code`, `#codex-app` 등)가 기존 `### …` 제목으로 계속 연결됩니다 — 이름이 바뀐 제목은 없습니다.
- 각 설치 하위 섹션의 본문은 이전과 이후가 바이트 단위로 동일하며, 위치만 바뀝니다.
- `git diff README.md`에는 섹션 이동만 나타나고 내용 수정은 없습니다.
