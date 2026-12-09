---
name: subagent-driven-development
description: 현재 세션에서 독립적인 태스크들로 이루어진 구현 계획을 실행할 때 사용합니다
---

# 보조 에이전트 주도 개발

태스크마다 새로운 구현자 보조 에이전트를 보내고, 각 태스크 뒤에 태스크 검토(명세 준수 + 코드 품질)를 하며, 마지막에 브랜치 전체에 대한 폭넓은 검토를 하는 방식으로 계획을 실행합니다.

**왜 보조 에이전트인가:** 격리된 컨텍스트를 가진 전문 에이전트에게 태스크를 위임합니다. 지시와 컨텍스트를 정밀하게 구성하면 그들이 집중을 유지하고 태스크를 성공시킵니다. 그들은 당신의 세션 컨텍스트나 이력을 절대 물려받아서는 안 되며, 필요한 것을 정확히 당신이 구성해서 줍니다. 이렇게 하면 당신 자신의 컨텍스트도 조율 작업을 위해 보존됩니다.

**핵심 원칙:** 태스크마다 새 보조 에이전트 + 태스크 검토(명세 + 품질) + 폭넓은 최종 검토 = 높은 품질, 빠른 반복

**서술:** 도구 호출 사이에는 짧은 한 줄 이하로만 서술합니다. 기록은
원장(ledger)과 도구 결과가 담습니다.

**연속 실행:** 태스크 사이에 사람 파트너에게 중간 점검을 하려고 멈추지 않습니다. 계획의 모든 태스크를 멈추지 않고 실행합니다. 멈추는 이유는 아래 명시한 네 가지 또는 모든 태스크 완료뿐입니다. "계속할까요?" 같은 질문이나 진행 요약은 그들의 시간을 낭비합니다. 그들은 당신에게 계획을 실행하라고 요청했으니 실행하세요.

**멈춤이 아니라 판정(Ruling).** 실행 중인 계획은 사람을 기다리지 않습니다.
충돌, 모호함, 계획의 결함, 초과를 요청하고 싶었을 상한(cap) 같은 것은
당신이 결정합니다. 명세가 구속력 있는 권위이고, 계획은 그 논거이며, 둘 다
답하지 못하는 것은 당신의 판단이 정합니다. 모든 결정은 원장에
`Ruling: <결정한 내용> — <이유> — <틀렸을 때의 비용>`으로 기록하고
계속 진행합니다. 틀린 판정은 사람 파트너가 보고 되돌릴 수 있는 재작업 비용이
들지만, 질문에 멈춰 선 세션은 그들의 하루 전체를 허비하고 아무것도 얻지
못합니다.

당신을 멈추게 하는 것은 오직 네 가지입니다. 되돌릴 수 없거나 파괴적인
작업, 보안에 민감한 행동, 이 워크트리 밖에 미치는 부수 효과로서 관례상
먼저 물어야 하는 것(머지, 공유 브랜치로의 푸시, 게시), 그리고 앞으로 가는
모든 길이 추측이 될 만큼 깨진 계획입니다. 이런 경우에는 멈추고 묻습니다.

## 사용 시점

```dot
digraph when_to_use {
    "Have implementation plan?" [shape=diamond];
    "Tasks mostly independent?" [shape=diamond];
    "Partner chose inline, or no subagent tool?" [shape=diamond];
    "subagent-driven-development" [shape=box];
    "executing-plans" [shape=box];
    "Manual execution or brainstorm first" [shape=box];

    "Have implementation plan?" -> "Tasks mostly independent?" [label="yes"];
    "Have implementation plan?" -> "Manual execution or brainstorm first" [label="no"];
    "Tasks mostly independent?" -> "Partner chose inline, or no subagent tool?" [label="yes"];
    "Tasks mostly independent?" -> "Manual execution or brainstorm first" [label="no - tightly coupled"];
    "Partner chose inline, or no subagent tool?" -> "executing-plans" [label="yes"];
    "Partner chose inline, or no subagent tool?" -> "subagent-driven-development" [label="no"];
}
```

**계획 실행(인라인)과의 비교:**
- 하나의 컨텍스트가 모든 태스크를 하는 대신, 태스크마다 새 보조 에이전트(컨텍스트 오염 없음)
- 끝에서만이 아니라 각 태스크 뒤에 검토(명세 준수 + 코드 품질)
- 태스크마다, 검토마다 새 컨텍스트 비용이 듭니다. 인라인은 컨텍스트 하나에 최종 검토자 한 명의 비용이 듭니다
- 둘 다 이 세션에서 실행되고, 같은 계획 작업 공간과 원장을 공유하며, 태스크 사이에 멈추지 않습니다

