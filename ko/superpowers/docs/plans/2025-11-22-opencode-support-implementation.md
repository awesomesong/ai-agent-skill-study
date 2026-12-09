# OpenCode 지원 구현 계획

> **에이전트 작업자용:** 필수 하위 스킬: 이 계획을 작업 단위로 구현할 때는 superpowers:executing-plans를 사용하세요.

**목표:** 기존 Codex 구현과 핵심 기능을 공유하는 네이티브 JavaScript 플러그인으로 OpenCode.ai에 superpowers 전체 기능을 지원합니다.

**아키텍처:** 공통 스킬 탐색/파싱 로직을 `lib/skills-core.js`로 추출하고, Codex가 이를 쓰도록 리팩터링한 다음, OpenCode의 네이티브 플러그인 API와 커스텀 도구, 세션 훅으로 OpenCode 플러그인을 만듭니다.

**기술 스택:** Node.js, JavaScript, OpenCode Plugin API, Git worktree

---

## 1단계: 공유 핵심 모듈 만들기

### 작업 1: 머리말 파싱 추출

**파일:**
- 생성: `lib/skills-core.js`
- 참고: `.codex/superpowers-codex` (40-74줄)

**1단계: extractFrontmatter 함수를 넣어 lib/skills-core.js 생성**

```javascript
#!/usr/bin/env node

const fs = require('fs');
const path = require('path');

/**
 * 스킬 파일에서 YAML 머리말을 추출합니다.
 * 현재 형식:
 * ---
 * name: skill-name
 * description: Use when [condition] - [what it does]
 * ---
 *
 * @param {string} filePath - SKILL.md 파일 경로
 * @returns {{name: string, description: string}}
 */
function extractFrontmatter(filePath) {
    try {
        const content = fs.readFileSync(filePath, 'utf8');
        const lines = content.split('\n');

        let inFrontmatter = false;
        let name = '';
        let description = '';

        for (const line of lines) {
            if (line.trim() === '---') {
                if (inFrontmatter) break;
                inFrontmatter = true;
                continue;
            }

            if (inFrontmatter) {
                const match = line.match(/^(\w+):\s*(.*)$/);
                if (match) {
                    const [, key, value] = match;
                    switch (key) {
                        case 'name':
                            name = value.trim();
                            break;
                        case 'description':
                            description = value.trim();
                            break;
                    }
                }
            }
        }

        return { name, description };
    } catch (error) {
        return { name: '', description: '' };
    }
}

module.exports = {
    extractFrontmatter
};
```

**2단계: 파일이 만들어졌는지 확인**

실행: `ls -l lib/skills-core.js`
기대 결과: 파일이 존재함

**3단계: 커밋**

```bash
git add lib/skills-core.js
git commit -m "feat: create shared skills core module with frontmatter parser"
```

---

### 작업 2: 스킬 탐색 로직 추출

**파일:**
- 수정: `lib/skills-core.js`
- 참고: `.codex/superpowers-codex` (97-136줄)

**1단계: skills-core.js에 findSkillsInDir 함수 추가**

`module.exports` 앞에 추가합니다.

```javascript
/**
 * 디렉터리에서 모든 SKILL.md 파일을 재귀적으로 찾습니다.
 *
 * @param {string} dir - 탐색할 디렉터리
 * @param {string} sourceType - 네임스페이스용 'personal' 또는 'superpowers'
 * @param {number} maxDepth - 최대 재귀 깊이 (기본값: 3)
 * @returns {Array<{path: string, name: string, description: string, sourceType: string}>}
 */
function findSkillsInDir(dir, sourceType, maxDepth = 3) {
    const skills = [];

    if (!fs.existsSync(dir)) return skills;

    function recurse(currentDir, depth) {
        if (depth > maxDepth) return;

        const entries = fs.readdirSync(currentDir, { withFileTypes: true });

        for (const entry of entries) {
            const fullPath = path.join(currentDir, entry.name);

            if (entry.isDirectory()) {
                // 이 디렉터리에 SKILL.md가 있는지 확인
                const skillFile = path.join(fullPath, 'SKILL.md');
                if (fs.existsSync(skillFile)) {
                    const { name, description } = extractFrontmatter(skillFile);
                    skills.push({
                        path: fullPath,
                        skillFile: skillFile,
                        name: name || entry.name,
                        description: description || '',
                        sourceType: sourceType
                    });
                }

                // 하위 디렉터리로 재귀
                recurse(fullPath, depth + 1);
            }
        }
    }

    recurse(dir, 0);
    return skills;
}
```

