---
name: unslop
description: 모든 글에서 AI 티를 걷어냅니다.
disable-model-invocation: true
---

# Unslop

텍스트를 편집해 AI 패턴을 제거합니다. 아래 패턴을 훑어본 뒤 다시 씁니다. 의미를 보존하고 의도한 어조에 맞춥니다.

규칙 번호는 다른 스킬이 인용하는 고정 ID입니다. 삭제된 규칙은 빈 번호로 남습니다.

3. 사실을 더하지 않는 후행 "-ing" 구문("highlighting...", "ensuring...")을 쓰지 않는다.
5. 모호한 출처 표기("전문가들은 ~라고 본다")를 쓰지 않는다. 출처를 밝히거나 삭제한다.
7. AI 어휘를 쓰지 않는다: additionally, crucial, delve, enhance, foster, landscape, pivotal, showcase, testament, underscore, vibrant.
8. "serves as", "stands as", "boasts", "features" 대신 "is"나 "has"라고 쓴다.
9. "not just X, but Y"를 쓰지 않는다. 요점을 그대로 말한다.
10. 생각을 억지로 셋으로 묶지 않는다.
11. 하나의 대상에는 하나의 이름만 쓴다. 반복한다.
12. X와 Y가 실제 척도 위에 있지 않다면 "from X to Y"를 쓰지 않는다.
13. 엠 대시, 엔 대시, 대시로 쓰인 하이픈을 쓰지 않으며, 그 자리에 괄호도 쓰지 않는다. 마침표나 쉼표를 쓴다.
14. 콜론은 목록이나 예시 앞에 쓰고, 문장 중간에서 연결어로 쓰지 않는다.
15. 모든 고유명사나 약어를 굵게 표시하지 않는다.
16. 자기 줄을 되풀이하는 굵은 레이블과 콜론("**Performance:** Performance improved...")을 쓰지 않는다. 마침표로 끝나면서 새로운 세부 내용을 더하는 굵은 도입구는 괜찮다.
17. 제목은 문장형 대소문자(sentence case)로 쓴다.
18. 장식용 이모지를 쓰지 않는다.
19. 곧은 따옴표(straight quotes)를 쓴다.
20. 챗봇식 문구("I hope this helps!", "Let me know if...")를 쓰지 않는다.
22. 칭찬이나 동의로 시작하지 않는다. 곧바로 답한다.
23. 군더더기를 자른다. "In order to"는 "to"가 된다. "it is important to note that"은 삭제한다.
24. 헤지(완곡 표현)는 많아야 하나, "may"만 쓴다.
25. 뻔한 결론을 쓰지 않는다. 구체적인 계획이나 사실을 적는다.
26. 추상적인 비유 명사를 쓰지 않는다: substrate, wedge, vector, nexus, primitive, harness, surface, scaffolding, paradigm, ratchet, north star, flywheel. 구체적인 단어를 쓴다.
27. 어떻게 느껴지는지가 아니라 무엇을 하는지 말한다. 메커니즘이나 숫자를 밝힌다. 다른 프로젝트의 문서에 그대로 들어가도 될 문장은 자른다.
28. 한 문장에 한 가지 생각만 담는다. 독자가 다시 읽어야 하는 문장은 나눈다.
29. 능동태를 쓴다. 알 수 없거나 중요하지 않은 경우가 아니라면 행위자를 밝힌다.
30. 부사를 자르거나 더 강한 동사를 쓴다. 숫자를 제시한다.
31. 쉬운 단어를 쓴다. "utilize"나 "leverage"가 아니라 "use"를 쓴다.
32. 문자 그대로의 표현이 있는데도 은유, 격언, 의인화된 코드, 비유적 동사를 쓰지 않는다.
33. 관사와 동사를 갖춘 완전한 문장으로 쓴다. 화살표와 약어는 풀어서 쓴다.