## 진행 과정

```dot
digraph process {
    rankdir=TB;

    subgraph cluster_per_task {
        label="Per Task";
        "Dispatch implementer subagent (./implementer-prompt.md)" [shape=box];
        "Implementer asks questions?" [shape=diamond];
        "Answer questions, provide context" [shape=box];
        "Implementer implements, tests, commits, self-reviews" [shape=box];
        "Generate review package, dispatch task reviewer (./task-reviewer-prompt.md)" [shape=box];
        "Spec ✅ and quality approved?" [shape=diamond];
        "Fix loop: read references/fix-loop.md before every round" [shape=box];
        "Append completion to ledger, mark todo complete" [shape=box];
    }

    "Setup: worktree, ledger check, read plan, pre-flight review" [shape=box];
    "More tasks remain?" [shape=diamond];
    "Final review and finish: read references/final-review.md" [shape=box];
    "Final review clean: delete this plan's workspace" [shape=box];
    "Use superpowers:finishing-a-development-branch" [shape=box style=filled fillcolor=lightgreen];

    "Setup: worktree, ledger check, read plan, pre-flight review" -> "Dispatch implementer subagent (./implementer-prompt.md)";
    "Dispatch implementer subagent (./implementer-prompt.md)" -> "Implementer asks questions?";
    "Implementer asks questions?" -> "Answer questions, provide context" [label="yes"];
    "Answer questions, provide context" -> "Implementer implements, tests, commits, self-reviews";
    "Implementer asks questions?" -> "Implementer implements, tests, commits, self-reviews" [label="no"];
    "Implementer implements, tests, commits, self-reviews" -> "Generate review package, dispatch task reviewer (./task-reviewer-prompt.md)";
    "Generate review package, dispatch task reviewer (./task-reviewer-prompt.md)" -> "Spec ✅ and quality approved?";
    "Spec ✅ and quality approved?" -> "Append completion to ledger, mark todo complete" [label="yes"];
    "Spec ✅ and quality approved?" -> "Fix loop: read references/fix-loop.md before every round" [label="no"];
    "Fix loop: read references/fix-loop.md before every round" -> "Append completion to ledger, mark todo complete" [label="addressed, or parked at the cap"];
    "Append completion to ledger, mark todo complete" -> "More tasks remain?";
    "More tasks remain?" -> "Dispatch implementer subagent (./implementer-prompt.md)" [label="yes"];
    "More tasks remain?" -> "Final review and finish: read references/final-review.md" [label="no"];
    "Final review and finish: read references/final-review.md" -> "Final review clean: delete this plan's workspace";
    "Final review clean: delete this plan's workspace" -> "Use superpowers:finishing-a-development-branch";
}
```

## 설정

작업이 격리된 작업 공간에서 이루어지도록 합니다. superpowers:using-git-worktrees를
사용해 만들거나 기존 것을 확인합니다. 사람 파트너의 명시적 동의 없이는
main/master 브랜치에서 구현을 시작하지 않습니다.

대화 기억은 압축(compaction)을 넘어 살아남지 못합니다. 실제 세션에서,
자리를 잃은 컨트롤러가 이미 완료된 태스크 시퀀스 전체를 다시 보낸 일이
있었고, 이는 관찰된 가장 비싼 단일 실패였습니다. 진행 상황은 todo만이 아니라
원장 파일에 추적합니다.

- 각 계획은 작업 공간을 하나씩 소유합니다. 스킬을 시작할 때, 실행 중인
  작업 트리에서 이 스킬의 `bash scripts/sdd-workspace PLAN_FILE`을
  절대 경로로 실행합니다. 이것은 git이 무시하는 계획의 디렉터리
  (`<repo-root>/.superpowers/sdd/` 아래)를 출력하며, 이 계획의 모든
  산출물(원장, 브리프, 보고서, 검토 패키지)이 거기 있습니다.
  다른 계획의 디렉터리는 읽거나 쓰는 것이 당신의 몫이 아닙니다.