**2단계: module.exports 수정**

exports 줄을 다음으로 바꿉니다.

```javascript
module.exports = {
    extractFrontmatter,
    findSkillsInDir
};
```

**3단계: 문법 확인**

실행: `node -c lib/skills-core.js`
기대 결과: 출력 없음 (성공)

**4단계: 커밋**

```bash
git add lib/skills-core.js
git commit -m "feat: add skill discovery function to core module"
```

---

### 작업 3: 스킬 해석 로직 추출

**파일:**
- 수정: `lib/skills-core.js`
- 참고: `.codex/superpowers-codex` (212-280줄)

**1단계: resolveSkillPath 함수 추가**

`module.exports` 앞에 추가합니다.

```javascript
/**
 * 스킬 이름을 파일 경로로 해석하며, 가림(shadowing)을 처리합니다
 * (개인 스킬이 superpowers 스킬을 덮어씀).
 *
 * @param {string} skillName - "superpowers:brainstorming" 또는 "my-skill" 같은 이름
 * @param {string} superpowersDir - superpowers 스킬 디렉터리 경로
 * @param {string} personalDir - 개인 스킬 디렉터리 경로
 * @returns {{skillFile: string, sourceType: string, skillPath: string} | null}
 */
function resolveSkillPath(skillName, superpowersDir, personalDir) {
    // superpowers: 접두사가 있으면 제거
    const forceSuperpowers = skillName.startsWith('superpowers:');
    const actualSkillName = forceSuperpowers ? skillName.replace(/^superpowers:/, '') : skillName;

    // 개인 스킬을 먼저 시도 (명시적으로 superpowers:가 아닌 경우)
    if (!forceSuperpowers && personalDir) {
        const personalPath = path.join(personalDir, actualSkillName);
        const personalSkillFile = path.join(personalPath, 'SKILL.md');
        if (fs.existsSync(personalSkillFile)) {
            return {
                skillFile: personalSkillFile,
                sourceType: 'personal',
                skillPath: actualSkillName
            };
        }
    }

    // superpowers 스킬 시도
    if (superpowersDir) {
        const superpowersPath = path.join(superpowersDir, actualSkillName);
        const superpowersSkillFile = path.join(superpowersPath, 'SKILL.md');
        if (fs.existsSync(superpowersSkillFile)) {
            return {
                skillFile: superpowersSkillFile,
                sourceType: 'superpowers',
                skillPath: actualSkillName
            };
        }
    }

    return null;
}
```

**2단계: module.exports 수정**

```javascript
module.exports = {
    extractFrontmatter,
    findSkillsInDir,
    resolveSkillPath
};
```

**3단계: 문법 확인**

실행: `node -c lib/skills-core.js`
기대 결과: 출력 없음

**4단계: 커밋**

```bash
git add lib/skills-core.js
git commit -m "feat: add skill path resolution with shadowing support"
```

---

### 작업 4: 업데이트 확인 로직 추출

**파일:**
- 수정: `lib/skills-core.js`
- 참고: `.codex/superpowers-codex` (16-38줄)

**1단계: checkForUpdates 함수 추가**

require 아래, 파일 상단에 추가합니다.

```javascript
const { execSync } = require('child_process');
```

`module.exports` 앞에 추가합니다.

