# 스킬 설계를 위한 설득 원칙

## 개요

LLM은 사람과 같은 설득 원칙에 반응합니다. 이 심리를 이해하면 더 효과적인 스킬을 설계할 수 있습니다. 조종하려는 것이 아니라, 압박을 받는 상황에서도 핵심적인 관행이 지켜지도록 하려는 것입니다.

**연구 근거:** Meincke 외(2025)는 AI 대화 N=28,000건으로 7가지 설득 원칙을 시험했습니다. 설득 기법은 준수율을 두 배 이상 높였습니다(33% → 72%, p < .001).

## 일곱 가지 원칙

### 1. 권위(Authority)
**정의:** 전문성, 자격, 공식 출처에 대한 복종입니다.

**스킬에서 작동하는 방식:**
- 명령형 언어: "YOU MUST", "Never", "Always"
- 협상 불가 프레이밍: "No exceptions"
- 결정 피로와 착각(rationalization)을 없앱니다

**쓰는 때:**
- 규율을 강제하는 스킬(TDD, 검증 요건)
- 안전이 중요한 관행
- 확립된 모범 사례

**예시:**
```markdown
✅ Write code before test? Delete it. Start over. No exceptions.
❌ Consider writing tests first when feasible.
```

### 2. 약속(Commitment)
**정의:** 앞선 행동, 발언, 공개 선언과의 일관성입니다.

**스킬에서 작동하는 방식:**
- 선언을 요구합니다: "Announce skill usage"
- 명시적인 선택을 강제합니다: "Choose A, B, or C"
- 추적을 씁니다: 체크리스트용 todo

**쓰는 때:**
- 스킬이 실제로 지켜지도록 보장할 때
- 다단계 프로세스
- 책임을 지게 하는 장치

**예시:**
```markdown
✅ When you find a skill, you MUST announce: "I'm using [Skill Name]"
❌ Consider letting your partner know which skill you're using.
```

### 3. 희소성(Scarcity)
**정의:** 시간 제한이나 한정된 가용성에서 오는 긴박감입니다.

**스킬에서 작동하는 방식:**
- 시간이 한정된 요건: "Before proceeding"
- 순차적 의존: "Immediately after X"
- 미루기를 막습니다

**쓰는 때:**
- 즉각적인 검증 요건
- 시간에 민감한 워크플로
- "나중에 하지"를 막을 때

**예시:**
```markdown
✅ After completing a task, IMMEDIATELY request code review before proceeding.
❌ You can review code when convenient.
```

### 4. 사회적 증거(Social Proof)
**정의:** 다른 사람들이 하는 일이나 보통이라고 여겨지는 일에 대한 동조입니다.

**스킬에서 작동하는 방식:**
- 보편적 패턴: "Every time", "Always"
- 실패 양상: "X without Y = failure"
- 규범을 세웁니다

**쓰는 때:**
- 보편적인 관행을 문서화할 때
- 흔한 실패를 경고할 때
- 기준을 강화할 때

**예시:**
```markdown
✅ Checklists without todo tracking = steps get skipped. Every time.
❌ Some people find a todo list helpful for checklists.
```

### 5. 일체감(Unity)
**정의:** 공유된 정체성, "우리"라는 느낌, 내집단 소속감입니다.

**스킬에서 작동하는 방식:**
- 협력적 언어: "our codebase", "we're colleagues"
- 공유된 목표: "we both want quality"

**쓰는 때:**
- 협업 워크플로
- 팀 문화를 세울 때
- 위계가 없는 관행

**예시:**
```markdown
✅ We're colleagues working together. I need your honest technical judgment.
❌ You should probably tell me if I'm wrong.
```

### 6. 호혜(Reciprocity)
**정의:** 받은 이익을 되갚아야 한다는 의무감입니다.

**작동 방식:**
- 드물게 쓰십시오. 조종처럼 느껴질 수 있습니다
- 스킬에서는 거의 필요하지 않습니다

**피해야 하는 때:**
- 거의 항상(다른 원칙이 더 효과적입니다)

### 7. 호감(Liking)
**정의:** 좋아하는 상대와 협력하려는 선호입니다.

**작동 방식:**
- **준수를 끌어내는 데 쓰지 마십시오**
- 솔직한 피드백 문화와 충돌합니다
- 아첨(sycophancy)을 낳습니다

**피해야 하는 때:**
- 규율을 강제할 때는 언제나

## 스킬 유형별 원칙 조합

| 스킬 유형 | 쓸 것 | 피할 것 |
|------------|-----|-------|
| 규율 강제 | 권위 + 약속 + 사회적 증거 | 호감, 호혜 |
| 지침/기법 | 적당한 권위 + 일체감 | 강한 권위 |
| 협업 | 일체감 + 약속 | 권위, 호감 |
| 참고 자료 | 명료함만 | 모든 설득 |

## 왜 효과가 있는가: 심리

**명확한 경계선 규칙은 착각을 줄입니다:**
- "YOU MUST"는 결정 피로를 없앱니다
- 절대적인 표현은 "이건 예외인가?"라는 질문을 없앱니다
- 착각을 명시적으로 반박하는 내용은 특정한 빈틈을 막습니다

**실행 의도(implementation intention)는 자동적인 행동을 만듭니다:**
- 명확한 트리거 + 요구되는 행동 = 자동 실행
- "X일 때 Y를 하라"가 "대체로 Y를 하라"보다 효과적입니다
- 준수에 드는 인지 부담을 줄입니다

**LLM은 유사 인간(parahuman)입니다:**
- 이런 패턴이 담긴 사람의 글로 학습되었습니다
- 학습 데이터에서 권위 있는 표현 뒤에는 준수가 따랐습니다
- 약속의 연쇄(진술 → 행동)가 자주 모델링됩니다
- 사회적 증거 패턴(모두가 X를 한다)이 규범을 세웁니다

## 윤리적 사용

**정당한 사용:**
- 핵심 관행이 지켜지도록 보장
- 효과적인 문서 작성
- 예측 가능한 실패 방지

**부당한 사용:**
- 사적 이익을 위한 조종
- 거짓 긴박감 만들기
- 죄책감에 기댄 준수 유도

**시험:** 사용자가 이 기법을 완전히 이해한다면, 이 기법이 사용자의 진정한 이익에 도움이 되겠습니까?

## 연구 인용

**Cialdini, R. B. (2021).** *Influence: The Psychology of Persuasion (New and Expanded).* Harper Business.
- 설득의 일곱 가지 원칙
- 영향력 연구의 경험적 토대

**Meincke, L., Shapiro, D., Duckworth, A. L., Mollick, E., Mollick, L., & Cialdini, R. (2025).** Call Me A Jerk: Persuading AI to Comply with Objectionable Requests. University of Pennsylvania.
- LLM 대화 N=28,000건으로 7가지 원칙을 시험
- 설득 기법으로 준수율이 33% → 72%로 상승
- 권위, 약속, 희소성이 가장 효과적
- LLM 행동의 유사 인간 모델을 뒷받침

## 빠른 참조

스킬을 설계할 때 다음을 물으십시오.

1. **어떤 유형인가?** (규율 대 지침 대 참고 자료)
2. **어떤 행동을 바꾸려 하는가?**
3. **어떤 원칙이 해당하는가?** (규율에는 보통 권위 + 약속)
4. **너무 많이 조합하고 있지 않은가?** (일곱 개를 다 쓰지 마십시오)
5. **윤리적인가?** (사용자의 진정한 이익에 도움이 되는가?)