- 이 계획의 원장이 `<workspace>/progress.md`에 있는지 확인합니다. 있다면
  다른 무엇보다 먼저 [references/resuming.md](references/resuming.md)를
  읽습니다. 그 파일이 누구의 원장인지와 어디서 재개할지 알려 줍니다.
- 첫 줄에 정체성을 적어 원장을 만듭니다.
  `# SDD ledger — plan: <plan file path>`.
- 원장은 복구 지도입니다. 거기 적힌 커밋은 당신의 컨텍스트가 더 이상 그것을
  만든 것을 기억하지 못해도 git에 존재합니다. 압축 이후에는 당신 자신의
  기억보다 원장과 `git log`를 신뢰합니다.
- `git clean -fdx`는 작업 공간을 파괴합니다(git이 무시하는 임시 공간이므로).
  그런 일이 생기면 `git log`에서 복구합니다.

계획을 한 번 읽고, 그 맥락과 전역 제약(Global Constraints)을 기록하고,
태스크마다 todo를 만듭니다. 계획이 명세(Spec)를 지목하면 그것도 읽습니다.
명세는 계획이 논거로 삼는 권위이며, 계획 내부의 충돌은 명세에 비추어
해소합니다. 도달 가능한 명세가 없는 계획에는 그 사실을 원장에 적습니다.
명세 없이 내린 판정은 잠정적입니다.

Task 1을 보내기 전에 [references/preflight.md](references/preflight.md)를
읽고 거기 설명된 충돌 스캔을 실행합니다. 그 표와 판정은 원장에 넣습니다.

## 모델 선택

비용을 아끼고 속도를 높이기 위해, 각 역할을 감당할 수 있는 가장 덜 강력한 모델을 사용합니다.

**기계적 구현 태스크**(격리된 함수, 명확한 명세, 1-2개 파일): 빠르고 저렴한 모델을 사용합니다. 계획이 잘 명시되어 있으면 대부분의 구현 태스크는 기계적입니다.

**통합 및 판단 태스크**(여러 파일에 걸친 조율, 패턴 매칭, 디버깅): 표준 모델을 사용합니다.

**아키텍처 및 설계 태스크**: 사용 가능한 가장 강력한 모델을 사용합니다.
최종 브랜치 전체 검토도 여기에 속합니다. 세션 기본값이 아니라 사용 가능한
가장 강력한 모델로 보냅니다.

**검토 태스크**: 같은 판단으로 모델을 고르되, diff의 크기, 복잡도, 위험에
맞춰 조정합니다. 작고 기계적인 diff에는 가장 강력한 모델이 필요 없지만,
미묘한 동시성 변경에는 필요합니다. 작은 수정 diff에 대한 범위가 한정된
재검토는 저가에서 중간 등급을 씁니다.

**수정 루프 에스컬레이션(4-5라운드)**: 막힌 구현자보다 최소 한 등급 위의
모델을 사용합니다.

**보조 에이전트를 보낼 때는 항상 모델을 명시적으로 지정합니다.** 모델을 생략하면
당신 세션의 모델, 흔히 가장 강력하고 가장 비싼 모델을 물려받아 이 절을
조용히 무력화합니다.

**토큰 가격보다 턴 수가 중요합니다.** 실제 소요 시간과 컨텍스트 비용은 보조
에이전트가 쓰는 턴 수에 비례하는데, 가장 저렴한 모델은 여러 단계 작업에서
흔히 2-3배의 턴을 쓰므로 전체적으로는 더 비쌉니다. 검토자와, 산문 설명을 보고
작업하는 구현자에게는 중간 등급 모델을 하한으로 사용합니다.
태스크의 계획 텍스트에 작성할 전체 코드가 들어 있다면 구현은 옮겨 적기에
테스트를 더한 것이므로, 그 구현자에게는 가장 저렴한 등급을 씁니다.
단일 파일의 기계적 수정도 가장 저렴한 등급을 씁니다.

**태스크 복잡도 신호(구현 태스크):**
- 완전한 명세와 함께 1-2개 파일을 건드림 → 저렴한 모델
- 통합 문제가 있는 여러 파일을 건드림 → 표준 모델
- 설계 판단이나 코드베이스 전반의 이해가 필요함 → 가장 강력한 모델

## 태스크 루프

**작고 같은 모양인 작업:** 계획이 여러 파일에 걸쳐 같은 종류의 작은 수정을
여럿 나열한다면, 그것들을 보내기 전에
[references/batching.md](references/batching.md)를 읽습니다.