```javascript
/**
 * git 저장소에 사용 가능한 업데이트가 있는지 확인합니다.
 *
 * @param {string} repoDir - git 저장소 경로
 * @returns {boolean} - 업데이트가 있으면 true
 */
function checkForUpdates(repoDir) {
    try {
        // 네트워크가 끊겨도 지연되지 않도록 3초 타임아웃으로 빠르게 확인
        const output = execSync('git fetch origin && git status --porcelain=v1 --branch', {
            cwd: repoDir,
            timeout: 3000,
            encoding: 'utf8',
            stdio: 'pipe'
        });

        // git status 출력을 파싱해 뒤처졌는지 확인
        const statusLines = output.split('\n');
        for (const line of statusLines) {
            if (line.startsWith('## ') && line.includes('[behind ')) {
                return true; // 원격보다 뒤처짐
            }
        }
        return false; // 최신 상태
    } catch (error) {
        // 네트워크 끊김, git 오류, 타임아웃 등 - 부트스트랩을 막지 않음
        return false;
    }
}
```

**2단계: module.exports 수정**

```javascript
module.exports = {
    extractFrontmatter,
    findSkillsInDir,
    resolveSkillPath,
    checkForUpdates
};
```

**3단계: 문법 확인**

실행: `node -c lib/skills-core.js`
기대 결과: 출력 없음

**4단계: 커밋**

```bash
git add lib/skills-core.js
git commit -m "feat: add git update checking to core module"
```

---

## 2단계: 공유 핵심을 쓰도록 Codex 리팩터링

### 작업 5: Codex가 공유 핵심을 import하도록 수정

**파일:**
- 수정: `.codex/superpowers-codex` (상단에 import 추가)

**1단계: import 문 추가**

파일 상단의 기존 require 다음(6줄 근처)에 추가합니다.

```javascript
const skillsCore = require('../lib/skills-core');
```

**2단계: 문법 확인**

실행: `node -c .codex/superpowers-codex`
기대 결과: 출력 없음

**3단계: 커밋**

```bash
git add .codex/superpowers-codex
git commit -m "refactor: import shared skills core in codex"
```

---

### 작업 6: extractFrontmatter를 핵심 버전으로 교체

**파일:**
- 수정: `.codex/superpowers-codex` (40-74줄)

**1단계: 로컬 extractFrontmatter 함수 제거**

40-74줄(extractFrontmatter 함수 정의 전체)을 삭제합니다.

**2단계: 모든 extractFrontmatter 호출 수정**

`extractFrontmatter(` 호출을 모두 `skillsCore.extractFrontmatter(`로 찾아 바꿉니다.

해당되는 줄은 대략 90, 310줄입니다.

**3단계: 스크립트가 여전히 동작하는지 확인**

실행: `.codex/superpowers-codex find-skills | head -20`
기대 결과: 스킬 목록이 표시됨

**4단계: 커밋**

```bash
git add .codex/superpowers-codex
git commit -m "refactor: use shared extractFrontmatter in codex"
```

---

### 작업 7: findSkillsInDir를 핵심 버전으로 교체

**파일:**
- 수정: `.codex/superpowers-codex` (대략 97-136줄)

**1단계: 로컬 findSkillsInDir 함수 제거**

`findSkillsInDir` 함수 정의 전체(대략 97-136줄)를 삭제합니다.

**2단계: 모든 findSkillsInDir 호출 수정**

`findSkillsInDir(` 호출을 `skillsCore.findSkillsInDir(`로 바꿉니다.

**3단계: 스크립트가 여전히 동작하는지 확인**

실행: `.codex/superpowers-codex find-skills | head -20`
기대 결과: 스킬 목록이 표시됨

**4단계: 커밋**

```bash
git add .codex/superpowers-codex
git commit -m "refactor: use shared findSkillsInDir in codex"
```

---

### 작업 8: checkForUpdates를 핵심 버전으로 교체

**파일:**
- 수정: `.codex/superpowers-codex` (대략 16-38줄)

**1단계: 로컬 checkForUpdates 함수 제거**

`checkForUpdates` 함수 정의 전체를 삭제합니다.

**2단계: 모든 checkForUpdates 호출 수정**

