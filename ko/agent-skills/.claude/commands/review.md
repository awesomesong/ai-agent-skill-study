---
description: 다섯 축 코드 검토를 수행합니다 — 정확성, 가독성, 아키텍처, 보안, 성능
disable-model-invocation: true
---

agent-skills:code-review-and-quality 스킬을 호출합니다.

현재 변경(스테이징했거나 최근 커밋한 것)을 다섯 축 전체에서 검토합니다.

1. **정확성** — 명세와 일치하는가? 엣지 케이스를 처리했는가? 테스트가 충분한가?
2. **가독성** — 이름이 명확한가? 로직이 단순한가? 잘 정돈되어 있는가?
3. **아키텍처** — 기존 패턴을 따르는가? 경계가 깔끔한가? 추상화 수준이 적절한가?
4. **보안** — 입력을 검증하는가? 비밀 정보가 안전한가? 인증을 확인하는가? (security-and-hardening 스킬 사용)
5. **성능** — N+1 쿼리가 없는가? 제한 없는 연산이 없는가? (performance-optimization 스킬 사용)

발견 사항을 Critical, Required, Optional, Nit으로 분류합니다.
구체적인 file:line 참조와 수정 권고를 담은 구조화된 검토를 출력합니다.
