---
description: 스킬을 추가하거나 변경할 때의 중복 방지 가드레일
paths:
  - "skills/**"
---

# 스킬 추가 또는 변경

이 저장소는 이미 개발 수명 주기 대부분을 다루고 있어서, 새 스킬 아이디어 대부분은 기존 스킬이나 열려 있는 PR과 겹칩니다. 새 `skills/<name>/` 디렉터리를 만들거나 기존 스킬을 크게 고치기 전에 다음을 지킵니다.

- [CONTRIBUTING.md](../../CONTRIBUTING.md#before-proposing-a-new-skill)의 사전 점검을 실행합니다. 카탈로그를 검색하고, 열린 PR을 확인하고(`gh pr list --state open`), 빈틈이 있음을 근거로 설명합니다.
- 거의 같은 스킬을 새로 추가하기보다 기존 스킬을 확장하는 쪽을 택합니다. 아이디어가 기존 스킬과 겹치면 새 디렉터리를 추가하지 말고 그 스킬을 수정합니다.
- `SKILL.md`는 [docs/skill-anatomy.md](../../docs/skill-anatomy.md)의 틀 안에 유지하고, 스킬 사이에 내용을 중복하지 않습니다. 대신 다른 스킬을 참조합니다.

전체 워크플로의 단일 기준 출처는 CONTRIBUTING.md입니다. 이 규칙은 그 체크리스트를 되풀이하지 않고 그쪽을 가리킵니다.