`checkForUpdates(` 호출을 `skillsCore.checkForUpdates(`로 바꿉니다.

**3단계: 스크립트가 여전히 동작하는지 확인**

실행: `.codex/superpowers-codex bootstrap | head -50`
기대 결과: 부트스트랩 내용이 표시됨

**4단계: 커밋**

```bash
git add .codex/superpowers-codex
git commit -m "refactor: use shared checkForUpdates in codex"
```

---

## 3단계: OpenCode 플러그인 구축

### 작업 9: OpenCode 플러그인 디렉터리 구조 만들기

**파일:**
- 생성: `.opencode/plugin/superpowers.js`

**1단계: 디렉터리 생성**

실행: `mkdir -p .opencode/plugin`

**2단계: 기본 플러그인 파일 생성**

```javascript
#!/usr/bin/env node

/**
 * OpenCode.ai용 Superpowers 플러그인
 *
 * 스킬을 불러오고 찾는 커스텀 도구를 제공하며,
 * 세션 시작 시 자동으로 부트스트랩합니다.
 */

const skillsCore = require('../../lib/skills-core');
const path = require('path');
const fs = require('fs');
const os = require('os');

const homeDir = os.homedir();
const superpowersSkillsDir = path.join(homeDir, '.config/opencode/superpowers/skills');
const personalSkillsDir = path.join(homeDir, '.config/opencode/skills');

/**
 * OpenCode 플러그인 진입점
 */
export const SuperpowersPlugin = async ({ project, client, $, directory, worktree }) => {
  return {
    // 커스텀 도구와 훅은 여기에 들어갑니다
  };
};
```

**3단계: 파일이 만들어졌는지 확인**

실행: `ls -l .opencode/plugin/superpowers.js`
기대 결과: 파일이 존재함

**4단계: 커밋**

```bash
git add .opencode/plugin/superpowers.js
git commit -m "feat: create opencode plugin scaffold"
```

---

### 작업 10: use_skill 도구 구현

**파일:**
- 수정: `.opencode/plugin/superpowers.js`

**1단계: use_skill 도구 구현 추가**

플러그인의 return 문을 다음으로 바꿉니다.

```javascript
export const SuperpowersPlugin = async ({ project, client, $, directory, worktree }) => {
  // 스키마 검증을 위해 zod import
  const { z } = await import('zod');

  return {
    tools: [
      {
        name: 'use_skill',
        description: '특정 스킬을 불러와 읽고 작업의 지침으로 삼습니다. 스킬에는 검증된 워크플로, 필수 절차, 전문가 기법이 담겨 있습니다.',
        schema: z.object({
          skill_name: z.string().describe('불러올 스킬 이름 (예: "superpowers:brainstorming" 또는 "my-custom-skill")')
        }),
        execute: async ({ skill_name }) => {
          // 스킬 경로 해석 (가림 처리: 개인 > superpowers)
          const resolved = skillsCore.resolveSkillPath(
            skill_name,
            superpowersSkillsDir,
            personalSkillsDir
          );

          if (!resolved) {
            return `Error: Skill "${skill_name}" not found.\n\nRun find_skills to see available skills.`;
          }

          // 스킬 내용 읽기
          const fullContent = fs.readFileSync(resolved.skillFile, 'utf8');
          const { name, description } = skillsCore.extractFrontmatter(resolved.skillFile);

          // 머리말 뒤의 내용 추출
          const lines = fullContent.split('\n');
          let inFrontmatter = false;
          let frontmatterEnded = false;
          const contentLines = [];

          for (const line of lines) {
            if (line.trim() === '---') {
              if (inFrontmatter) {
                frontmatterEnded = true;
                continue;
              }
              inFrontmatter = true;
              continue;
            }

            if (frontmatterEnded || !inFrontmatter) {
              contentLines.push(line);
            }
          }

          const content = contentLines.join('\n').trim();
          const skillDirectory = path.dirname(resolved.skillFile);

          // Claude Code의 Skill 도구와 비슷한 형식으로 출력
          return `# ${name || skill_name}
