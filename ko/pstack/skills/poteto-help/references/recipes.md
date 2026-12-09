# 복사해 둘 만한 프롬프트

실제 경로, 스킬, 완료 확인을 넣어 바꿔 쓰십시오. 격식 없는 말투도 통합니다.

## 이해하기

- `/poteto-mode read <thread>. restate the underlying issue in your own words, in plain english.`
- `/in-your-own-words <long or messy ask>`
- `/sharpen <the prompt you're about to send>`
- `/reframe <what you're building, in your own words>`
- `/poteto-mode investigate why <symptom>. give me what we know, what data you used, and your best hypotheses. don't change any code yet.`
- `use /how to understand <subsystem>. then use /why to find out why it broke recently.`
- `/recall my work on <topic> from last week, then read <issue>.`
- `/teach me why you implemented it this way and not <other way>. what did you trade off?`
- `/poteto-mode take over this branch. read the decision log, find what's done, and continue. don't redo finished work.`

## 만들기

- 버그: `/poteto-mode <symptom>. repro first, then fix and verify.`
- 앱의 버그: `/poteto-mode repro this with /verify-<app>. if it repros on main, fix it and show me a video as proof.`
- 저렴한 테스트가 있는 버그: `/poteto-mode repro <bug> first. if there's a cheap test path, /tdd it. then fix and rerun.`
- 기능: `/poteto-mode add <behavior>. <current output> stays byte-identical. verify both.`
- 리팩터링: `/poteto-mode move <code> into one module, zero behavior change. record the current output first and prove it's unchanged after.`
- 성능: `/poteto-mode <operation> takes <time> on <fixture>. trace it, fix the measured cause, show me before and after.`

## 설계와 계획

- `/poteto-mode prototype a few options for <feature>. take screenshots or videos for me to compare.`
- `/poteto-mode we need <feature>. /architect it first, and answer open questions with prototypes. let me review before proceeding.`
- `/poteto-mode write a tutorial for how i would use <new package> first. then /teach me why it beats the current one.`
- `ask /arena for a second opinion on this thread and our approach.`
- `/poteto-mode turn this design into a plan. small verifiable PRs, each with its own verification steps.`
- `/poteto-mode plan the migration of <library> to <target>. small verifiable PRs. the result must match the original exactly, bugs included.`

## 검토와 출시

- `/interrogate the whole branch, but skeptically. don't change anything yet. no nitpicks unless it's a real bug or regression.` Dropped 목록도 읽으십시오.
- `/no-prose <dir or repo>`는 에이전트가 읽는 마크다운을 감사하고, 강제할 수 있는 규칙은 코드와 린트로 옮기고, 나머지는 블라인드 제거(ablation)로 쳐냅니다.
- `/create-formal-verification-skill prove <property> holds in <module>, even when <steps> interleave or retry.` 해당 코드를 병합하거나 리팩터링한 뒤에는 `/maintain-formal-verification-skill`을 실행합니다.
- `/swarm check every package under <dir> against its check script. one worker per package. one report.`
- `/poteto-mode open the pr. small ordered commits, evidence in the description.`
- `/poteto-mode babysit this pr. get it green.` 상태만 알고 싶을 때는 `/poteto-mode check on pr <number>. anything outstanding?`
- `/poteto-mode land the stack.`

## 자리를 비웠다 돌아올 때

- `/poteto-mode im going to bed. <goal> in a fresh worktree off <base>. done means <checks>. keep a decision log. don't ask me before committing. /loop until done. if you're truly stuck after a few hours, stop and write up why.`
- `/show-me-your-work catch me up on what you did last night.` Attention 절을 먼저 읽으십시오.
- `/ketchup`은 마지막 메시지 이후의 이 대화를 따라잡게 해 주고, 당신의 결정을 기다리는 모든 사안을 나열합니다.
- `/poteto-mode full autopilot on this queue. each item is independent.`
- `/poteto-mode autopilot these changes, but don't merge. i'll land them.`
- `/reflect capture what we learned so the next run doesn't repeat it.` 앞으로의 결정을 바꾸는 수정만 승인하십시오.
- `/bro`는 마지막 답변을 쉬운 말로 다시 풀어 줍니다.
