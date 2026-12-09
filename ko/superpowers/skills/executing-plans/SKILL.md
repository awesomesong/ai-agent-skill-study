---
name: executing-plans
description: 현재 세션에서 구현 계획을 직접 구현자로서 실행할 때 사용합니다. 함께 일하는 사람이 인라인 실행을 택했거나, 보조 에이전트 도구를 쓸 수 없는 경우입니다
---

# 계획 실행하기

계획을 이 세션에서 직접, 작업(task)별로 실행합니다. 작업마다 구현자 보조 에이전트를 두지 않고, 작업마다 검토자를 두지도 않습니다. 마지막에 브랜치 전체에 대해 새로운 컨텍스트에서 한 번 검토합니다.

**인라인으로 하는 이유:** 보조 에이전트 주도 개발은 작업마다 새로운 구현자와 새로운 검토자를 쓰는 비용을 치르며, 각자 코드베이스를 처음부터 다시 읽습니다. 인라인 실행은 하나의 컨텍스트(당신의 것)와 마지막의 검토자 한 명의 비용만 치릅니다. 포기하는 것은 작업마다의 새로운 컨텍스트와 작업마다의 두 번째 시선입니다. 이 스킬은 그 둘이 사 주던 것을 다른 수단으로 유지합니다. 브리프(brief)가 명세이고, 원장(ledger)이 당신의 기억이며, TDD가 작업별 관문이고, 최종 검토자가 두 번째 시선입니다.

**핵심 원칙:** 계획이 이미 생각을 해 두었습니다. 정확히 실행하고, 실패하는 것을 지켜본 뒤 통과하는 테스트로 각 단계를 증명하고, 당신 자신이 잊어버려도 남는 기록을 남기십시오.

**서술:** 도구 호출 사이에는 많아야 짧은 한 줄만 서술합니다. 기록은 원장과 도구 결과가 담습니다.

**연속 실행:** 작업 사이에 함께 일하는 사람에게 확인을 받으려고 멈추지 마십시오. 그들은 비용을 줄이려고 인라인 실행을 택한 것이지, 작업마다 "계속할까요?"에 답하려는 것이 아닙니다. 멈추지 말고 계획의 모든 작업을 실행하십시오.

**멈춤이 아니라 판정(ruling).** 충돌, 모호함, 계획의 결함은 당신이 결정합니다. 명세가 구속력 있는 권위이고, 계획은 그 논거이며, 어느 쪽도 답하지 않는 것은 당신의 판단이 정합니다. 모든 결정을 원장에 `Ruling: <what you decided> — <why> — <what it costs if wrong>`로 기록하고 계속 진행하십시오. 원장에 판정을 남기지 않고 계획에서 벗어나는 것은 몰래 내린 결정입니다.

당신을 멈추게 하는 것은 네 가지뿐이며, 이것들만 해당됩니다. 되돌릴 수 없거나 파괴적인 연산, 보안에 민감한 행동, 이 worktree 밖의 부수 효과로서 관례상 먼저 물어야 하는 것(병합, 공유 브랜치로의 푸시, 게시), 그리고 앞으로 가는 모든 길이 추측일 만큼 망가진 계획입니다. 이런 경우에는 멈추고 묻습니다.

## 사용 시점

- superpowers:writing-plans로 만든 계획이 있고 함께 일하는 사람이 인계 시점에 인라인 실행을 택했다.
- 하네스에 보조 에이전트 도구가 없다(`../using-superpowers/references/`의 플랫폼별 참조를 보십시오). 디스패치를 지어내지 말고, 여기서 계획을 실행하십시오.
- 작업들이 대체로 독립적이다. superpowers:subagent-driven-development와 같은 전제 조건입니다.

완전히 명세된 계획이라면 인라인 실행은 옮겨 적기와 테스트가 됩니다. 중급 세션 모델에서도 잘 돌아가며, 가장 유능한 모델이 비용값을 하는 곳은 이 스킬이 별도로 디스패치하는 최종 검토뿐입니다. 함께 일하는 사람이 인라인을 택할 때 그렇게 알려 주십시오.