# ${description || ''}
# Supporting tools and docs are in ${skillDirectory}
# ============================================

${content}`;
        }
      }
    ]
  };
};
```

**2단계: 문법 확인**

실행: `node -c .opencode/plugin/superpowers.js`
기대 결과: 출력 없음

**3단계: 커밋**

```bash
git add .opencode/plugin/superpowers.js
git commit -m "feat: implement use_skill tool for opencode"
```

---

### 작업 11: find_skills 도구 구현

**파일:**
- 수정: `.opencode/plugin/superpowers.js`

**1단계: tools 배열에 find_skills 도구 추가**

use_skill 도구 정의 뒤, tools 배열을 닫기 전에 추가합니다.

```javascript
      {
        name: 'find_skills',
        description: 'superpowers와 개인 스킬 라이브러리에서 사용 가능한 모든 스킬을 나열합니다.',
        schema: z.object({}),
        execute: async () => {
          // 두 디렉터리에서 스킬 찾기
          const superpowersSkills = skillsCore.findSkillsInDir(
            superpowersSkillsDir,
            'superpowers',
            3
          );
          const personalSkills = skillsCore.findSkillsInDir(
            personalSkillsDir,
            'personal',
            3
          );

          // 스킬 목록을 합쳐 형식화
          const allSkills = [...personalSkills, ...superpowersSkills];

          if (allSkills.length === 0) {
            return 'No skills found. Install superpowers skills to ~/.config/opencode/superpowers/skills/';
          }

          let output = 'Available skills:\n\n';

          for (const skill of allSkills) {
            const namespace = skill.sourceType === 'personal' ? '' : 'superpowers:';
            const skillName = skill.name || path.basename(skill.path);

            output += `${namespace}${skillName}\n`;
            if (skill.description) {
              output += `  ${skill.description}\n`;
            }
            output += `  Directory: ${skill.path}\n\n`;
          }

          return output;
        }
      }
```

**2단계: 문법 확인**

실행: `node -c .opencode/plugin/superpowers.js`
기대 결과: 출력 없음

**3단계: 커밋**

```bash
git add .opencode/plugin/superpowers.js
git commit -m "feat: implement find_skills tool for opencode"
```

---

### 작업 12: 세션 시작 훅 구현

**파일:**
- 수정: `.opencode/plugin/superpowers.js`

**1단계: session.started 훅 추가**

tools 배열 뒤에 추가합니다.

```javascript
    'session.started': async () => {
      // using-superpowers 스킬 내용 읽기
      const usingSuperpowersPath = skillsCore.resolveSkillPath(
        'using-superpowers',
        superpowersSkillsDir,
        personalSkillsDir
      );

      let usingSuperpowersContent = '';
      if (usingSuperpowersPath) {
        const fullContent = fs.readFileSync(usingSuperpowersPath.skillFile, 'utf8');
        // 머리말 제거
        const lines = fullContent.split('\n');
        let inFrontmatter = false;
        let frontmatterEnded = false;
        const contentLines = [];

        for (const line of lines) {
          if (line.trim() === '---') {
            if (inFrontmatter) {
              frontmatterEnded = true;
              continue;
            }
            inFrontmatter = true;
            continue;
          }

          if (frontmatterEnded || !inFrontmatter) {
            contentLines.push(line);
          }
        }

        usingSuperpowersContent = contentLines.join('\n').trim();
      }

      // 도구 매핑 지침
      const toolMapping = `
