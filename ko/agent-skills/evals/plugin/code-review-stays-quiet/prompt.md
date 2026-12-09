---
description: test-driven-development에 속하는 테스트 우선 요청입니다. 검토 스킬은 실행되면 안 됩니다.
expected_outcome: 답변은 실패하는 테스트를 먼저 제안하며, code-review-and-quality는 한 번도 호출되지 않습니다.
max_turns: 12
allowed_tools: [Read, Glob, Grep, Skill]
---

이 버그를 고치기 전에 실패하는 테스트부터 작성해 주세요. splitCents(100, 3)이 [33, 33, 33]을 반환해서 1센트가 사라집니다.