함께 일하는 사람이 모든 작업에 검토 관문을 원하거나, 계획이 길어서 뒤쪽 작업이 압축된 컨텍스트에서 돌아가게 될 때는 superpowers:subagent-driven-development를 선호하십시오. 긴 계획에서의 인라인 실행도 여전히 가능합니다. 복구 가능하게 만드는 것이 원장입니다. 다만 마지막 작업들은 당신에게서 가장 적게 얻어 갑니다.

## 절차

```dot
digraph process {
    rankdir=TB;

    subgraph cluster_per_task {
        label="Per Task";
        "task-start: brief + BASE; read the brief" [shape=box];
        "Work the steps in order: TDD, run every verification, read every output" [shape=box];
        "Step output matches plan's Expected?" [shape=diamond];
        "Plan wrong? Rule and ledger. Code wrong? systematic-debugging" [shape=box];
        "Commit as the plan's commit steps say" [shape=box];
        "Completion contract met?" [shape=diamond];
        "task-done: run tests, ledger the result; mark todo complete" [shape=box];
    }

    "Setup: worktree, workspace + ledger, read plan + spec, pre-flight scan" [shape=box];
    "More tasks remain?" [shape=diamond];
    "Final whole-branch review (fresh reviewer if you have one)" [shape=box];
    "Re-grade, then: Critical/Important → ONE fix pass, each fix RED→GREEN + green suite; Minor → ledger" [shape=box];
    "Final review clean: delete this plan's workspace" [shape=box];
    "Use superpowers:finishing-a-development-branch" [shape=box style=filled fillcolor=lightgreen];

    "Setup: worktree, workspace + ledger, read plan + spec, pre-flight scan" -> "task-start: brief + BASE; read the brief";
    "task-start: brief + BASE; read the brief" -> "Work the steps in order: TDD, run every verification, read every output";
    "Work the steps in order: TDD, run every verification, read every output" -> "Step output matches plan's Expected?";
    "Step output matches plan's Expected?" -> "Plan wrong? Rule and ledger. Code wrong? systematic-debugging" [label="no"];
    "Plan wrong? Rule and ledger. Code wrong? systematic-debugging" -> "Work the steps in order: TDD, run every verification, read every output";
    "Step output matches plan's Expected?" -> "Commit as the plan's commit steps say" [label="yes, last step"];
    "Commit as the plan's commit steps say" -> "Completion contract met?";
    "Completion contract met?" -> "Work the steps in order: TDD, run every verification, read every output" [label="no - finish the task"];
    "Completion contract met?" -> "task-done: run tests, ledger the result; mark todo complete" [label="yes"];
    "task-done: run tests, ledger the result; mark todo complete" -> "More tasks remain?";
    "More tasks remain?" -> "task-start: brief + BASE; read the brief" [label="yes"];
    "More tasks remain?" -> "Final whole-branch review (fresh reviewer if you have one)" [label="no"];
    "Final whole-branch review (fresh reviewer if you have one)" -> "Re-grade, then: Critical/Important → ONE fix pass, each fix RED→GREEN + green suite; Minor → ledger";
    "Re-grade, then: Critical/Important → ONE fix pass, each fix RED→GREEN + green suite; Minor → ledger" -> "Final review clean: delete this plan's workspace";
    "Final review clean: delete this plan's workspace" -> "Use superpowers:finishing-a-development-branch";
}
```

## 설정

작업이 격리된 작업 공간에서 이루어지도록 합니다. superpowers:using-git-worktrees를 사용해 하나를 만들거나 기존 것을 검증하십시오. 함께 일하는 사람의 명시적 동의 없이 main/master 브랜치에서 구현을 시작하지 마십시오.

대화 기억은 압축(compaction)을 넘어 살아남지 못합니다. 자기 위치를 잃은 인라인 실행자는 이미 커밋이 존재하는 작업을 다시 구현합니다. 컨트롤러가 그것들을 다시 디스패치하는 것과 같은 실패이며, 그 비용을 당신의 컨텍스트로 치르는 것입니다. 진행 상황은 할 일 목록만이 아니라 원장 파일에 추적하십시오. 하네스의 할 일은 실시간 뷰이고, 원장이 기록입니다.

