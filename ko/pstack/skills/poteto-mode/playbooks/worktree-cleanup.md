### 워크트리와 시뮬레이터 정리

1. 스냅샷을 남기고 감사합니다. `df -h /`를 기록한 다음 `scripts/worktree-audit.sh [-b <pr-base-ref>] [repo-path]`를 실행합니다(principle-build-the-lever). `-b`가 없으면 `origin/HEAD`를 기준으로 `MERGED` 여부를 확인하므로, PR이 다른 브랜치를 대상으로 하면 `-b origin/<branch>`를 넘기세요. 경로는 직접 입력하지 않고 `git worktree list`에서 읽습니다. 직접 입력한 `myrepo-worktrees/x`는 `.cursor/worktrees/myrepo/x`에 있는 워크트리를 놓치기 때문입니다(principle-encode-lessons-in-structure). 이 스크립트는 워크트리마다 크기, 경과 시간, 병합 상태, 커밋하지 않은 작업, PR 상태, 그 워크트리를 건드린 가장 최근 채팅을 분류하고 버킷을 제안합니다. 트랜스크립트 스캔은 느리므로 백그라운드로 돌리세요.
2. 버킷은 조언이지 허락이 아닙니다. 고정(pinned)된 채팅과 진행 중인 채팅이 실제 산출물입니다(principle-prove-it-works). 그 집합을 사용자나 사이드바에서 받아 모든 후보와 교차 확인하세요. 이 스크립트가 사용자가 고정해 둔 워크트리를 `safe`로 표시한 적이 있으므로, 고정된 집합이 우선합니다.
3. 삭제 전에 사용 여부를 검증합니다. `verify-recent-chat` 행마다, 그리고 의심스러운 모든 항목에 대해 보조 에이전트를 나누어 보내 트랜스크립트를 읽게 하고, 그 채팅이 고정되었거나 진행 중인지, 어떤 워크트리를 건드리는지 보고하게 하세요(principle-guard-the-context-window, 트랜스크립트는 분량이 큽니다). 고정된 채팅은 백그라운드 보조 에이전트를 통해 형제 워크트리에 arena와 repro 트리를 만들어 내는데, 이름이 사이드바에 한 번도 나오지 않더라도 그것들은 사용 중입니다. 각 보조 에이전트의 추론 수준은 보조 에이전트 절에 따라 작업에 맞게 고르세요.
4. 되돌릴 수 없는 손실 앞에서는 멈춥니다. `wip:N`은 추적 중인 커밋하지 않은 수정 N개입니다. diff를 보여 주고 먼저 결정을 받으세요. 깨끗한 워크트리는 브랜치에서 복구할 수 있지만 커밋하지 않은 작업은 사라지기 때문입니다. `scratch:N`은 추적되지 않는 임시 파일이라 버려도 안전하지만 파일 이름은 밝히세요. 자율성 절에 따라 깨끗하고, 병합되었고, 사용 중이 아니면 진행합니다. `wip`와 사용 중인 것은 멈춥니다.
5. 확정된 집합을 정리합니다. 경로마다 `git worktree remove --force <path>`를 실행합니다. 무시된 빌드 산출물 때문에 디렉터리가 남으면 `rm -rf`로 지운 뒤 `git worktree prune`을 실행합니다. 브랜치 참조는 남으므로 커밋은 사라지지 않습니다. `df -h /`로 확인하고 목록을 다시 확인하세요.
6. 시뮬레이터와 그 밖의 회수 대상. 시뮬레이터는 보통 그다음으로 큰 성과를 줍니다. `xcrun simctl --set testing delete all`(XCTestDevices 복제본), `xcrun simctl delete unavailable`, 그리고 `xcrun simctl runtime list`를 본 뒤 오래된 런타임에 `runtime delete <id>`를 실행합니다. 더 필요하면 Xcode `DerivedData`와 `iOS DeviceSupport`, `~/Library/Application Support/Cursor`(`state.vscdb.backup`, 그리고 워크스페이스로 연 폴더 이름의 `<root>`가 비대해지는 `snapshots/roots/<root>`), 패키지 캐시(pnpm, uv, brew, yarn)가 있습니다. 사용자가 유지하라고 말하지 않은 캐시만 비우세요.

이 플레이북은 실수를 잡아 줄 코드 검토 없이 사용자 상태를 삭제하는 유일한 플레이북이므로, 위의 관문이 곧 검토입니다.

**응답:** 정리 전후의 `df -h /`와 회수한 공간, 정리한 워크트리, 보류한 항목마다 한 줄짜리 이유(어느 채팅이 사용 중인지, 또는 커밋하지 않은 작업)를 적습니다.
