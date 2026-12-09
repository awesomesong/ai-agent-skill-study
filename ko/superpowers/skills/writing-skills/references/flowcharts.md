# 스킬 안의 플로차트

superpowers:writing-skills의 일부입니다.

## 플로차트 사용법

```dot
digraph when_flowchart {
    "정보를 보여 줘야 하는가?" [shape=diamond];
    "내가 틀릴 수 있는 결정인가?" [shape=diamond];
    "마크다운 사용" [shape=box];
    "작은 인라인 플로차트" [shape=box];

    "정보를 보여 줘야 하는가?" -> "내가 틀릴 수 있는 결정인가?" [label="yes"];
    "내가 틀릴 수 있는 결정인가?" -> "작은 인라인 플로차트" [label="yes"];
    "내가 틀릴 수 있는 결정인가?" -> "마크다운 사용" [label="no"];
}
```

**플로차트는 다음에만 사용하세요.**
- 자명하지 않은 결정 지점
- 너무 일찍 멈출 수 있는 프로세스 루프
- "A와 B 중 언제 무엇을 쓰는가" 결정

**플로차트를 절대 쓰지 말아야 할 때:**
- 참조 자료 → 표, 목록
- 코드 예시 → 마크다운 블록
- 선형 지침 → 번호 목록
- 의미 없는 라벨 (step1, helper2)

graphviz 스타일 규칙은 이 디렉터리의 `graphviz-conventions.dot`을 보세요.

**사람 파트너를 위해 시각화하기:** writing-skills 디렉터리의 `render-graphs.js`를 사용해 스킬의 플로차트를 SVG로 렌더링하세요. 그 디렉터리에서 실행합니다.
```bash
node ./render-graphs.js ../some-skill           # 다이어그램을 각각 따로
node ./render-graphs.js ../some-skill --combine # 모든 다이어그램을 하나의 SVG로
```