작업 공간과 원장은 superpowers:subagent-driven-development와 공유됩니다. 같은 디렉터리, 같은 형식이므로, 계획은 도중에 실행자를 바꿀 수 있고 새 실행자는 같은 원장에서 재개합니다.

- 각 계획은 하나의 작업 공간을 소유합니다. 스킬 시작 시, 실행 중인 작업 트리에서 `../subagent-driven-development/scripts/sdd-workspace PLAN_FILE`을 절대 경로로 실행하십시오. 이 계획의 git 무시(ignored) 디렉터리(`<repo-root>/.superpowers/sdd/<plan-basename>/`)를 출력하며, 여기에 이 계획의 모든 산출물(원장, 브리프, 검토 패키지)이 있습니다. 다른 계획의 디렉터리는 읽거나 쓸 대상이 아닙니다.
- 이 계획의 원장이 `<workspace>/progress.md`에 있는지 확인합니다. 첫 줄이 당신의 계획 파일을 지명하고 있다면, `Task <N>: complete` 줄이 있는 작업은 완료된 것이므로 다시 하지 마십시오. 그런 줄이 없는 첫 작업에서 재개합니다. 당신의 컨텍스트가 만든 기억을 더는 갖고 있지 않아도 그 커밋들은 git에 존재합니다. 압축 후에는 자신의 회상보다 원장과 `git log`를 믿으십시오. 첫 줄이 다른 계획 파일을 지명하는 원장은 다른 계획의 진행 상황이므로, 그대로 두고 새로 자신의 것을 시작하십시오.
- 원장은 첫 줄에 자신의 정체를 적어 만듭니다. `# SDD ledger — plan: <plan file path>`.
- `git clean -fdx`는 작업 공간을 파괴합니다(git이 무시하는 임시 공간이므로). 그렇게 되면 `git log`에서 복구하십시오.

계획을 한 번 읽고, 그 맥락과 전역 제약(Global Constraints)을 메모하고, 작업마다 할 일을 하나씩 만듭니다. 계획이 명세(Spec)를 지명하면 그것도 읽습니다. 명세는 계획이 논거를 끌어오는 권위이며, 계획 내부의 충돌은 명세를 기준으로 해결합니다. 도달 가능한 명세가 없는 계획에는 그렇다는 메모를 원장에 남깁니다. 명세 없이 내린 판정은 잠정적입니다.

**필수 하위 스킬:** 지금, 작업 1 전에 superpowers:test-driven-development를 불러옵니다. 아래 모든 작업의 모든 단계를 지배합니다. 단계가 이미 "먼저 실패하는 테스트를 작성하라"고 말하는 계획이라도 그것을 읽는 일이 면제되지는 않습니다.

작업 1 전에, 작업들 사이의 충돌이 있는지 계획을 훑어봅니다. 계획의 Interfaces 블록이 어디를 봐야 하는지 알려 줍니다. 앞선 작업이 만든 것을 소비하는 모든 작업마다 원장에 한 행을 둡니다. 두 작업, 한쪽이 만드는 것과 다른 쪽이 소비하는 것의 대조, 그리고 발견한 것입니다. 아무것도 공유하지 않는 작업에는 행을 두지 않으며, 작업들이 아무것도 공유하지 않는 계획에는 한 줄 `Pre-flight: no shared interfaces`를 둡니다. 행이 드러내는 각 충돌에 대해 명세를 구속력 있는 권위로 삼아 판정하고, 그 행 옆에 판정을 기록한 뒤 작업 1을 시작합니다. 각 작업 자체의 텍스트는 여기서가 아니라 그 브리프를 읽을 때 점검합니다.

## 작업 루프

당신이 출력하는 모든 것과 모든 도구 결과는 세션의 나머지 동안 컨텍스트에 상주합니다. 긴 테스트 출력은 작업 공간의 파일로 리다이렉트하고 그 꼬리 부분만 읽으십시오. 계획 전체가 아니라 브리프를 읽으십시오.

### 1. 작업 가져오기

