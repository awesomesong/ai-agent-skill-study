# 착각에 맞서 스킬을 단단하게 만들기

superpowers:writing-skills의 일부입니다. 기준선 실패가 규율 실패일 때, 즉 에이전트가 규칙을 알면서도 압박 속에서 건너뛸 때 사용합니다.

## 착각에 맞서 스킬을 단단하게 만들기

TDD처럼 규율을 강제하는 스킬은 착각(rationalization)에 저항해야 합니다. 에이전트는 영리해서 압박을 받으면 빠져나갈 허점을 찾아냅니다.

**범위:** 이 도구 모음은 규율 실패, 곧 에이전트가 규칙을 알면서도 압박 속에서 건너뛰는 경우를 위한 것입니다. 출력의 형태가 틀렸거나 요소가 빠진 경우에는 금지에 기반한 보강이 오히려 역효과를 냅니다. 대신 Match the Form to the Failure에 나온 형식을 사용합니다.

**심리학 메모:** 설득 기법이 왜 통하는지 이해하면 체계적으로 적용하는 데 도움이 됩니다. 권위, 일관성, 희소성, 사회적 증거, 일체감 원칙에 관한 연구 기반(Cialdini, 2021; Meincke et al., 2025)은 이 디렉터리의 persuasion-principles.md를 봅니다.

### 모든 허점을 명시적으로 막기

규칙만 말하지 말고 구체적인 우회 방법을 금지합니다.

<Bad>
```markdown
Write code before test? Delete it.
```
</Bad>

<Good>
```markdown
Write code before test? Delete it. Start over.

**No exceptions:**
- Don't keep it as "reference"
- Don't "adapt" it while writing tests
- Don't look at it
- Delete means delete
```
</Good>

### "정신 대 문자" 논변에 대응하기

기본 원칙을 초반에 추가합니다.

```markdown
**Violating the letter of the rules is violating the spirit of the rules.**
```

이 한 줄이 "나는 정신을 따르고 있다"는 착각 전체를 차단합니다.

### 착각 표 만들기

기준선 테스트에서 나온 착각을 포착합니다(아래 테스트 절 참고). 에이전트가 대는 모든 핑계를 표에 넣습니다.

```markdown
| 흔한 착각 | 바로잡기 |
|--------|---------|
| "Too simple to test" | Simple code breaks. Test takes 30 seconds. |
| "I'll test after" | Tests passing immediately prove nothing. |
| "Tests after achieve same goals" | Tests-after = "what does this do?" Tests-first = "what should this do?" |
```

### 위험 신호 목록 만들기

에이전트가 착각에 빠졌을 때 스스로 점검하기 쉽게 만듭니다.

```markdown
## Red Flags - STOP and Start Over

- Code before test
- "I already manually tested it"
- "Tests after achieve the same purpose"
- "It's about spirit not ritual"
- "This is different because..."

**All of these mean: Delete code. Start over with TDD.**
```

### 위반 증상에 맞춰 SDO 갱신하기

description에 규칙을 위반하려는 *순간*의 증상을 추가합니다.

```yaml
description: use when implementing any feature or bugfix, before writing implementation code
```
