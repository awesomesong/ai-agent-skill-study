# pstack 가이드

pstack은 에이전트를 일일이 지시하지 않을 때 가장 잘 작동합니다. 원하는 결과와 완료를 확인할 방법을 말해 주면, `/poteto-mode`가 플레이북을 고르고, 단계마다 필요한 다른 스킬을 실행하고, 증거를 보여 줍니다. 이 가이드는 현실적인 프롬프트로 그 습관을 익히게 해 줍니다.

배울 내용은 다음과 같습니다.

1. [pstack 설정](./01-setup.md). 플러그인을 설치하고 모델을 고릅니다.
2. [`/poteto-mode`로 작업 보내기](./02-poteto-mode.md). 목표를 주고 플레이북이 선택되는 과정을 지켜봅니다.
3. [코드 이해하기](./03-understand.md). 코드를 고치기 전에 읽기 전용 조사를 하고 `/how`, `/why`, `/teach`, `/recall`을 씁니다.
4. [변경 설계하기](./04-design.md). 코드가 굳기 전에 `/architect`, `/arena`, `/swarm`, `/interrogate`, 프로토타입, 계획을 씁니다.
5. [변경 만들고 다듬기](./05-build-and-clean.md). 빌드 플레이북, `/tdd`, `/unslop`, `/no-comments`를 다룹니다.
6. [검증하고 출시하기](./06-verify-and-ship.md). 실제 앱에서 동작을 증명하고, 테스트가 거의 닿지 않는 부분은 형식 검증하고, `/benchmark-checklist`로 수치를 점검한 뒤, 초점이 분명한 PR을 열어 머지될 때까지 끌고 갑니다.
7. [자는 동안 작업 돌리기](./07-overnight.md). 루프를 돌리기 전의 신뢰, 야간 계약, 감사할 수 있는 결정 로그, 에이전트 하나를 넘어 확장되는 프로젝트와 자동화를 다룹니다.
8. [원칙 이름으로 방향 잡기](./08-principles.md). 작업 도중 에이전트의 방향을 바로잡는 24개의 이름입니다.
9. [나에게 맞게 만들기](./09-make-it-yours.md). 나만의 모드, 반복되는 실수를 위한 `/correct`, 스킬 변경을 테스트하는 방법을 다룹니다.
10. [레시피와 함정](./10-recipes-and-pitfalls.md). 복사해서 쓸 프롬프트와 피해야 할 실수를 모았습니다.

처음에는 순서대로 읽으세요. 그다음부터는 각 페이지를 따로 읽어도 됩니다.

막혔거나 어떤 스킬이 맞는지 모르겠다면 질문과 함께 [`/poteto-help`](../../skills/poteto-help/SKILL.md)를 입력하세요.

```text
/poteto-help which skill should i use to review this branch?
```

답을 주고, 보낼 프롬프트를 건네고, 답의 근거가 된 스킬이나 가이드 페이지를 링크해 줍니다. 작업을 직접 시작하지는 않습니다. pstack 실행에는 실제 토큰이 들기 때문에, 준비가 되면 프롬프트를 직접 보내면 됩니다. 이 스킬은 직접 입력할 때만 실행됩니다.

## 하나만 기억한다면

에이전트에게 목표와 그것을 확인할 방법을 자기 말로 주세요.

```text
/poteto-mode the export writes duplicate rows when a retry lands mid-run. repro first, then fix and verify.
```

플레이북 이름이나 스킬 목록을 말할 필요가 없습니다. "repro first"와 확인할 수 있는 결과만 있으면 `/poteto-mode`가 경로를 정하기에 충분합니다. 버그 수정 플레이북을 고르고, 단계를 할 일 목록에 복사하고, 각 단계에 이르면 알맞은 스킬을 호출합니다.

다음: [pstack 설정](./01-setup.md).