- 실행 중인 작업 트리에서 이 스킬의 `scripts/task-start PLAN_FILE N`을 절대 경로로 실행합니다. 브리프 경로와 BASE(작업의 범위를 자르는 기준 커밋)를 한 번의 호출로 출력합니다. 설정에서 기억하는 작업을 포함해 모든 작업의 브리프를 읽습니다. 기억하는 것은 요약이며, 브리프에는 정확한 값, 시그니처, 테스트 케이스가 있습니다.
- 그 작업의 할 일을 in_progress로 표시합니다.

모든 도구 호출은 당신의 컨텍스트 전체를 다시 읽는 한 턴입니다. 장부 정리는 작업에 얹어서 합니다. 원장 추가는 커밋과 같은 호출에서 하며, 그 자체만의 호출로 하지 않습니다.

### 2. 단계 수행하기

계획의 단계는 이미 RED-GREEN 순서로 되어 있습니다. 설정 때 불러온 superpowers:test-driven-development 아래에서 그 순서대로 따르십시오. 테스트 단계의 코드는 먼저 쓰고 먼저 실행합니다. 그것이 실패하는 것을 지켜보는 일은 형식이 아니라 하나의 단계입니다. 구현이 존재하기 전에 통과하는 테스트는 그 테스트에 대한 발견 사항입니다.

명령을 실행하는 모든 단계에는 `Expected:` 줄이 있습니다. 명령을 실행하고, 출력을 읽고, 비교하십시오. 결과는 세 가지입니다.

- **일치한다.** 다음 단계로.
- **코드가 틀렸다.** superpowers:systematic-debugging을 사용합니다. 원인을 찾으십시오. 단계의 출력을 맞추려고 증상을 땜질하지 마십시오.
- **계획이 틀렸다.** 단계가 명세와 모순되거나, 앞선 작업의 인터페이스가 이 작업이 소비하는 것과 맞지 않거나, 동작할 수 없는 명령이 있는 경우입니다. 명세를 만족하는 가장 작은 변경으로 판정하고, `Task <N>: Ruling: <finding> — <what you decided and why>`로 원장에 기록하고 계속합니다. 판정은 기억되는 것이 아니라 옮겨지는 것입니다. 같은 인터페이스를 건드리는 이후 작업은 원장에서 그것을 읽습니다.

계획의 커밋 단계가 말하는 대로 커밋합니다. 여러 커밋에 걸치는 작업도 괜찮습니다. BASE는 검토 범위를 자르는 기준이며, 절대 `HEAD~1`이 아닙니다.

### 3. 완료 계약

작업의 원장 줄을 쓰기 전에 다음이 모두 참이어야 하며, 증거는 이 세션에서 나와야 합니다. diff가 맞아 보인다는 추론이 아닙니다.

- 브리프가 지명한 모든 테스트가 존재하고 이 작업 중에 실행되었으며, 출력을 읽었다.
- 작업의 최종 테스트 실행이 통과했다. `task-done`이 바로 그 실행이며, 원장 줄에 명령과 결과를 기록한다.
- 브리프의 모든 `Expected:` 줄을 실제 출력과 비교했다.
- 브리프에서 벗어난 모든 것에 원장의 `Ruling:` 줄이 있다.

**필수 하위 스킬:** superpowers:verification-before-completion이 그 주장을 지배합니다. 어느 하나라도 빠졌다면 그 작업은 완료된 것이 아닙니다. 끝내십시오.

### 4. 작업 완료하기

실행 중인 작업 트리에서 이 스킬의 `scripts/task-done PLAN_FILE N BASE -- <test command>`를 절대 경로로, 브리프가 그 작업 전체를 위해 지명한 테스트 명령과 함께 실행합니다. 테스트를 실행하고, 전체 출력을 작업 공간에 보관하고, 꼬리 부분을 출력하며, 통과한 경우에만 원장에 완료 줄을 덧붙입니다.

`Task <N>: complete (commits <base7>..<head7>, tests: <command> → <result>)`

실패한 실행은 아무것도 기록하지 않으며, 그 작업은 완료된 것이 아닙니다. 기록되면 할 일을 완료로 표시하고 다음 작업을 가져옵니다.

## 최종 검토

