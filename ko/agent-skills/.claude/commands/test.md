---
description: TDD 워크플로를 실행합니다 — 실패하는 테스트 작성, 구현, 검증. 버그에는 Prove-It 패턴을 씁니다.
disable-model-invocation: true
---

agent-skills:test-driven-development 스킬을 호출합니다.

새 기능의 경우:
1. 기대하는 동작을 설명하는 테스트를 작성합니다 (실패해야 합니다)
2. 테스트가 통과하도록 코드를 구현합니다
3. 테스트를 통과 상태로 유지하며 리팩터링합니다

버그 수정(Prove-It 패턴)의 경우:
1. 버그를 재현하는 테스트를 작성합니다 (반드시 실패해야 합니다)
2. 테스트가 실패하는지 확인합니다
3. 수정을 구현합니다
4. 테스트가 통과하는지 확인합니다
5. 회귀(regression)가 없는지 전체 테스트 스위트를 실행합니다

브라우저와 관련된 문제라면 agent-skills:browser-testing-with-devtools도 호출해서 Chrome DevTools MCP로 검증합니다.