디스패치 프롬프트에 붙여 넣는 모든 것과 보조 에이전트가 출력해 돌려주는
모든 것은 세션 내내 당신의 컨텍스트에 상주하며 이후 모든 턴마다 다시
읽힙니다. 산출물은 파일로 넘깁니다.

**보낸 보조 에이전트를 기다릴 때:** 짧은 타임아웃으로 대기 인터페이스를
폴링하지 말고, 조용하고 끝이 열린 하나의 대기에 앉아 있지도 않습니다.
로컬에서 할 일(원장 갱신, 다음 검토 패키징, 보고서 읽기)이 있는 동안에는
계속 일하세요. 자식들의 결과는 알아서 도착합니다.
정말로 할 일이 없을 때는 한정된 구간(플랫폼이 허용하는 경우 5~10분)으로
기다리고, 구간 사이에 상태를 한 줄 올리고 살아 있는 자식들을 조정합니다.
나열해 보고, 보고 없이 끝난 것이 있으면 쫓아갑니다. 한정된 구간은 긴 대기의
효율을 거의 모두 유지하면서, 막혔거나 사라진 자식을 세션 끝이 아니라 몇 분
안에 알아차리도록 보장합니다.

### 1. 구현자를 보낸다

보내기 전에 BASE(`git rev-parse HEAD`)를 기록합니다. 검토 패키지와 수정
라운드의 diff에 필요합니다.

- **태스크 브리프:** 구현자를 보내기 전에, 실행 중인 작업 트리에서 이 스킬의
  `bash scripts/task-brief PLAN_FILE N`을 절대 경로로 실행합니다. 이것은
  태스크의 전체 텍스트를 고유한 이름의 파일로 추출하고 그 경로를 출력합니다.
  브리프가 요구사항의 단일 출처로 남도록 디스패치를 구성합니다. 디스패치에는
  다음이 들어 있어야 합니다. (1) 이 태스크가 프로젝트에서 어디에 놓이는지 한 줄,
  (2) 브리프 경로를 "이것을 먼저 읽으세요. 이것이 당신의 요구사항이며, 그대로
  사용할 정확한 값이 있습니다"라고 소개, (3) 브리프가 알 수 없는 이전 태스크의
  인터페이스와 결정, (4) 브리프에서 눈에 띈 모호함에 대한 당신의 해소,
  (5) 보고서 파일 경로와 보고 계약. 정확한 값(숫자, 매직 스트링, 시그니처,
  테스트 케이스)은 브리프에만 나옵니다. 보조 에이전트에게 계획 파일 전체를
  읽게 하지 않습니다.
- **보고서 파일:** 구현자의 보고서 파일 이름은 브리프를 따라 짓고
  (브리프 `…/task-N-brief.md` → 보고서 `…/task-N-report.md`) 디스패치
  프롬프트에 넣습니다. 구현자는 전체 보고서를 거기에 쓰고, 상태, 커밋,
  한 줄 테스트 요약, 우려 사항만 돌려줍니다.
- 디스패치 프롬프트는 세션의 이력이 아니라 하나의 태스크를 설명합니다.
  이전 태스크 요약의 누적("Task 1-3 이후의 상태")을 이후 디스패치에 붙여 넣지
  않습니다. 실제 세션의 한 디스패치는 42k자에 달했고 그중 99%가 붙여 넣은
  이력이었습니다. 새 보조 에이전트에게 필요한 것은 그 태스크, 건드리는
  인터페이스, 전역 제약입니다. 그 밖에는 아무것도 필요 없습니다.
- 디스패치에는 보조 에이전트 금지 계약이 실립니다(구현자 템플릿에 있습니다).
  구현자는 보조 에이전트를 절대 보내지 않습니다. 도우미도, 검토자도
  안 됩니다. 검토는 보고서 뒤에 당신으로부터 옵니다. 실제 세션에서 작업자가
  띄운 모든 검토자는 어차피 컨트롤러가 보낸 태스크 검토를 중복했고, 태스크마다
  검토 자리를 통째로 하나 더 쓴 셈이었습니다.
- 이전 태스크가 이 태스크가 건드리는 영역에 발견 사항을 보류(park)해 두었다면,
  그 원장 항목을 가리키는 포인터를 디스패치에 실어 보냅니다.
- 디스패치 결과에서 구현자의 에이전트 신원을 기록합니다. 수정 루프 1-3
  라운드는 이 에이전트를 재개합니다.
