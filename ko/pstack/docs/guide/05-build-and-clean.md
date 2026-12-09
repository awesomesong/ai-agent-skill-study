# 변경을 구축하고 diff 정리하기

구축 플레이북에는 공통된 원칙이 있습니다. 관찰한 것을 말하고, 증거는 플레이북이 요구하게 하는 것입니다. 이 페이지에서는 흔한 구축 작업마다 프롬프트에 무엇을 넣어야 하는지, 그리고 diff를 검토하기 좋게 유지하는 정리 습관을 보여 줍니다.

## 아는 내용으로 각 구축 플레이북에 프롬프트 주기

버그 프롬프트는 증상을 말하고 재현부터 하라고 요청합니다.

```text
/poteto-mode this command emits two records after a retry. repro first, then fix and verify.
```

기능 프롬프트는 동작과 바뀌면 안 되는 것을 말합니다.

```text
/poteto-mode add a --json flag. text output stays byte-identical. verify both forms.
```

리팩터링 프롬프트는 구조를 옮기기 전에 동작을 고정합니다.

```text
/poteto-mode move parsing into one module, zero behavior change. record the current output first and prove it's unchanged after.
```

성능 프롬프트는 인상이 아니라 측정값을 말합니다.

```text
/poteto-mode startup takes 1.8s on this fixture. trace it, fix the measured cause, show me before and after.
```

각각은 해당 플레이북([버그 수정](../../skills/poteto-mode/playbooks/bug-fix.md), [기능](../../skills/poteto-mode/playbooks/feature.md), [리팩터링](../../skills/poteto-mode/playbooks/refactoring.md), [성능 문제](../../skills/poteto-mode/playbooks/perf-issue.md))으로 연결되고, 플레이북이 사용자가 입력하지 않은 단계를 채웁니다. 고치기 전에 재현하고, 구현하기 전에 데이터 형태를 이름 붙이고, 구조를 바꾸기 전에 동작을 고정하고, 최적화하기 전에 프로파일링합니다.

숫자 하나를 꾸준히 개선하고 싶다면 [Hillclimb 플레이북](../../skills/poteto-mode/playbooks/hillclimb.md)이 있습니다. 지표, 목표, 최소 시도 횟수를 주면 고정된 측정 도구로 한 번에 가설 하나씩 반복합니다. 개선된 것은 유지하고 나머지는 모두 되돌립니다.

