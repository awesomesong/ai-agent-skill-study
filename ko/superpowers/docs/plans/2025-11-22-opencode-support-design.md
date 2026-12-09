# OpenCode 지원 설계

**날짜:** 2025-11-22
**작성자:** Bot & Jesse
**상태:** 설계 완료, 구현 대기 중

## 개요

기존 Codex 구현과 핵심 기능을 공유하는 OpenCode 네이티브 플러그인 아키텍처를 사용해 OpenCode.ai에 superpowers 전체 기능을 지원합니다.

## 배경

OpenCode.ai는 Claude Code, Codex와 비슷한 코딩 에이전트입니다. superpowers를 OpenCode로 옮기려던 이전 시도(PR #93, PR #116)는 파일을 복사하는 방식이었습니다. 이 설계는 다른 접근을 취합니다. OpenCode의 JavaScript/TypeScript 플러그인 시스템으로 네이티브 플러그인을 만들고, Codex 구현과 코드를 공유합니다.

### 플랫폼별 주요 차이

- **Claude Code**: Anthropic 네이티브 플러그인 시스템 + 파일 기반 스킬
- **Codex**: 플러그인 시스템 없음 → 부트스트랩 마크다운 + CLI 스크립트
- **OpenCode**: 이벤트 훅과 커스텀 도구 API를 갖춘 JavaScript/TypeScript 플러그인

### OpenCode의 에이전트 시스템

- **기본 에이전트(Primary agents)**: Build(기본값, 전체 권한)와 Plan(제한적, 읽기 전용)
- **보조 에이전트(Subagents)**: General(조사, 검색, 여러 단계 작업)
- **호출 방식**: 기본 에이전트의 자동 위임 또는 수동 `@mention` 구문
- **설정**: `opencode.json` 또는 `~/.config/opencode/agent/`에 커스텀 에이전트 정의

## 아키텍처

### 상위 수준 구조

1. **공유 핵심 모듈** (`lib/skills-core.js`)
   - 스킬 탐색과 파싱에 쓰이는 공통 로직
   - Codex와 OpenCode 구현이 모두 사용

2. **플랫폼별 래퍼**
   - Codex: CLI 스크립트 (`.codex/superpowers-codex`)
   - OpenCode: 플러그인 모듈 (`.opencode/plugin/superpowers.js`)

3. **스킬 디렉터리**
   - 핵심: `~/.config/opencode/superpowers/skills/` (또는 설치된 위치)
   - 개인: `~/.config/opencode/skills/` (핵심 스킬을 가림)

### 코드 재사용 전략

`.codex/superpowers-codex`의 공통 기능을 공유 모듈로 추출합니다.

```javascript
// lib/skills-core.js
module.exports = {
  extractFrontmatter(filePath),      // YAML에서 name + description 파싱
  findSkillsInDir(dir, maxDepth),    // SKILL.md를 재귀적으로 탐색
  findAllSkills(dirs),                // 여러 디렉터리 스캔
  resolveSkillPath(skillName, dirs), // 가림(shadowing) 처리 (개인 > 핵심)
  checkForUpdates(repoDir)           // git fetch/status 확인
};
```

### 스킬 머리말(frontmatter) 형식

현재 형식 (`when_to_use` 필드 없음):

```yaml
---
name: skill-name
description: Use when [condition] - [what it does]; [additional context]
---
```

## OpenCode 플러그인 구현

### 커스텀 도구

**도구 1: `use_skill`**

특정 스킬의 내용을 대화에 불러옵니다 (Claude의 Skill 도구에 해당).

```javascript
{
  name: 'use_skill',
  description: '특정 스킬을 불러와 읽고 작업의 지침으로 삼습니다',
  schema: z.object({
    skill_name: z.string().describe('스킬 이름 (예: "superpowers:brainstorming")')
  }),
  execute: async ({ skill_name }) => {
    const { skillPath, content, frontmatter } = resolveAndReadSkill(skill_name);
    const skillDir = path.dirname(skillPath);

    return `# ${frontmatter.name}
# ${frontmatter.description}
# 보조 도구와 문서는 ${skillDir}에 있습니다
# ============================================

${content}`;
  }
}
```

**도구 2: `find_skills`**

사용 가능한 모든 스킬을 메타데이터와 함께 나열합니다.

```javascript
{
  name: 'find_skills',
  description: '사용 가능한 모든 스킬을 나열합니다',
  schema: z.object({}),
  execute: async () => {
    const skills = discoverAllSkills();
    return skills.map(s =>
      `${s.namespace}:${s.name}
  ${s.description}
  Directory: ${s.directory}
`).join('\n');
  }
}
```

### 세션 시작 훅

새 세션이 시작될 때(`session.started` 이벤트):

1. **using-superpowers 내용 주입**
   - using-superpowers 스킬의 전체 내용
   - 필수 워크플로를 확립

2. **find_skills 자동 실행**
   - 사용 가능한 스킬 전체 목록을 처음부터 표시
   - 각 스킬의 디렉터리 포함

3. **도구 매핑 지침 주입**
   ```markdown
   **OpenCode용 도구 매핑:**
   스킬이 가지고 있지 않은 도구를 언급하면 다음으로 대체하세요.
   - `TodoWrite` → `update_plan`
   - 보조 에이전트를 쓰는 `Task` → OpenCode 보조 에이전트 시스템 사용 (@mention)
   - `Skill` 도구 → `use_skill` 커스텀 도구
   - Read, Write, Edit, Bash → 네이티브 대응 도구

   **스킬 디렉터리에 들어 있는 것:**
   - 보조 스크립트 (bash로 실행)
   - 추가 문서 (read 도구로 읽기)
   - 해당 스킬 전용 유틸리티
   ```

4. **업데이트 확인** (비차단)
   - 타임아웃을 둔 빠른 git fetch
   - 업데이트가 있으면 알림

### 플러그인 구조

```javascript
// .opencode/plugin/superpowers.js
const skillsCore = require('../../lib/skills-core');
const path = require('path');
const fs = require('fs');
const { z } = require('zod');

export const SuperpowersPlugin = async ({ client, directory, $ }) => {
  const superpowersDir = path.join(process.env.HOME, '.config/opencode/superpowers');
  const personalDir = path.join(process.env.HOME, '.config/opencode/skills');

  return {
    'session.started': async () => {
      const usingSuperpowers = await readSkill('using-superpowers');
      const skillsList = await findAllSkills();
      const toolMapping = getToolMappingInstructions();

      return {
        context: `${usingSuperpowers}\n\n${skillsList}\n\n${toolMapping}`
      };
    },

    tools: [
      {
        name: 'use_skill',
        description: '특정 스킬을 불러와 읽습니다',
        schema: z.object({
          skill_name: z.string()
        }),
        execute: async ({ skill_name }) => {
          // skillsCore를 사용한 구현
        }
      },
      {
        name: 'find_skills',
        description: '사용 가능한 모든 스킬을 나열합니다',
        schema: z.object({}),
        execute: async () => {
          // skillsCore를 사용한 구현
        }
      }
    ]
  };
};
```

## 파일 구조

```
superpowers/
├── lib/
│   └── skills-core.js           # 신규: 공유 스킬 로직
├── .codex/
│   ├── superpowers-codex        # 수정: skills-core 사용
│   ├── superpowers-bootstrap.md
│   └── INSTALL.md
├── .opencode/
│   ├── plugin/
│   │   └── superpowers.js       # 신규: OpenCode 플러그인
│   └── INSTALL.md               # 신규: 설치 가이드
└── skills/                       # 변경 없음
```

## 구현 계획

### 1단계: 공유 핵심 리팩터링

1. `lib/skills-core.js` 생성
   - `.codex/superpowers-codex`에서 머리말 파싱 추출
   - 스킬 탐색 로직 추출
   - 경로 해석(가림 포함) 추출
   - `name`과 `description`만 쓰도록 수정 (`when_to_use` 제거)

2. `.codex/superpowers-codex`가 공유 핵심을 쓰도록 수정
   - `../lib/skills-core.js`에서 import
   - 중복 코드 제거
   - CLI 래퍼 로직 유지

3. Codex 구현이 여전히 동작하는지 테스트
   - bootstrap 명령 확인
   - use-skill 명령 확인
   - find-skills 명령 확인

### 2단계: OpenCode 플러그인 구축

1. `.opencode/plugin/superpowers.js` 생성
   - `../../lib/skills-core.js`에서 공유 핵심 import
   - 플러그인 함수 구현
   - 커스텀 도구(use_skill, find_skills) 정의
   - session.started 훅 구현

2. `.opencode/INSTALL.md` 생성
   - 설치 방법
   - 디렉터리 설정
   - 설정 안내

3. OpenCode 구현 테스트
   - 세션 시작 부트스트랩 확인
   - use_skill 도구 동작 확인
   - find_skills 도구 동작 확인
   - 스킬 디렉터리에 접근할 수 있는지 확인

### 3단계: 문서화와 마무리

1. README에 OpenCode 지원 추가
2. 메인 문서에 OpenCode 설치 방법 추가
3. RELEASE-NOTES 업데이트
4. Codex와 OpenCode가 모두 올바르게 동작하는지 테스트

## 다음 단계

1. **격리된 작업 공간 만들기** (git worktree 사용)
   - 브랜치: `feature/opencode-support`

2. **가능한 곳에서는 TDD 따르기**
   - 공유 핵심 함수 테스트
   - 스킬 탐색과 파싱 테스트
   - 두 플랫폼의 통합 테스트

3. **점진적 구현**
   - 1단계: 공유 핵심 리팩터링 + Codex 수정
   - 다음으로 넘어가기 전에 Codex가 여전히 동작하는지 확인
   - 2단계: OpenCode 플러그인 구축
   - 3단계: 문서화와 마무리

4. **테스트 전략**
   - 실제 OpenCode 설치본으로 수동 테스트
   - 스킬 로딩, 디렉터리, 스크립트가 동작하는지 확인
   - Codex와 OpenCode를 나란히 테스트
   - 도구 매핑이 올바르게 동작하는지 확인

5. **PR과 병합**
   - 전체 구현을 담아 PR 생성
   - 깨끗한 환경에서 테스트
   - main에 병합

## 이점

- **코드 재사용**: 스킬 탐색/파싱의 단일 진실 원천
- **유지보수성**: 버그 수정이 두 플랫폼에 모두 적용됨
- **확장성**: 이후 플랫폼(Cursor, Windsurf 등)을 쉽게 추가
- **네이티브 통합**: OpenCode의 플러그인 시스템을 제대로 활용
- **일관성**: 모든 플랫폼에서 같은 스킬 경험