- 구현 보조 에이전트를 여러 개 병렬로 보내지 않습니다(충돌).

템플릿: [implementer-prompt.md](implementer-prompt.md)

### 2. 보고서를 처리한다

구현자 보조 에이전트는 네 가지 상태 중 하나를 보고합니다. 각각을 적절히 처리합니다.

**DONE:** 검토 패키지를 생성한 다음(`bash scripts/review-package PLAN_FILE BASE HEAD`를 절대 경로로, 실행 중인 작업 트리에서 실행합니다. 이것은 작성한 고유한 파일 경로를 출력합니다. BASE는 구현자를 보내기 전에 기록한 커밋이며, 절대 `HEAD~1`이 아닙니다. 그것은 여러 커밋짜리 태스크에서 마지막 커밋만 남기고 나머지를 조용히 누락시킵니다), 출력된 경로와 함께 태스크 검토자를 보냅니다.

**그 밖의 모든 상태**(DONE_WITH_CONCERNS, NEEDS_CONTEXT, BLOCKED): 받을 때마다
[references/handling-reports.md](references/handling-reports.md)를 읽고
따릅니다.

구현자가 시작 전이든 태스크 도중이든 질문하면, 명확하고 완전하게 답하고, 필요하면
추가 컨텍스트를 주며, 구현으로 서둘러 몰아가지 않습니다.

### 3. 태스크를 검토한다

태스크별 검토는 태스크 범위의 관문입니다. 폭넓은 검토는 최종 브랜치 전체
검토에서 한 번 이루어집니다. 태스크 검토를 절대 건너뛰지 말고, 어느 한쪽
판정이라도 빠진 보고서는 절대 받아들이지 않습니다. 명세 준수와 태스크 품질 둘 다
필수입니다. 구현자의 자체 검토는 태스크 검토를 결코 대체하지 못하며, 둘 다
필요합니다.

- 검토자에게 diff를 파일로 건넵니다. 실행 중인 작업 트리에서 이 스킬의
  `bash scripts/review-package PLAN_FILE BASE HEAD`를 절대 경로로 실행하고,
  출력된 파일 경로를 검토자에게 넘깁니다(bash가 없다면, 그 범위에 대해
  `git log --oneline`, `git diff --stat`, `git diff -U10`을 하나의 고유한
  이름의 파일로 리다이렉트합니다). 출력은 당신의 컨텍스트에 들어오지
  않으며, 검토자는 커밋 목록, 통계 요약, 맥락이 포함된 전체 diff를 한 번의
  Read 호출로 봅니다. 구현자를 보내기 전에 기록한 BASE를 사용하며,
  절대 `HEAD~1`을 쓰지 않습니다. 그것은 여러 커밋짜리 태스크를 조용히 잘라
  냅니다. diff 파일 없이 태스크 검토자를 절대 보내지 않습니다.
- **검토자 입력:** 태스크 검토자는 세 개의 경로를 받습니다. 같은 브리프 파일,
  보고서 파일, 검토 패키지, 그리고 태스크를 구속하는 전역 제약입니다.
- 검토자에게 건네는 전역 제약 블록은 그의 주의 렌즈입니다. 구속력 있는
  요구사항을 계획의 전역 제약 섹션이나 명세에서 그대로 복사합니다. 정확한 값,
  정확한 형식, 컴포넌트 간의 명시된 관계("X와 같은 레이아웃", "Y와 일치")입니다.
  검토자의 템플릿에는 이미 프로세스 규칙(YAGNI, 테스트 위생, 검토 방법)이
  실려 있으며, 제약 블록은 이 프로젝트의 명세가 요구하는 것을 위한 것입니다.
- 구체적이고 태스크에 특화된 이유 없이 "모든 사용처 확인"이나 "유용하다면
  레이스 테스트 실행" 같은 열린 지시를 추가하지 않습니다
- 구현자가 같은 코드에 대해 이미 실행한 테스트를 검토자에게 다시 실행하게
  요청하지 않습니다. 구현자의 보고서가 테스트 증거를 담고 있습니다