두 성능 플레이북 모두 자기 숫자에 [`/benchmark-checklist`](../../skills/benchmark-checklist/SKILL.md)를 실행합니다. 성능 문제 플레이북은 기준선과 그 이후의 모든 숫자를 점검하고, Hillclimb는 측정 도구를 고정하기 전에 점검합니다. 직접 입력해야 할 때는 [검증하고 출시하기](./06-verify-and-ship.md#vet-a-measured-number-with-benchmark-checklist)에 나와 있습니다.

수정에 앞서 원인부터 알고 싶을 때가 있습니다. 누수, 유휴 CPU 스핀, 시각적 결함처럼 지금 일어나는 증상에는 [런타임 포렌식 플레이북](../../skills/poteto-mode/playbooks/runtime-forensics.md)이 실행 중인 프로세스를 계측합니다. 이미 캡처한 프로파일이 있다면 [트레이스 포렌식 플레이북](../../skills/poteto-mode/playbooks/trace-forensics.md)이 그 산출물을 읽고 뜨거운 프레임을 소스에 대응시킵니다. 둘 다 수정이 아니라 진단을 돌려줍니다.

```text
/poteto-mode here's a cpuprofile from the slow startup. tell me where the time goes and which source lines own it. no fix yet.
```

## `/tdd`로 실패하는 테스트부터 쓰기

버그에 저렴한 로컬 테스트 경로가 있다면 프롬프트 전체가 두 단어일 수도 있습니다.

```text
/tdd implement
```

맥락이 있으면 그 정도로 충분합니다. [`/tdd`](../../skills/tdd/SKILL.md)는 의도한 이유로 실패하는 가장 작은 테스트를 쓰고, 그다음 수정을 하고, 테스트를 다시 실행합니다. 테스트에 광범위한 하네스 설정이나 깨지기 쉬운 목(mock)이 필요하다면 스킬이 그렇다고 말하고, 가장 가까운 실행 가능한 검사를 대신 씁니다. 실제 명령이 더 강력한 증거인 곳에서 억지로 테스트를 만들지 마세요.

## 이름으로 TypeScript 규칙 불러오기

[`typescript-best-practices`](../../skills/typescript-best-practices/SKILL.md)는 타입 시스템 원칙을 구체적인 규칙으로 바꿉니다. 판별 유니언(discriminated union), 경계에서의 `unknown`, 빠짐없는 변형 처리, 스키마에서 파생한 타입이 그 예입니다. 저절로 로드되지 않으므로 작업이 `.ts`나 `.tsx` 파일을 건드릴 때 `/typescript-best-practices`를 입력하세요.

## 커밋하기 전에 정리하기

[PR 열기 플레이북](../../skills/poteto-mode/playbooks/opening-a-pr.md)은 커밋하기 전에 매번 diff에 `/deslop`을 실행하고, poteto-mode는 PR 설명과 커밋 본문에 [`/unslop`](../../skills/unslop/SKILL.md)을 적용합니다. `/deslop`은 pstack이 아니라 `cursor-team-kit` 플러그인에 들어 있습니다. 없다면 같은 결과를 평범한 말로 요청하세요. 상황을 중계하는 주석, 근거 없는 방어 코드, 죽은 호환성 경로, 관련 없는 수정을 제거해 달라고 하면 됩니다.

산문에는 `/unslop`이 대상과 추가로 있는 규칙을 받습니다.

```text
/unslop the readme changes, no emdashes
```

곧 자기만의 줄임말이 생길 것입니다. 이 스킬은 `unslop that, tighten it` 같은 간략한 프롬프트에서도 의도를 잘 읽어 냅니다.

## `/no-comments`로 주석 걷어내기

주석에는 별도의 정리 단계가 필요하며, 그것을 쓴 에이전트가 해서는 안 됩니다. 작성자는 자기 주석을 사용자가 자기 주석을 두둔하듯 옹호합니다. 그러니 검토 전에 새로운 눈에 맡기세요.

```text
/no-comments the diff
```

[`/no-comments`](../../skills/no-comments/SKILL.md)는 읽기 전용 검토자인 [Comment Sicko](../../agents/comment-sicko.md)를 띄웁니다. 이 검토자에게는 유지해도 되는 짧은 목록이 있습니다. 라이선스 헤더, 공개 API의 문서 주석, 코드가 설명하지 못하는 것을 설명하는 링크, 바꿀 수 없는 외부 의존성 때문에 강제되는 동작입니다. 나머지는 모두 지웁니다. 자기 코드의 의외성에는 그런 예외가 없습니다. 주석은 리팩터링 신호로 돌아오고, `/no-comments`는 받아들인 신호를 근본 원인에서 고칩니다. 주석이 "do not remove" 같은 제약을 주장한다면, 스킬이 그 주장을 타입, 테스트, 린트로 인코딩하자고 제안합니다. 어느 쪽이든 주석은 사라집니다.

역할 분담을 분명히 알아 두세요. `/deslop`은 코드에서, `/unslop`은 산문에서 군더더기를 제거하고, `/no-comments`는 주석을 쓰지 않은 검토자에게 맡깁니다.

**함정:** 정리는 선택 사항인 마무리 손질이 아닙니다. 상황을 중계하는 주석과 방어용 죽은 코드가 있는 diff는 검토자에게 미완성으로 보이고, 불어난 코드는 다음 버그가 숨는 곳입니다. diff가 부풀려졌다고 느껴지면 검토에서 지적받은 뒤가 아니라 커밋하기 전에 `deslop it`이라고 말하세요.

다음: [검증하고 출시하기](./06-verify-and-ship.md).