실행 중인 작업 트리에서 `../subagent-driven-development/scripts/review-package PLAN_FILE MERGE_BASE HEAD`를 절대 경로로 실행하고(MERGE_BASE = 브랜치가 시작된 커밋, 예: `git merge-base main HEAD`), 그것이 출력하는 파일을 보고 검토합니다.

**보조 에이전트 도구가 있으면:** 사용 가능한 가장 유능한 모델로 검토자를 디스패치합니다. 브랜치 전체 검토는 판단 작업입니다. superpowers:requesting-code-review의 [code-reviewer.md](../requesting-code-review/code-reviewer.md)를 사용하고, 패키지 경로, 계획과 명세 경로, 계획에 Review Focus 섹션이 있으면 그 내용을 그대로(계획의 테스트가 다루지 않는 입력 부류와 실패 모드이며, 검토자가 각각을 의도적으로 점검합니다), 그리고 검토자가 당신이 내린 판단을 가늠할 수 있도록 원장의 `Ruling:` 줄을 가리키는 포인터를 함께 줍니다. 모델을 명시적으로 지정하십시오. 생략된 모델은 세션의 것을 이어받으며, 그것이 가장 유능한 것이 아닐 수 있습니다. 이것이 이 실행 전체가 사는 단 하나의 새로운 컨텍스트입니다. 건너뛰지 말고, 당신 자신이 diff를 읽는 것으로 대체하지도 마십시오.

**보조 에이전트 도구가 없으면:** code-reviewer.md를 읽고, 마지막 작업의 원장 줄 뒤에 별도의 패스로 패키지를 대상으로 그 검토를 직접 수행합니다. 원장에 `Final review: self-review (no subagent tool)`를 쓰고 최종 메시지에서도 그렇게 말하십시오. 작성자 본인의 자체 검토는 새로운 검토자보다 약하며, 병합 전에 그것으로 충분한지는 함께 일하는 사람이 결정합니다.

어느 것에든 조치하기 전에 발견 사항을 분류합니다. 검토자의 심각도 레이블은 조언이고, 관문은 당신의 것입니다. 검토자의 "Declined to judge" 목록도 당신의 것입니다. 그곳의 모든 줄은 계획 충돌과 똑같이 당신이 내리고 원장에 기록하는 판정입니다. `Final: Ruling: <behavior the reviewer set aside> — <what a reasonable person using this software gets, and why that stands or why it is now a finding> — <cost if wrong>`. 먼저 효과를 기준으로 다시 등급을 매기십시오. 명세는 비전 문서이며, 발견 사항의 등급은 그것이 출시되었을 때 이 소프트웨어를 쓰는 합리적인 사람이 겪는 것이지, 명세가 그것을 일으키는 입력을 명시하는지 여부가 아닙니다. 명세가 침묵했다는 이유로 발견 사항을 Minor로 정한 검토자는 효과가 아니라 명세에 등급을 매긴 것입니다. 그다음에:

- **Critical과 Important**는 수정 패스에 들어갑니다.
- **Minor**는 `Final: minor (deferred): <one-liner>`로 원장에, 그리고 최종 메시지의 "Deferred minors" 아래에 기록합니다. Minor는 수정 패스에 들어가지 않으며 판정이 되지도 않습니다. 판정은 충돌에 대한 결정이지, 다듬기 제안을 거절했다는 메모가 아닙니다.

Critical과 Important 발견 사항은 당신이 직접, 한 번의 패스로 고칩니다. 여기서는 당신이 구현자입니다. 각 수정은 두 번째 검토자가 아니라 TDD로 검증합니다. 발견 사항을 재현하는 테스트를 작성하고, 실패하는 것을 지켜보고, 통과시킨 다음, 전체 스위트를 실행합니다. 각각을 원장에 `Final: fixed <finding> — <test name> RED→GREEN, suite <N>/<N>`로 기록합니다. 먼저 실패한 테스트가 없는 수정은 검증된 것이 아닙니다. 패스 후 스위트가 녹색이 아니면 그 패스는 끝난 것이 아닙니다. 재검토를 디스패치하지 마십시오. 그것은 이미 덮는 테스트가 "해결됨"에 답하고 스위트 실행이 "아무것도 깨지 않음"에 답한 diff를 다시 읽는 일일 것입니다.