**OpenCode용 도구 매핑:**
스킬이 가지고 있지 않은 도구를 언급하면 OpenCode의 대응 도구로 대체하세요.
- \`TodoWrite\` → \`update_plan\` (계획/작업 추적 도구)
- 보조 에이전트를 쓰는 \`Task\` 도구 → OpenCode의 보조 에이전트 시스템 사용 (@mention 구문 또는 자동 위임)
- \`Skill\` 도구 → \`use_skill\` 커스텀 도구 (이미 사용 가능)
- \`Read\`, \`Write\`, \`Edit\`, \`Bash\` → 네이티브 도구 사용

**스킬 디렉터리에는 보조 파일이 들어 있습니다:**
- bash 도구로 실행할 수 있는 스크립트
- 읽을 수 있는 추가 문서
- 해당 스킬 전용 유틸리티와 도우미

**스킬 이름 규칙:**
- Superpowers 스킬: \`superpowers:skill-name\` (~/.config/opencode/superpowers/skills/ 에서)
- 개인 스킬: \`skill-name\` (~/.config/opencode/skills/ 에서)
- 이름이 같으면 개인 스킬이 superpowers 스킬을 덮어씁니다
`;

      // 업데이트 확인 (비차단)
      const hasUpdates = skillsCore.checkForUpdates(
        path.join(homeDir, '.config/opencode/superpowers')
      );

      const updateNotice = hasUpdates ?
        '\n\n⚠️ **업데이트가 있습니다!** superpowers를 업데이트하려면 `cd ~/.config/opencode/superpowers && git pull`을 실행하세요.' :
        '';

      // 세션에 주입할 컨텍스트 반환
      return {
        context: `<EXTREMELY_IMPORTANT>
당신에게는 superpowers가 있습니다.

**아래는 'superpowers:using-superpowers' 스킬의 전체 내용으로, 스킬 사용법을 안내하는 소개입니다. 다른 모든 스킬은 'use_skill' 도구를 사용하세요:**

${usingSuperpowersContent}

${toolMapping}${updateNotice}
</EXTREMELY_IMPORTANT>`
      };
    }
```

**2단계: 문법 확인**

실행: `node -c .opencode/plugin/superpowers.js`
기대 결과: 출력 없음

**3단계: 커밋**

```bash
git add .opencode/plugin/superpowers.js
git commit -m "feat: implement session.started hook for opencode"
```

---

## 4단계: 문서화

### 작업 13: OpenCode 설치 가이드 만들기

**파일:**
- 생성: `.opencode/INSTALL.md`

**1단계: 설치 가이드 생성**

````markdown
# OpenCode용 Superpowers 설치

## 사전 준비

- [OpenCode.ai](https://opencode.ai) 설치
- Node.js 설치
- Git 설치

## 설치 단계

### 1. Superpowers 스킬 설치

```bash
# superpowers 스킬을 OpenCode 설정 디렉터리에 클론
mkdir -p ~/.config/opencode/superpowers
git clone https://github.com/obra/superpowers.git ~/.config/opencode/superpowers
```

### 2. 플러그인 설치

플러그인은 방금 클론한 superpowers 저장소에 포함되어 있습니다.

OpenCode가 다음 위치에서 자동으로 찾습니다.
- `~/.config/opencode/superpowers/.opencode/plugin/superpowers.js`

또는 프로젝트 로컬 플러그인 디렉터리에 링크할 수도 있습니다.

```bash
# OpenCode 프로젝트에서
mkdir -p .opencode/plugin
ln -s ~/.config/opencode/superpowers/.opencode/plugin/superpowers.js .opencode/plugin/superpowers.js
```

### 3. OpenCode 재시작

플러그인을 불러오려면 OpenCode를 재시작하세요. 다음 세션에서 이런 문구가 보일 것입니다.

```
You have superpowers.
```

## 사용법

### 스킬 찾기

`find_skills` 도구로 사용 가능한 모든 스킬을 나열합니다.

```
use find_skills tool
```

### 스킬 불러오기

`use_skill` 도구로 특정 스킬을 불러옵니다.

```
use use_skill tool with skill_name: "superpowers:brainstorming"
```

### 개인 스킬

`~/.config/opencode/skills/`에 나만의 스킬을 만듭니다.

```bash
mkdir -p ~/.config/opencode/skills/my-skill
```

`~/.config/opencode/skills/my-skill/SKILL.md`를 만듭니다.

```markdown
---
name: my-skill
description: Use when [condition] - [what it does]
---

