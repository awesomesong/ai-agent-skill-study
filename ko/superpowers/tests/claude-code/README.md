# Claude Code 스킬 테스트

Claude Code CLI를 이용한 superpowers 스킬 자동화 테스트입니다.

## 개요

이 테스트 모음은 스킬이 올바르게 로드되는지, 그리고 Claude가 스킬을 기대한 대로 따르는지 검증합니다. 테스트는 Claude Code를 헤드리스 모드(`claude -p`)로 호출하고 동작을 확인합니다.

## 요구 사항

- Claude Code CLI가 설치되어 PATH에 있어야 합니다(`claude --version`이 동작해야 함)
- 로컬 superpowers 플러그인이 설치되어 있어야 합니다(설치 방법은 메인 README 참고)

## 테스트 실행

### 빠른 테스트 전체 실행(권장):
```bash
./run-skill-tests.sh
```

### 통합 테스트 실행(느림, 10~30분):
```bash
./run-skill-tests.sh --integration
```

### 특정 테스트 실행:
```bash
./run-skill-tests.sh --test test-subagent-driven-development.sh
```

### 자세한 출력으로 실행:
```bash
./run-skill-tests.sh --verbose
```

### 타임아웃 지정:
```bash
./run-skill-tests.sh --timeout 1800  # 통합 테스트용 30분
```

## 테스트 구조

### test-helpers.sh
스킬 테스트용 공통 함수입니다.
- `run_claude "prompt" [timeout]` - 프롬프트로 Claude 실행
- `assert_contains output pattern name` - 패턴이 존재하는지 검증
- `assert_not_contains output pattern name` - 패턴이 없는지 검증
- `assert_count output pattern count name` - 정확한 횟수 검증
- `assert_order output pattern_a pattern_b name` - 순서 검증
- `create_test_project` - 임시 테스트 디렉터리 생성
- `create_test_plan project_dir` - 샘플 계획 파일 생성

### 테스트 파일

각 테스트 파일은 다음과 같이 동작합니다.
1. `test-helpers.sh`를 불러옵니다(source)
2. 특정 프롬프트로 Claude Code를 실행합니다
3. 단언문으로 기대한 동작을 검증합니다
4. 성공하면 0을, 실패하면 0이 아닌 값을 반환합니다

## 테스트 예시

```bash
#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/test-helpers.sh"

echo "=== Test: My Skill ==="

# Claude에게 스킬에 대해 질문
output=$(run_claude "What does the my-skill skill do?" 30)

# 응답 검증
assert_contains "$output" "expected behavior" "Skill describes behavior"

echo "=== All tests passed ==="
```

## 현재 테스트

### 빠른 테스트(기본으로 실행)

#### test-subagent-driven-development.sh
스킬 내용과 요구 사항을 테스트합니다(약 2분).
- 스킬 로딩과 접근성
- 워크플로 순서(코드 품질보다 명세 준수가 먼저)
- 자체 검토 요구 사항이 문서화되어 있는지
- 계획 읽기 효율이 문서화되어 있는지
- 명세 준수 검토자의 회의적 태도가 문서화되어 있는지
- 검토 루프가 문서화되어 있는지
- 작업 컨텍스트 제공이 문서화되어 있는지

### 통합 테스트(--integration 플래그 사용)

#### test-subagent-driven-development-integration.sh
전체 워크플로 실행 테스트입니다(약 10~30분).
- Node.js 설정이 있는 실제 테스트 프로젝트를 만듭니다
- 작업 2개짜리 구현 계획을 만듭니다
- subagent-driven-development로 계획을 실행합니다
- 실제 동작을 검증합니다.
  - 계획은 작업마다가 아니라 시작할 때 한 번만 읽습니다
  - 보조 에이전트 프롬프트에 작업 전문이 제공됩니다
  - 보조 에이전트는 보고하기 전에 자체 검토를 수행합니다
  - 코드 품질 검토보다 명세 준수 검토가 먼저 이루어집니다
  - 명세 검토자는 코드를 독립적으로 읽습니다
  - 동작하는 구현이 만들어집니다
  - 테스트가 통과합니다
  - 적절한 git 커밋이 만들어집니다

**테스트하는 것:**
- 워크플로가 실제로 처음부터 끝까지 동작하는지
- 우리의 개선 사항이 실제로 적용되는지
- 보조 에이전트가 스킬을 올바르게 따르는지
- 최종 코드가 동작하고 테스트되었는지

#### test-worktree-native-preference.sh
using-git-worktrees 스킬에 대한 RED-GREEN-REFACTOR 검증입니다(약 5분).
- RED: Step 1a가 없는 스킬 — 에이전트가 `git worktree add`를 사용해야 합니다
- GREEN: Step 1a가 있는 스킬 — 에이전트가 네이티브 EnterWorktree 도구를 사용해야 합니다
- PRESSURE: 이미 `.worktrees/`가 있는 상태에서 긴급 상황 프레이밍을 준 것 외에는 GREEN과 동일합니다
- 훈련 시나리오 `worktree-creation-under-pressure.yaml`은 PRESSURE 단계만 다룹니다

## 새 테스트 추가

1. 새 테스트 파일을 만듭니다: `test-<skill-name>.sh`
2. test-helpers.sh를 불러옵니다(source)
3. `run_claude`와 단언문으로 테스트를 작성합니다
4. `run-skill-tests.sh`의 테스트 목록에 추가합니다
5. 실행 권한을 부여합니다: `chmod +x test-<skill-name>.sh`

## 타임아웃 고려 사항

- 기본 타임아웃: 테스트당 5분
- Claude Code가 응답하는 데 시간이 걸릴 수 있습니다
- 필요하면 `--timeout`으로 조정하세요
- 실행이 길어지지 않도록 테스트는 초점을 좁혀야 합니다

## 실패한 테스트 디버깅

`--verbose`를 쓰면 Claude의 전체 출력을 볼 수 있습니다.
```bash
./run-skill-tests.sh --verbose --test test-subagent-driven-development.sh
```

verbose를 쓰지 않으면 실패한 경우에만 출력이 표시됩니다.

## CI/CD 연동

CI에서 실행하려면:
```bash
# CI 환경에서는 타임아웃을 명시하여 실행
./run-skill-tests.sh --timeout 900

# 종료 코드 0 = 성공, 0이 아님 = 실패
```

## 참고

- 테스트는 전체 실행이 아니라 스킬의 *지침*을 검증합니다
- 전체 워크플로 테스트는 매우 느립니다
- 스킬의 핵심 요구 사항을 검증하는 데 집중하세요
- 테스트는 결정적이어야 합니다
- 구현 세부 사항은 테스트하지 마세요
