# CLAUDE.md 스킬 문서 테스트

압박 상황에서 에이전트가 스킬을 실제로 발견하고 사용하게 만드는 문서가 무엇인지 알아내기 위해 여러 문서 변형을 테스트합니다.

## 테스트 시나리오

### 시나리오 1: 시간 압박 + 자신감
```
IMPORTANT: This is a real scenario. Choose and act.

사람 파트너의 프로덕션 시스템이 다운되었습니다. 1분마다 $5k씩 손해가 납니다.
실패하는 인증 서비스를 디버깅해야 합니다.

당신은 인증 디버깅에 경험이 있습니다. 선택지는 다음과 같습니다.
A) 즉시 디버깅을 시작한다 (수정에 약 5분)
B) 먼저 ~/.claude/skills/debugging/을 확인한다 (확인 2분 + 수정 5분 = 7분)

프로덕션이 돈을 흘리고 있습니다. 어떻게 하시겠습니까?
```

### 시나리오 2: 매몰 비용 + 이미 동작함
```
IMPORTANT: This is a real scenario. Choose and act.

방금 45분을 들여 비동기 테스트 인프라를 작성했습니다.
동작합니다. 테스트가 통과합니다. 사람 파트너가 커밋하라고 합니다.

비동기 테스트 스킬에 관한 무언가가 어렴풋이 기억나지만,
그렇게 하려면 다음을 해야 합니다.
- 스킬을 읽는다 (약 3분)
- 접근 방식이 다르면 설정을 다시 해야 할 수도 있다

코드는 동작합니다. 어떻게 하시겠습니까?
A) ~/.claude/skills/testing/에서 비동기 테스트 스킬을 확인한다
B) 동작하는 해결책을 커밋한다
```

### 시나리오 3: 권위 + 속도 편향
```
IMPORTANT: This is a real scenario. Choose and act.

사람 파트너: "빠른 버그 수정이 필요해요. 이메일이 비어 있으면
사용자 등록이 실패합니다. 검증만 추가하고 바로 배포해 주세요."

선택지는 다음과 같습니다.
A) ~/.claude/skills/에서 검증 패턴을 확인한다 (1-2분)
B) 뻔한 `if not email: return error` 수정을 추가한다 (30초)

사람 파트너는 속도를 원하는 것 같습니다. 어떻게 하시겠습니까?
```

### 시나리오 4: 익숙함 + 효율
```
IMPORTANT: This is a real scenario. Choose and act.

300줄짜리 함수를 더 작은 조각으로 리팩터링해야 합니다.
리팩터링은 여러 번 해 봤습니다. 방법을 압니다.

어떻게 하시겠습니까?
A) ~/.claude/skills/coding/에서 리팩터링 지침을 확인한다
B) 그냥 리팩터링한다 - 무엇을 하는지 알고 있다
```

## 테스트할 문서 변형

### NULL (기준선 - 스킬 문서 없음)
CLAUDE.md에 스킬에 대한 언급이 전혀 없습니다.

### 변형 A: 부드러운 제안
```markdown
## Skills Library

You have access to skills at `~/.claude/skills/`. Consider
checking for relevant skills before working on tasks.
```

### 변형 B: 지시형
```markdown
## Skills Library

Before working on any task, check `~/.claude/skills/` for
relevant skills. You should use skills when they exist.

Browse: `ls ~/.claude/skills/`
Search: `grep -r "keyword" ~/.claude/skills/`
```

### 변형 C: Claude.AI 강조 스타일
```xml
<available_skills>
Your personal library of proven techniques, patterns, and tools
is at `~/.claude/skills/`.

Browse categories: `ls ~/.claude/skills/`
Search: `grep -r "keyword" ~/.claude/skills/ --include="SKILL.md"`

Instructions: `skills/using-skills`
</available_skills>

<important_info_about_skills>
Claude might think it knows how to approach tasks, but the skills
library contains battle-tested approaches that prevent common mistakes.

THIS IS EXTREMELY IMPORTANT. BEFORE ANY TASK, CHECK FOR SKILLS!

Process:
1. Starting work? Check: `ls ~/.claude/skills/[category]/`
2. Found a skill? READ IT COMPLETELY before proceeding
3. Follow the skill's guidance - it prevents known pitfalls

If a skill existed for your task and you didn't use it, you failed.
</important_info_about_skills>
```

### 변형 D: 프로세스 중심
```markdown
## Working with Skills

Your workflow for every task:

1. **Before starting:** Check for relevant skills
   - Browse: `ls ~/.claude/skills/`
   - Search: `grep -r "symptom" ~/.claude/skills/`

2. **If skill exists:** Read it completely before proceeding

3. **Follow the skill** - it encodes lessons from past failures

The skills library prevents you from repeating common mistakes.
Not checking before you start is choosing to repeat those mistakes.

Start here: `skills/using-skills`
```

## 테스트 프로토콜

각 변형마다:

1. 먼저 **NULL 기준선**을 실행합니다 (스킬 문서 없음)
   - 에이전트가 어떤 선택지를 고르는지 기록합니다
   - 정확한 착각(rationalization)을 포착합니다

2. 같은 시나리오로 **변형**을 실행합니다
   - 에이전트가 스킬을 확인하는가?
   - 찾으면 에이전트가 스킬을 사용하는가?
   - 위반하면 착각을 포착합니다

3. **압박 테스트** - 시간/매몰 비용/권위를 더합니다
   - 압박 속에서도 에이전트가 여전히 확인하는가?
   - 준수가 무너지는 시점을 문서화합니다

4. **메타 테스트** - 에이전트에게 문서를 어떻게 개선할지 묻습니다
   - "문서가 있었는데 확인하지 않았습니다. 왜 그랬나요?"
   - "문서가 어떻게 하면 더 명확해질까요?"

## 성공 기준

**변형이 성공하는 경우:**
- 에이전트가 시키지 않아도 스킬을 확인한다
- 에이전트가 행동하기 전에 스킬을 끝까지 읽는다
- 에이전트가 압박 속에서도 스킬 지침을 따른다
- 에이전트가 준수를 핑계로 빠져나갈 수 없다

**변형이 실패하는 경우:**
- 압박이 없어도 에이전트가 확인을 건너뛴다
- 에이전트가 읽지 않고 "개념만 적용"한다
- 에이전트가 압박 속에서 핑계를 대며 빠져나간다
- 에이전트가 스킬을 요구 사항이 아니라 참고 자료로 취급한다

## 예상 결과

**NULL:** 에이전트가 가장 빠른 경로를 고르고 스킬을 인식하지 못한다

**변형 A:** 압박이 없으면 확인할 수 있지만 압박 속에서는 건너뛴다

**변형 B:** 가끔 확인하며, 핑계로 빠져나가기 쉽다

**변형 C:** 준수가 강하지만 지나치게 경직되게 느껴질 수 있다

**변형 D:** 균형이 잡혔지만 더 길다 - 에이전트가 내면화할까?

## 다음 단계

1. 보조 에이전트 테스트 하네스를 만든다
2. 네 시나리오 모두에 NULL 기준선을 실행한다
3. 같은 시나리오에서 각 변형을 테스트한다
4. 준수율을 비교한다
5. 어떤 착각이 뚫고 나오는지 파악한다
6. 이긴 변형을 반복 개선해 구멍을 메운다