# My Skill

[여기에 스킬 내용]
```

개인 스킬은 이름이 같은 superpowers 스킬을 덮어씁니다.

## 업데이트

```bash
cd ~/.config/opencode/superpowers
git pull
```

## 문제 해결

### 플러그인이 로드되지 않을 때

1. 플러그인 파일이 있는지 확인: `ls ~/.config/opencode/superpowers/.opencode/plugin/superpowers.js`
2. OpenCode 로그에서 오류 확인
3. Node.js가 설치되어 있는지 확인: `node --version`

### 스킬을 찾을 수 없을 때

1. 스킬 디렉터리가 있는지 확인: `ls ~/.config/opencode/superpowers/skills`
2. `find_skills` 도구로 무엇이 발견되는지 확인
3. 파일 구조 확인: 각 스킬에는 `SKILL.md` 파일이 있어야 함

### 도구 매핑 문제

스킬이 가지고 있지 않은 Claude Code 도구를 언급하면:
- `TodoWrite` → `update_plan` 사용
- 보조 에이전트를 쓰는 `Task` → `@mention` 구문으로 OpenCode 보조 에이전트 호출
- `Skill` → `use_skill` 도구 사용
- 파일 작업 → 네이티브 도구 사용

## 도움 받기

- 이슈 보고: https://github.com/obra/superpowers/issues
- 문서: https://github.com/obra/superpowers
````

**2단계: 파일이 만들어졌는지 확인**

실행: `ls -l .opencode/INSTALL.md`
기대 결과: 파일이 존재함

**3단계: 커밋**

```bash
git add .opencode/INSTALL.md
git commit -m "docs: add opencode installation guide"
```

---

### 작업 14: 메인 README 업데이트

**파일:**
- 수정: `README.md`

**1단계: OpenCode 섹션 추가**

지원 플랫폼을 다루는 섹션(파일에서 "Codex"를 검색)을 찾아 그 뒤에 추가합니다.

```markdown
### OpenCode