- 검토자를 위해 발견 사항을 미리 판단하지 않습니다. 검토자에게 특정 문제를
  무시하거나 지적하지 말라고 절대 지시하지 않습니다. 어떤 발견이 거짓
  양성이라고 믿는다면, 검토자가 제기하게 하고 검토 루프에서 판정합니다.
  작성 중인 프롬프트에 "지적하지 마라", "X를 결함으로 취급하지 마라", "기껏해야
  Minor", "계획이 선택했다" 같은 말이 들어 있다면 멈추세요. 당신은 미리
  판단하고 있는 것이며, 대개 검토 루프를 피하려는 것입니다.
검토자가 "⚠️ Cannot verify from diff" 항목을 보고하면, 태스크를 완료로 표시하기
전에 [references/cannot-verify.md](references/cannot-verify.md)를 읽습니다.

템플릿: [task-reviewer-prompt.md](task-reviewer-prompt.md)

### 4. 수정 루프

검토가 명세 ❌, 어떤 Critical이나 Important 발견 사항, 또는 당신이 실제 공백으로
확인한 ⚠️ 항목을 보고하면 루프가 시작됩니다.

시작되면 [references/fix-loop.md](references/fix-loop.md)를 읽고 따릅니다.
이 세션 앞부분에서 읽었더라도 매 라운드 전에 다시 읽습니다. 거기에는 라운드
상한, 차단기(breaker), 각 라운드가 쓰는 원장 줄이 담겨 있으며, 그에 대한 당신의
기억은 압축을 넘어 살아남지 못합니다.

### 5. 태스크를 완료한다

검토가 깨끗하게 돌아오거나, 모든 열린 발견 사항이 상한에서 판정과 함께 보류되면,
다른 기록 작업과 같은 메시지에서 원장에 완료 줄을 덧붙입니다.

- `Task <N>: complete (commits <base7>..<head7>, review clean)`
- 차단기가 작동한 뒤에는 `Task <N>: complete (commits <base7>..<head7>, <K> parked)`

그런 다음 todo를 완료로 표시하고 넘어갑니다. 검토에 열린 Critical/Important
문제가 있고 그것이 수정되지도 않았고 상한에서 판정과 함께 보류되지도 않았다면
다음 태스크로 절대 넘어가지 않습니다.

## 최종 검토

모든 태스크가 완료되면
[references/final-review.md](references/final-review.md)를 읽고 따릅니다.
브랜치 전체 검토, 그 단 한 번의 수정 웨이브, 마무리 방법을 다룹니다.

## 흔한 착각 → 바로잡기

| 흔한 착각 | 바로잡기 |
|--------|---------|
| "명세 준수는 이 정도면 충분해" | 검토자가 명세 공백을 찾았다면 끝난 것이 아닙니다. 고치거나 상한에 도달해 판정하세요. 그것이 유일한 출구입니다. |
| "내가 직접 고치는 게 나아, 디스패치는 오버헤드야" | 컨트롤러가 직접 하는 수정은 당신의 컨텍스트를 오염시키고 검토를 건너뜁니다. 구현자를 재개하세요. |
| "한 라운드만 더 하면 수렴할 거야" | 상한을 넘으면 라운드는 수렴하지 않습니다. 실패는 구조적입니다. 판정하고 경로를 바꾸세요. |
| "검토자는 어차피 새로운 걸 또 찾아낼 거야" | 범위가 한정된 재검토는 수정을 검증할 뿐 헤매지 못합니다. 건드리지 않은 코드의 새 발견 사항은 루프가 아니라 원장으로 갑니다. |
| "이 발견은 분명히 틀렸어, 버릴 거야" | 판정은 상한에서만 하며, 모든 판정은 원장 항목입니다. 조용한 폐기는 금지됩니다. |
| "수정이 작았으니 재검토는 건너뛰자" | 검토되지 않은 수정이 회귀가 반영되는 경로입니다. 모든 라운드는 범위가 한정된 재검토로 끝납니다. |
| "검토가 루프를 느리게 해" | 검토 없는 루프는 검증되지 않은 소모일 뿐입니다. 검토는 루프의 브레이크이자 조향입니다. |
| "원장 기록은 오버헤드야" | 압축을 넘어 살아남는 것이 원장입니다. 원장이 없던 컨트롤러는 이미 완료된 태스크 시퀀스 전체를 다시 보냈습니다. |
| "구현자가 자기 검토자를 띄웠으니 공짜 추가 보증이야" | 같은 diff를 검토하는 중복 자리이고, 관문은 태스크 검토입니다. 작업자가 띄운 검토자는 엄격함이 아니라 지적해야 할 결함입니다. |
