# 최종 검토와 마무리

superpowers:subagent-driven-development의 일부입니다. 계획의 모든 작업이 끝난 상태입니다.

최종 브랜치 전체 검토에도 패키지를 줍니다. 실행 중인 작업 트리에서 `bash scripts/review-package PLAN_FILE MERGE_BASE HEAD`를 절대 경로로 실행하고(MERGE_BASE = 브랜치가 시작된 커밋, 예: `git merge-base main HEAD`), 출력된 경로를 최종 검토 디스패치에 포함하세요. 그러면 최종 검토자가 git 명령으로 브랜치 diff를 다시 도출하지 않고 파일 하나를 읽습니다. 사용 가능한 가장 유능한 모델로 디스패치하고(SKILL.md의 모델 선택 참고), superpowers:requesting-code-review의 [code-reviewer.md](../../requesting-code-review/code-reviewer.md)를 사용하세요. 병합 전에 무엇을 고쳐야 하는지 가려낼 수 있도록 원장의 deferred-minor 줄과 parked 줄을 가리켜 주세요.

최종 브랜치 전체 검토가 발견 사항을 돌려주면, 발견 사항마다 수정자를 두지 말고 전체 발견 사항 목록을 담아 수정 보조 에이전트를 하나만 디스패치하세요. 발견 사항별 수정자는 각자 컨텍스트를 다시 만들고 스위트를 다시 실행합니다. 실제 세션에서는 최종 검토의 수정 단계 비용이 모든 작업의 비용을 합친 것보다 컸습니다. 그런 다음 수정 단계에 대해 범위를 한정한 재검토를 정확히 한 번 실행하세요(수정 범위에 대해 `bash scripts/review-package PLAN_FILE FIX_BASE HEAD`를 작업 트리에서 절대 경로로 실행하고, [re-review-prompt.md](../re-review-prompt.md)를 사용). 남은 발견 사항은 수정 루프의 차단기(references/fix-loop.md)와 같이 판정하세요. 판정을 달아 보류하거나, 결정적인 것에 대해 판정을 내리고 무엇을 결정했는지 원장에 기록합니다. 실행 중인 계획을 멈추는 것은 SKILL.md 맨 위의 네 가지뿐이며, 여기서도 마찬가지입니다. 두 번째 수정 단계는 없습니다. 남은 결정적인 발견 사항은 finishing-a-development-branch가 선택지를 제시할 때 사람 파트너에게 올라갑니다.

### 마무리

무언가를 삭제하기 전에, `Ruling:`이 들어 있는 원장 줄을 모두(사전 점검 판정, 보류한 발견 사항, 차단기 판정 전부) 모아서 최종 메시지의 "내가 내린 판정" 아래에 내린 순서대로 넣고, 각각 틀렸을 때 어떤 비용이 드는지 함께 적으세요. 이 목록은 빠짐없어야 합니다. 원장에 판정이 있으면 목록에도 있어야 합니다. 이 목록은 사람 파트너를 대신해 내린 결정이 그들에게 닿는 유일한 곳입니다. 그들은 이것을 읽고 잘못된 것을 바로잡습니다. 작업 공간과 함께 사라진 판정은 몰래 내린 결정이었던 셈입니다.

최종 브랜치 전체 검토가 깨끗하고 그 수정이 병합되면, 이 계획의 작업 공간을 삭제하세요(`rm -rf <workspace>`). 이제는 git 히스토리가 기록입니다. 형제 디렉터리는 다른 계획의 것이니 그대로 두세요.

superpowers:finishing-a-development-branch를 사용하세요.