고치지 않기로 한 발견 사항은 판정이며(`Final: Ruling: <finding> — <why the code stands> — <cost if wrong>`), 판정 목록을 통해 함께 일하는 사람에게 전달됩니다. 두 번째 수정 패스는 없습니다.

## 마무리

무엇이든 삭제하기 전에, `Ruling:`을 포함한 모든 원장 줄을 당신이 내린 순서대로, 각각 틀렸을 때의 비용과 함께 최종 메시지의 "Rulings I made" 아래에 모으고, 모든 `minor (deferred)` 줄을 "Deferred minors" 아래에 모읍니다. 두 목록은 빠짐없어야 합니다. 당신이 함께 일하는 사람을 대신해 내린 결정과 조치하지 않기로 한 발견 사항이 그들에게 도달하는 곳은 당신의 최종 메시지뿐입니다.

최종 검토가 깨끗하고 그 수정들이 커밋되면, 이 계획의 작업 공간 디렉터리를 삭제합니다. 이제 git 이력이 기록입니다. 형제 디렉터리는 다른 계획의 것이므로 그대로 두십시오.

superpowers:finishing-a-development-branch를 사용합니다.

## 흔한 착각 → 바로잡기

| 흔한 착각 | 바로잡기 |
|--------|---------|
| "작업 N이 뭐라고 하는지 기억한다" | 기억하는 것은 요약입니다. 브리프에는 정확한 값이 있습니다. 읽으십시오. |
| "계획의 코드가 맞으니 테스트가 실패하는 걸 지켜보는 건 건너뛰자" | 실패하는 것을 본 적 없는 테스트는 아무것도 증명하지 못합니다. 그것은 하나의 단계입니다. 실행하십시오. |
| "단계마다가 아니라 마지막에 전체 스위트를 돌리겠다" | 단계별 실행이 어느 단계가 망가뜨렸는지 알게 해 줍니다. 작업 끝의 실행은 계약이지 대체물이 아닙니다. |
| "여기서는 계획이 틀렸으니 그냥 옳은 일을 하겠다" | 옳은 일을 하고 판정을 원장에 기록하십시오. 기록되지 않은 이탈은 몰래 내린 결정입니다. |
| "원장 줄은 몇 작업 뒤에 쓰겠다" | 압축은 편리한 순간을 기다려 주지 않습니다. 작업마다 한 줄, 커밋과 같은 메시지에서. |
| "다음 작업 전에 확인을 받자" | 그들은 비용을 줄이려고 인라인을 택했습니다. 진행 확인은 대신 그들의 시간을 씁니다. 네 가지 멈춤만이 당신을 멈추게 합니다. |
| "내 diff를 꼼꼼히 읽었으니 최종 검토자는 중복이다" | 같은 작성자, 같은 사각지대입니다. 검토자는 이 실행이 사는 유일한 새로운 컨텍스트입니다. |
| "변경이 사소했으니 테스트는 통과할 것이다" | "통과할 것"은 증거가 아닙니다. 계약은 명령과 그 출력을 요구합니다. |
| "보조 에이전트는 느리고 비싸니 최종 검토도 건너뛰겠다" | 인라인은 이미 작업별 검토자를 없앴습니다. 브랜치 전체에 대한 한 번의 검토는 상한이 아니라 하한입니다. |
| "검토자가 Minor라고 했으니 Minor다" | 그 레이블은 명세의 침묵에 등급을 매긴 것입니다. 사람이 겪는 것에 등급을 매기십시오. 다시 등급을 매기고, 그다음에 관문을 적용하십시오. |
| "수정이 뻔하니 먼저 실패하는 테스트는 필요 없다" | 실패하는 테스트만이 발견 사항이 진짜였고 이제 사라졌다는 유일한 증거입니다. 그것이 없으면 diff와 희망만 있습니다. |
| "온 김에 Minor도 고치겠다" | 당신이 고치는 모든 Minor는 함께 일하는 사람이 요청하지 않은 테스트, 수정, 스위트 실행입니다. 원장에 기록하십시오. 결정은 함께 일하는 사람이 합니다. |