Superpowers는 네이티브 JavaScript 플러그인을 통해 [OpenCode.ai](https://opencode.ai)에서 동작합니다.

**설치:** [.opencode/INSTALL.md](.opencode/INSTALL.md) 참고

**기능:**
- 커스텀 도구: `use_skill`과 `find_skills`
- 자동 세션 부트스트랩
- 가림(shadowing)을 지원하는 개인 스킬
- 보조 파일과 스크립트 접근
```

**2단계: 형식 확인**

실행: `grep -A 10 "### OpenCode" README.md`
기대 결과: 추가한 섹션이 표시됨

**3단계: 커밋**

```bash
git add README.md
git commit -m "docs: add opencode support to readme"
```

---

### 작업 15: 릴리스 노트 업데이트

**파일:**
- 수정: `RELEASE-NOTES.md`

**1단계: OpenCode 지원 항목 추가**

파일 맨 위(헤더 뒤)에 추가합니다.

```markdown
## [Unreleased]

### Added

- **OpenCode Support**: Native JavaScript plugin for OpenCode.ai
  - Custom tools: `use_skill` and `find_skills`
  - Automatic session bootstrap with tool mapping instructions
  - Shared core module (`lib/skills-core.js`) for code reuse
  - Installation guide in `.opencode/INSTALL.md`

### Changed

- **Refactored Codex Implementation**: Now uses shared `lib/skills-core.js` module
  - Eliminates code duplication between Codex and OpenCode
  - Single source of truth for skill discovery and parsing

---

```

**2단계: 형식 확인**

실행: `head -30 RELEASE-NOTES.md`
기대 결과: 새 섹션이 표시됨

**3단계: 커밋**

```bash
git add RELEASE-NOTES.md
git commit -m "docs: add opencode support to release notes"
```

---

## 5단계: 최종 검증

### 작업 16: Codex가 여전히 동작하는지 테스트

**파일:**
- 테스트: `.codex/superpowers-codex`

**1단계: find-skills 명령 테스트**

실행: `.codex/superpowers-codex find-skills | head -20`
기대 결과: 이름과 설명이 있는 스킬 목록이 표시됨

**2단계: use-skill 명령 테스트**

실행: `.codex/superpowers-codex use-skill superpowers:brainstorming | head -20`
기대 결과: brainstorming 스킬 내용이 표시됨

**3단계: bootstrap 명령 테스트**

실행: `.codex/superpowers-codex bootstrap | head -30`
기대 결과: 지침이 담긴 부트스트랩 내용이 표시됨

**4단계: 모든 테스트가 통과하면 성공을 기록**

커밋은 필요 없습니다. 검증만 하는 단계입니다.

---

### 작업 17: 파일 구조 검증

**파일:**
- 확인: 새 파일이 모두 존재하는지

**1단계: 만든 파일이 모두 있는지 확인**

실행:
```bash
ls -l lib/skills-core.js
ls -l .opencode/plugin/superpowers.js
ls -l .opencode/INSTALL.md
```

기대 결과: 모든 파일이 존재함

**2단계: 디렉터리 구조 확인**

실행: `tree -L 2 .opencode/` (tree가 없으면 `find .opencode -type f`)
기대 결과:
```
.opencode/
├── INSTALL.md
└── plugin/
    └── superpowers.js
```

**3단계: 구조가 맞으면 진행**

커밋은 필요 없습니다. 검증만 하는 단계입니다.

---

### 작업 18: 최종 커밋과 요약

**파일:**
- 확인: `git status`

**1단계: git status 확인**

실행: `git status`
기대 결과: 작업 트리가 깨끗하고 모든 변경이 커밋됨

**2단계: 커밋 로그 검토**

실행: `git log --oneline -20`
기대 결과: 이번 구현의 모든 커밋이 표시됨

**3단계: 완료 요약 문서 작성**

다음을 보여주는 완료 요약을 작성합니다.
- 만든 커밋 총수
- 생성한 파일: `lib/skills-core.js`, `.opencode/plugin/superpowers.js`, `.opencode/INSTALL.md`
- 수정한 파일: `.codex/superpowers-codex`, `README.md`, `RELEASE-NOTES.md`
- 수행한 테스트: Codex 명령 검증
- 다음 단계: 실제 OpenCode 설치본으로 테스트

**4단계: 완료 보고**

사용자에게 요약을 제시하고 다음을 제안합니다.
1. 원격에 푸시
2. PR 생성
3. 실제 OpenCode 설치본으로 테스트 (OpenCode 설치 필요)

---

## 테스트 가이드 (수동 - OpenCode 필요)

다음 단계는 OpenCode 설치가 필요하므로 자동 구현에 포함되지 않습니다.

1. **스킬 설치**: `.opencode/INSTALL.md`를 따릅니다
2. **OpenCode 세션 시작**: 부트스트랩이 나타나는지 확인합니다
3. **find_skills 테스트**: 사용 가능한 모든 스킬이 나열되어야 합니다
4. **use_skill 테스트**: 스킬을 불러와 내용이 나타나는지 확인합니다
5. **보조 파일 테스트**: 스킬 디렉터리 경로에 접근할 수 있는지 확인합니다
6. **개인 스킬 테스트**: 개인 스킬을 만들어 핵심 스킬을 가리는지 확인합니다
7. **도구 매핑 테스트**: TodoWrite → update_plan 매핑이 동작하는지 확인합니다

## 성공 기준

- [ ] 모든 핵심 함수를 갖춘 `lib/skills-core.js` 생성
- [ ] `.codex/superpowers-codex`가 공유 핵심을 쓰도록 리팩터링
- [ ] Codex 명령(find-skills, use-skill, bootstrap)이 여전히 동작
- [ ] 도구와 훅을 갖춘 `.opencode/plugin/superpowers.js` 생성
- [ ] 설치 가이드 생성
- [ ] README와 RELEASE-NOTES 업데이트
- [ ] 모든 변경 커밋
- [ ] 작업 트리가 깨끗함
