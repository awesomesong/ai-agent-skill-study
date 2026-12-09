# 스킬 작성 모범 사례

> 에이전트가 발견하고 성공적으로 사용할 수 있는 효과적인 스킬을 쓰는 방법을 배웁니다.

좋은 스킬은 간결하고, 구조가 잘 잡혀 있으며, 실제 사용으로 테스트되었습니다. 이 가이드는 에이전트가 발견하고 효과적으로 사용할 수 있는 스킬을 쓰도록 돕는 실용적인 작성 결정 사항을 제시합니다.

스킬이 어떻게 동작하는지에 대한 개념적 배경은 [스킬 개요](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)를 참조하십시오.

## 핵심 원칙

### 간결함이 핵심

[컨텍스트 창](https://platform.claude.com/docs/en/build-with-claude/context-windows)은 공공재입니다. 당신의 스킬은 에이전트가 알아야 하는 다른 모든 것과 컨텍스트 창을 공유합니다. 여기에는 다음이 포함됩니다.

* 시스템 프롬프트
* 대화 이력
* 다른 스킬의 메타데이터
* 실제 요청

스킬의 모든 토큰이 즉각적인 비용을 치르는 것은 아닙니다. 시작할 때는 모든 스킬의 메타데이터(이름과 설명)만 미리 로드됩니다. 에이전트는 스킬이 관련될 때만 SKILL.md를 읽고, 추가 파일은 필요할 때만 읽습니다. 그래도 SKILL.md를 간결하게 쓰는 일은 여전히 중요합니다. 에이전트가 이를 로드하는 순간 모든 토큰이 대화 이력 및 다른 컨텍스트와 경쟁하기 때문입니다.

**기본 가정**: 에이전트는 이미 매우 똑똑합니다

에이전트가 아직 모르는 맥락만 추가하십시오. 각 정보를 따져 보십시오.

* "에이전트에게 정말 이 설명이 필요한가?"
* "에이전트가 이것을 안다고 가정해도 되는가?"
* "이 문단이 토큰 비용만큼의 값어치를 하는가?"

**좋은 예: 간결함** (약 50 토큰):

````markdown  theme={null}
## Extract PDF text

Use pdfplumber for text extraction:

```python
import pdfplumber

with pdfplumber.open("file.pdf") as pdf:
    text = pdf.pages[0].extract_text()
```
````

**나쁜 예: 너무 장황함** (약 150 토큰):

```markdown  theme={null}
## Extract PDF text

PDF (Portable Document Format) files are a common file format that contains
text, images, and other content. To extract text from a PDF, you'll need to
use a library. There are many libraries available for PDF processing, but we
recommend pdfplumber because it's easy to use and handles most cases well.
First, you'll need to install it using pip. Then you can use the code below...
```

간결한 버전은 에이전트가 PDF가 무엇인지, 라이브러리가 어떻게 동작하는지 안다고 가정합니다.

### 적절한 자유도 설정

구체성의 수준을 작업의 취약성과 가변성에 맞춥니다.

**높은 자유도** (텍스트 기반 지침):

다음에 사용합니다.

* 여러 접근 방식이 모두 유효할 때
* 결정이 맥락에 따라 달라질 때
* 휴리스틱이 접근 방식을 이끌 때

예시:

```markdown  theme={null}
## Code review process

1. Analyze the code structure and organization
2. Check for potential bugs or edge cases
3. Suggest improvements for readability and maintainability
4. Verify adherence to project conventions
```

**중간 자유도** (의사 코드 또는 매개변수가 있는 스크립트):

다음에 사용합니다.

* 선호하는 패턴이 있을 때
* 어느 정도의 변형이 허용될 때
* 설정이 동작에 영향을 줄 때

예시:

````markdown  theme={null}
## Generate report

Use this template and customize as needed:

```python
def generate_report(data, format="markdown", include_charts=True):
    # Process data
    # Generate output in specified format
    # Optionally include visualizations
```
````

**낮은 자유도** (구체적인 스크립트, 매개변수가 적거나 없음):

다음에 사용합니다.

* 작업이 취약하고 오류가 나기 쉬울 때
* 일관성이 결정적일 때
* 특정 순서를 따라야 할 때

예시:

````markdown  theme={null}
## Database migration

Run exactly this script:

```bash
python scripts/migrate.py --verify --backup
```

Do not modify the command or add additional flags.
````

**비유**: 에이전트를 길을 탐색하는 로봇이라고 생각해 보십시오.

* **양옆이 낭떠러지인 좁은 다리**: 안전하게 나아갈 길이 하나뿐입니다. 구체적인 안전장치와 정확한 지침을 제공합니다(낮은 자유도). 예: 정확한 순서로 실행해야 하는 데이터베이스 마이그레이션.
* **위험이 없는 열린 들판**: 성공으로 가는 길이 많습니다. 대략적인 방향을 주고 에이전트가 최선의 경로를 찾으리라 믿습니다(높은 자유도). 예: 맥락이 최선의 접근 방식을 정하는 코드 검토.

### 사용할 계획인 모든 모델로 테스트

스킬은 모델에 대한 추가 요소로 작동하므로 효과는 기반 모델에 달려 있습니다. 스킬을 사용할 계획인 모든 모델로 테스트하십시오.

**모델별 테스트 고려 사항**:

* **Claude Haiku** (빠르고 경제적): 스킬이 충분한 안내를 제공하는가?
* **Claude Sonnet** (균형형): 스킬이 명확하고 효율적인가?
* **Claude Opus** (강력한 추론): 스킬이 과도하게 설명하지 않는가?

Opus에서 완벽하게 동작하는 것도 Haiku에는 더 많은 세부 사항이 필요할 수 있습니다. 스킬을 여러 모델에서 쓸 계획이라면, 모든 모델에서 잘 동작하는 지침을 목표로 하십시오.

## 스킬 구조

<Note>
  **YAML 머리말**: SKILL.md 머리말에는 두 개의 필드가 필요합니다.

  * `name` - 스킬의 사람이 읽을 수 있는 이름(최대 64자)
  * `description` - 스킬이 무엇을 하고 언제 사용하는지에 대한 한 줄 설명(최대 1024자)

  스킬 구조의 전체 세부 사항은 [스킬 개요](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview#skill-structure)를 참조하십시오.
</Note>

### 이름 짓기 규칙

스킬을 더 쉽게 참조하고 논의하도록 일관된 이름 패턴을 사용하십시오. 스킬 이름에는 **동명사 형태**(동사 + -ing)를 권장합니다. 스킬이 제공하는 활동이나 역량을 분명히 설명하기 때문입니다.

**좋은 이름 예시 (동명사 형태)**:

* "Processing PDFs"
* "Analyzing spreadsheets"
* "Managing databases"
* "Testing code"
* "Writing documentation"

**허용되는 대안**:

* 명사구: "PDF Processing", "Spreadsheet Analysis"
* 행동 중심: "Process PDFs", "Analyze Spreadsheets"

**피할 것**:

* 모호한 이름: "Helper", "Utils", "Tools"
* 지나치게 일반적인 이름: "Documents", "Data", "Files"
* 스킬 모음 안에서 일관되지 않은 패턴

일관된 이름은 다음을 더 쉽게 합니다.

* 문서와 대화에서 스킬 참조하기
* 스킬이 무엇을 하는지 한눈에 이해하기
* 여러 스킬을 정리하고 검색하기
* 전문적이고 응집력 있는 스킬 라이브러리 유지하기

### 효과적인 description 쓰기

`description` 필드는 스킬 발견을 가능하게 하며, 스킬이 무엇을 하는지와 언제 사용하는지를 모두 담아야 합니다.

<Warning>
  **항상 3인칭으로 쓰십시오**. description은 시스템 프롬프트에 주입되며, 일관되지 않은 시점은 발견 문제를 일으킬 수 있습니다.

  * **좋음:** "Processes Excel files and generates reports"
  * **피할 것:** "I can help you process Excel files"
  * **피할 것:** "You can use this to process Excel files"
</Warning>

**구체적으로 쓰고 핵심 용어를 포함하십시오**. 스킬이 무엇을 하는지와, 언제 사용하는지에 대한 구체적인 트리거/맥락을 모두 담으십시오.

스킬마다 description 필드는 정확히 하나입니다. description은 스킬 선택에 결정적입니다. 에이전트는 이를 이용해 100개가 넘을 수도 있는 사용 가능한 스킬 중에서 알맞은 스킬을 고릅니다. description은 에이전트가 이 스킬을 언제 선택해야 하는지 알 만큼 충분한 세부 사항을 제공해야 하며, 구현 세부 사항은 SKILL.md의 나머지 부분이 제공합니다.

효과적인 예시:

**PDF Processing 스킬:**

```yaml  theme={null}
description: Extract text and tables from PDF files, fill forms, merge documents. Use when working with PDF files or when the user mentions PDFs, forms, or document extraction.
```

**Excel Analysis 스킬:**

```yaml  theme={null}
description: Analyze Excel spreadsheets, create pivot tables, generate charts. Use when analyzing Excel files, spreadsheets, tabular data, or .xlsx files.
```

**Git Commit Helper 스킬:**

```yaml  theme={null}
description: Generate descriptive commit messages by analyzing git diffs. Use when the user asks for help writing commit messages or reviewing staged changes.
```

다음과 같은 모호한 description은 피하십시오.

```yaml  theme={null}
description: Helps with documents
```

```yaml  theme={null}
description: Processes data
```

```yaml  theme={null}
description: Does stuff with files
```

### 점진적 공개 패턴

SKILL.md는 온보딩 가이드의 목차처럼, 필요할 때 에이전트를 세부 자료로 안내하는 개요 역할을 합니다. 점진적 공개가 어떻게 동작하는지는 개요의 [스킬이 동작하는 방식](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview#how-skills-work)을 참조하십시오.

**실용적인 지침:**

* 최적의 성능을 위해 SKILL.md 본문을 500줄 미만으로 유지합니다
* 이 한도에 가까워지면 내용을 별도 파일로 나눕니다
* 아래 패턴을 사용해 지침, 코드, 자원을 효과적으로 구성합니다

#### 시각적 개요: 단순함에서 복잡함으로

기본 스킬은 메타데이터와 지침이 담긴 SKILL.md 파일 하나로 시작합니다.

<img src="https://mintcdn.com/anthropic-claude-docs/4Bny2bjzuGBK7o00/images/agent-skills-simple-file.png?fit=max&auto=format&n=4Bny2bjzuGBK7o00&q=85&s=87782ff239b297d9a9e8e1b72ed72db9" alt="Simple SKILL.md file showing YAML frontmatter and markdown body" data-og-width="2048" width="2048" data-og-height="1153" height="1153" data-path="images/agent-skills-simple-file.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/anthropic-claude-docs/4Bny2bjzuGBK7o00/images/agent-skills-simple-file.png?w=280&fit=max&auto=format&n=4Bny2bjzuGBK7o00&q=85&s=c61cc33b6f5855809907f7fda94cd80e 280w, https://mintcdn.com/anthropic-claude-docs/4Bny2bjzuGBK7o00/images/agent-skills-simple-file.png?w=560&fit=max&auto=format&n=4Bny2bjzuGBK7o00&q=85&s=90d2c0c1c76b36e8d485f49e0810dbfd 560w, https://mintcdn.com/anthropic-claude-docs/4Bny2bjzuGBK7o00/images/agent-skills-simple-file.png?w=840&fit=max&auto=format&n=4Bny2bjzuGBK7o00&q=85&s=ad17d231ac7b0bea7e5b4d58fb4aeabb 840w, https://mintcdn.com/anthropic-claude-docs/4Bny2bjzuGBK7o00/images/agent-skills-simple-file.png?w=1100&fit=max&auto=format&n=4Bny2bjzuGBK7o00&q=85&s=f5d0a7a3c668435bb0aee9a3a8f8c329 1100w, https://mintcdn.com/anthropic-claude-docs/4Bny2bjzuGBK7o00/images/agent-skills-simple-file.png?w=1650&fit=max&auto=format&n=4Bny2bjzuGBK7o00&q=85&s=0e927c1af9de5799cfe557d12249f6e6 1650w, https://mintcdn.com/anthropic-claude-docs/4Bny2bjzuGBK7o00/images/agent-skills-simple-file.png?w=2500&fit=max&auto=format&n=4Bny2bjzuGBK7o00&q=85&s=46bbb1a51dd4c8202a470ac8c80a893d 2500w" />

스킬이 커지면 에이전트가 필요할 때만 로드하는 추가 콘텐츠를 묶을 수 있습니다.

<img src="https://mintcdn.com/anthropic-claude-docs/4Bny2bjzuGBK7o00/images/agent-skills-bundling-content.png?fit=max&auto=format&n=4Bny2bjzuGBK7o00&q=85&s=a5e0aa41e3d53985a7e3e43668a33ea3" alt="Bundling additional reference files like reference.md and forms.md." data-og-width="2048" width="2048" data-og-height="1327" height="1327" data-path="images/agent-skills-bundling-content.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/anthropic-claude-docs/4Bny2bjzuGBK7o00/images/agent-skills-bundling-content.png?w=280&fit=max&auto=format&n=4Bny2bjzuGBK7o00&q=85&s=f8a0e73783e99b4a643d79eac86b70a2 280w, https://mintcdn.com/anthropic-claude-docs/4Bny2bjzuGBK7o00/images/agent-skills-bundling-content.png?w=560&fit=max&auto=format&n=4Bny2bjzuGBK7o00&q=85&s=dc510a2a9d3f14359416b706f067904a 560w, https://mintcdn.com/anthropic-claude-docs/4Bny2bjzuGBK7o00/images/agent-skills-bundling-content.png?w=840&fit=max&auto=format&n=4Bny2bjzuGBK7o00&q=85&s=82cd6286c966303f7dd914c28170e385 840w, https://mintcdn.com/anthropic-claude-docs/4Bny2bjzuGBK7o00/images/agent-skills-bundling-content.png?w=1100&fit=max&auto=format&n=4Bny2bjzuGBK7o00&q=85&s=56f3be36c77e4fe4b523df209a6824c6 1100w, https://mintcdn.com/anthropic-claude-docs/4Bny2bjzuGBK7o00/images/agent-skills-bundling-content.png?w=1650&fit=max&auto=format&n=4Bny2bjzuGBK7o00&q=85&s=d22b5161b2075656417d56f41a74f3dd 1650w, https://mintcdn.com/anthropic-claude-docs/4Bny2bjzuGBK7o00/images/agent-skills-bundling-content.png?w=2500&fit=max&auto=format&n=4Bny2bjzuGBK7o00&q=85&s=3dd4bdd6850ffcc96c6c45fcb0acd6eb 2500w" />

전체 스킬 디렉터리 구조는 다음과 같을 수 있습니다.

```
pdf/
├── SKILL.md              # Main instructions (loaded when triggered)
├── FORMS.md              # Form-filling guide (loaded as needed)
├── reference.md          # API reference (loaded as needed)
├── examples.md           # Usage examples (loaded as needed)
└── scripts/
    ├── analyze_form.py   # Utility script (executed, not loaded)
    ├── fill_form.py      # Form filling script
    └── validate.py       # Validation script
```

#### 패턴 1: 참조가 있는 상위 수준 가이드

````markdown  theme={null}
---
name: PDF Processing
description: Extracts text and tables from PDF files, fills forms, and merges documents. Use when working with PDF files or when the user mentions PDFs, forms, or document extraction.
---

# PDF Processing

## Quick start

Extract text with pdfplumber:
```python
import pdfplumber
with pdfplumber.open("file.pdf") as pdf:
    text = pdf.pages[0].extract_text()
```

## Advanced features

**Form filling**: See [FORMS.md](FORMS.md) for complete guide
**API reference**: See [REFERENCE.md](REFERENCE.md) for all methods
**Examples**: See [EXAMPLES.md](EXAMPLES.md) for common patterns
````

에이전트는 FORMS.md, REFERENCE.md, EXAMPLES.md를 필요할 때만 로드합니다.

#### 패턴 2: 도메인별 구성

도메인이 여러 개인 스킬은 관련 없는 컨텍스트를 로드하지 않도록 내용을 도메인별로 구성합니다. 사용자가 영업 지표를 물으면 에이전트는 재무나 마케팅 데이터가 아니라 영업 관련 스키마만 읽으면 됩니다. 이렇게 하면 토큰 사용량이 낮고 컨텍스트가 집중됩니다.

```
bigquery-skill/
├── SKILL.md (overview and navigation)
└── reference/
    ├── finance.md (revenue, billing metrics)
    ├── sales.md (opportunities, pipeline)
    ├── product.md (API usage, features)
    └── marketing.md (campaigns, attribution)
```

````markdown SKILL.md theme={null}
# BigQuery Data Analysis

## Available datasets

**Finance**: Revenue, ARR, billing → See [reference/finance.md](reference/finance.md)
**Sales**: Opportunities, pipeline, accounts → See [reference/sales.md](reference/sales.md)
**Product**: API usage, features, adoption → See [reference/product.md](reference/product.md)
**Marketing**: Campaigns, attribution, email → See [reference/marketing.md](reference/marketing.md)

## Quick search

Find specific metrics using grep:

```bash
grep -i "revenue" reference/finance.md
grep -i "pipeline" reference/sales.md
grep -i "api usage" reference/product.md
```
````

#### 패턴 3: 조건부 세부 사항

기본 내용은 보여 주고, 고급 내용은 링크로 연결합니다.

```markdown  theme={null}
# DOCX Processing

## Creating documents

Use docx-js for new documents. See [DOCX-JS.md](DOCX-JS.md).

## Editing documents

For simple edits, modify the XML directly.

**For tracked changes**: See [REDLINING.md](REDLINING.md)
**For OOXML details**: See [OOXML.md](OOXML.md)
```

에이전트는 사용자가 해당 기능을 필요로 할 때만 REDLINING.md나 OOXML.md를 읽습니다.

### 깊게 중첩된 참조 피하기

참조된 파일이 다시 다른 파일을 참조하면 에이전트가 파일을 부분적으로만 읽을 수 있습니다. 중첩된 참조를 만나면 에이전트가 파일 전체를 읽는 대신 `head -100` 같은 명령으로 내용을 미리 볼 수 있고, 그러면 불완전한 정보를 얻게 됩니다.

**참조는 SKILL.md에서 한 단계 깊이로 유지하십시오**. 에이전트가 필요할 때 파일을 온전히 읽도록 모든 참조 파일은 SKILL.md에서 직접 링크해야 합니다.

**나쁜 예: 너무 깊음**:

```markdown  theme={null}
# SKILL.md
See [advanced.md](advanced.md)...

# advanced.md
See [details.md](details.md)...

# details.md
Here's the actual information...
```

**좋은 예: 한 단계 깊이**:

```markdown  theme={null}
# SKILL.md

**Basic usage**: [instructions in SKILL.md]
**Advanced features**: See [advanced.md](advanced.md)
**API reference**: See [reference.md](reference.md)
**Examples**: See [examples.md](examples.md)
```

### 긴 참조 파일은 목차로 구조화

100줄이 넘는 참조 파일에는 맨 위에 목차를 넣으십시오. 그러면 에이전트가 일부만 읽어 미리 볼 때도 제공되는 정보의 전체 범위를 볼 수 있습니다.

**예시**:

```markdown  theme={null}
# API Reference

## Contents
- Authentication and setup
- Core methods (create, read, update, delete)
- Advanced features (batch operations, webhooks)
- Error handling patterns
- Code examples

## Authentication and setup
...

## Core methods
...
```

에이전트는 그러면 전체 파일을 읽거나 필요에 따라 특정 절로 건너뛸 수 있습니다.

이 파일시스템 기반 아키텍처가 어떻게 점진적 공개를 가능하게 하는지는 아래 고급 절의 [런타임 환경](#런타임-환경) 절을 참조하십시오.

## 워크플로와 피드백 루프

### 복잡한 작업에는 워크플로를 사용

복잡한 작업을 명확하고 순차적인 단계로 나눕니다. 특히 복잡한 워크플로에는 에이전트가 응답에 복사해 두고 진행하면서 체크할 수 있는 체크리스트를 제공합니다.

**예시 1: 조사 종합 워크플로** (코드가 없는 스킬용):

````markdown  theme={null}
## Research synthesis workflow

Copy this checklist and track your progress:

```
Research Progress:
- [ ] Step 1: Read all source documents
- [ ] Step 2: Identify key themes
- [ ] Step 3: Cross-reference claims
- [ ] Step 4: Create structured summary
- [ ] Step 5: Verify citations
```

**Step 1: Read all source documents**

Review each document in the `sources/` directory. Note the main arguments and supporting evidence.

**Step 2: Identify key themes**

Look for patterns across sources. What themes appear repeatedly? Where do sources agree or disagree?

**Step 3: Cross-reference claims**

For each major claim, verify it appears in the source material. Note which source supports each point.

**Step 4: Create structured summary**

Organize findings by theme. Include:
- Main claim
- Supporting evidence from sources
- Conflicting viewpoints (if any)

**Step 5: Verify citations**

Check that every claim references the correct source document. If citations are incomplete, return to Step 3.
````

이 예시는 코드가 필요 없는 분석 작업에 워크플로가 어떻게 적용되는지 보여 줍니다. 체크리스트 패턴은 복잡한 다단계 프로세스라면 무엇에든 잘 맞습니다.

**예시 2: PDF 양식 채우기 워크플로** (코드가 있는 스킬용):

````markdown  theme={null}
## PDF form filling workflow

Copy this checklist and check off items as you complete them:

```
Task Progress:
- [ ] Step 1: Analyze the form (run analyze_form.py)
- [ ] Step 2: Create field mapping (edit fields.json)
- [ ] Step 3: Validate mapping (run validate_fields.py)
- [ ] Step 4: Fill the form (run fill_form.py)
- [ ] Step 5: Verify output (run verify_output.py)
```

**Step 1: Analyze the form**

Run: `python scripts/analyze_form.py input.pdf`

This extracts form fields and their locations, saving to `fields.json`.

**Step 2: Create field mapping**

Edit `fields.json` to add values for each field.

**Step 3: Validate mapping**

Run: `python scripts/validate_fields.py fields.json`

Fix any validation errors before continuing.

**Step 4: Fill the form**

Run: `python scripts/fill_form.py input.pdf fields.json output.pdf`

**Step 5: Verify output**

Run: `python scripts/verify_output.py output.pdf`

If verification fails, return to Step 2.
````

명확한 단계는 에이전트가 중요한 검증을 건너뛰지 못하게 합니다. 체크리스트는 당신과 에이전트 모두가 다단계 워크플로의 진행 상황을 추적하도록 돕습니다.

### 피드백 루프 구현

**흔한 패턴**: 검증기 실행 → 오류 수정 → 반복

이 패턴은 출력 품질을 크게 높입니다.

**예시 1: 스타일 가이드 준수** (코드가 없는 스킬용):

```markdown  theme={null}
## Content review process

1. Draft your content following the guidelines in STYLE_GUIDE.md
2. Review against the checklist:
   - Check terminology consistency
   - Verify examples follow the standard format
   - Confirm all required sections are present
3. If issues found:
   - Note each issue with specific section reference
   - Revise the content
   - Review the checklist again
4. Only proceed when all requirements are met
5. Finalize and save the document
```

이는 스크립트 대신 참조 문서를 사용하는 검증 루프 패턴을 보여 줍니다. "검증기"는 STYLE\_GUIDE.md이며, 에이전트는 읽고 비교하는 방식으로 점검을 수행합니다.

**예시 2: 문서 편집 프로세스** (코드가 있는 스킬용):

```markdown  theme={null}
## Document editing process

1. Make your edits to `word/document.xml`
2. **Validate immediately**: `python ooxml/scripts/validate.py unpacked_dir/`
3. If validation fails:
   - Review the error message carefully
   - Fix the issues in the XML
   - Run validation again
4. **Only proceed when validation passes**
5. Rebuild: `python ooxml/scripts/pack.py unpacked_dir/ output.docx`
6. Test the output document
```

검증 루프는 오류를 일찍 잡아냅니다.

## 콘텐츠 지침

### 시간에 민감한 정보 피하기

곧 낡아 버릴 정보를 넣지 마십시오.

**나쁜 예: 시간에 민감함** (틀린 내용이 됨):

```markdown  theme={null}
If you're doing this before August 2025, use the old API.
After August 2025, use the new API.
```

**좋은 예** ("옛 패턴" 절을 사용):

```markdown  theme={null}
## Current method

Use the v2 API endpoint: `api.example.com/v2/messages`

## Old patterns

<details>
<summary>Legacy v1 API (deprecated 2025-08)</summary>

The v1 API used: `api.example.com/v1/messages`

This endpoint is no longer supported.
</details>
```

옛 패턴 절은 본문을 어지럽히지 않고 역사적 맥락을 제공합니다.

### 일관된 용어 사용

용어 하나를 골라 스킬 전체에서 사용하십시오.

**좋음 - 일관됨**:

* 항상 "API endpoint"
* 항상 "field"
* 항상 "extract"

**나쁨 - 일관되지 않음**:

* "API endpoint", "URL", "API route", "path"를 섞어 씀
* "field", "box", "element", "control"을 섞어 씀
* "extract", "pull", "get", "retrieve"를 섞어 씀

일관성은 에이전트가 지침을 이해하고 따르도록 돕습니다.

## 흔한 패턴

### 템플릿 패턴

출력 형식의 템플릿을 제공합니다. 엄격함의 수준을 필요에 맞춥니다.

**엄격한 요구 사항**(API 응답이나 데이터 형식 등)의 경우:

````markdown  theme={null}
## Report structure

ALWAYS use this exact template structure:

```markdown
# [Analysis Title]

## Executive summary
[One-paragraph overview of key findings]

## Key findings
- Finding 1 with supporting data
- Finding 2 with supporting data
- Finding 3 with supporting data

## Recommendations
1. Specific actionable recommendation
2. Specific actionable recommendation
```
````

**유연한 안내**(적응이 유용한 경우)의 경우:

````markdown  theme={null}
## Report structure

Here is a sensible default format, but use your best judgment based on the analysis:

```markdown
# [Analysis Title]

## Executive summary
[Overview]

## Key findings
[Adapt sections based on what you discover]

## Recommendations
[Tailor to the specific context]
```

Adjust sections as needed for the specific analysis type.
````

### 예시 패턴

출력 품질이 예시를 보는 데 달려 있는 스킬에는 일반적인 프롬프팅처럼 입력/출력 쌍을 제공합니다.

````markdown  theme={null}
## Commit message format

Generate commit messages following these examples:

**Example 1:**
Input: Added user authentication with JWT tokens
Output:
```
feat(auth): implement JWT-based authentication

Add login endpoint and token validation middleware
```

**Example 2:**
Input: Fixed bug where dates displayed incorrectly in reports
Output:
```
fix(reports): correct date formatting in timezone conversion

Use UTC timestamps consistently across report generation
```

**Example 3:**
Input: Updated dependencies and refactored error handling
Output:
```
chore: update dependencies and refactor error handling

- Upgrade lodash to 4.17.21
- Standardize error response format across endpoints
```

Follow this style: type(scope): brief description, then detailed explanation.
````

예시는 설명만 있을 때보다 원하는 스타일과 세부 수준을 에이전트가 더 분명하게 이해하도록 돕습니다.

### 조건부 워크플로 패턴

에이전트가 결정 지점을 거치도록 안내합니다.

```markdown  theme={null}
## Document modification workflow

1. Determine the modification type:

   **Creating new content?** → Follow "Creation workflow" below
   **Editing existing content?** → Follow "Editing workflow" below

2. Creation workflow:
   - Use docx-js library
   - Build document from scratch
   - Export to .docx format

3. Editing workflow:
   - Unpack existing document
   - Modify XML directly
   - Validate after each change
   - Repack when complete
```

<Tip>
  워크플로가 크거나 단계가 많아 복잡해지면 별도 파일로 옮기고, 에이전트에게 당면한 작업에 맞는 파일을 읽으라고 안내하는 것을 고려하십시오.
</Tip>

## 평가와 반복

### 평가를 먼저 만들기

**방대한 문서를 쓰기 전에 평가를 만드십시오.** 그래야 스킬이 상상한 문제를 문서화하는 것이 아니라 실제 문제를 해결하게 됩니다.

**평가 주도 개발:**

1. **공백 식별**: 스킬 없이 대표적인 작업에서 에이전트를 실행합니다. 구체적인 실패나 빠진 맥락을 기록합니다
2. **평가 작성**: 이 공백을 테스트하는 시나리오 세 개를 만듭니다
3. **기준선 설정**: 스킬 없이 에이전트의 성능을 측정합니다
4. **최소한의 지침 작성**: 공백을 메우고 평가를 통과하는 데 딱 필요한 만큼의 내용만 만듭니다
5. **반복**: 평가를 실행하고, 기준선과 비교하고, 다듬습니다

이 접근 방식은 결코 현실화되지 않을 수도 있는 요구 사항을 예측하는 대신 실제 문제를 해결하도록 보장합니다.

**평가 구조**:

```json  theme={null}
{
  "skills": ["pdf-processing"],
  "query": "Extract all text from this PDF file and save it to output.txt",
  "files": ["test-files/document.pdf"],
  "expected_behavior": [
    "Successfully reads the PDF file using an appropriate PDF processing library or command-line tool",
    "Extracts text content from all pages in the document without missing any pages",
    "Saves the extracted text to a file named output.txt in a clear, readable format"
  ]
}
```

<Note>
  이 예시는 간단한 테스트 루브릭을 갖춘 데이터 기반 평가를 보여 줍니다. 현재 이러한 평가를 실행하는 내장 방법은 제공하지 않습니다. 사용자가 자체 평가 시스템을 만들 수 있습니다. 평가는 스킬의 효과를 측정하는 기준의 원천입니다.
</Note>

### 에이전트와 함께 스킬을 반복적으로 개발

가장 효과적인 스킬 개발 프로세스에는 에이전트 자신이 참여합니다. 한 인스턴스("에이전트 A")와 함께 다른 인스턴스("에이전트 B")가 사용할 스킬을 만듭니다. 에이전트 A는 지침을 설계하고 다듬도록 돕고, 에이전트 B는 실제 작업에서 그것을 테스트합니다. 기반 모델이 효과적인 에이전트 지침을 쓰는 방법과 에이전트에게 필요한 정보가 무엇인지를 모두 이해하기 때문에 이 방법이 효과가 있습니다.

**새 스킬 만들기:**

1. **스킬 없이 작업 완료**: 일반적인 프롬프팅으로 에이전트 A와 함께 문제를 풉니다. 작업하는 동안 자연스럽게 맥락을 제공하고, 선호를 설명하고, 절차 지식을 공유하게 됩니다. 어떤 정보를 반복해서 제공하는지 눈여겨보십시오.

2. **재사용 가능한 패턴 식별**: 작업을 마친 뒤, 제공한 맥락 중 비슷한 미래 작업에 유용할 것을 식별합니다.

   **예시**: BigQuery 분석을 했다면 테이블 이름, 필드 정의, 필터링 규칙("테스트 계정은 항상 제외" 같은 것), 흔한 쿼리 패턴을 제공했을 수 있습니다.

3. **에이전트 A에게 스킬 만들기를 요청**: "방금 쓴 이 BigQuery 분석 패턴을 담은 스킬을 만들어 줘. 테이블 스키마, 이름 규칙, 테스트 계정을 필터링하는 규칙을 포함해 줘."

   <Tip>
     최신 에이전트는 스킬 형식과 구조를 본래부터 이해합니다. 스킬 만들기를 돕게 하려고 특별한 시스템 프롬프트나 "스킬 쓰기" 스킬이 필요하지 않습니다. 에이전트에게 스킬을 만들어 달라고 요청하기만 하면, 알맞은 머리말과 본문을 갖춘 제대로 구조화된 SKILL.md 내용을 생성합니다.
   </Tip>

4. **간결함 검토**: 에이전트 A가 불필요한 설명을 추가하지 않았는지 확인합니다. 이렇게 요청합니다. "승률이 무슨 뜻인지에 대한 설명은 빼 줘. 에이전트는 이미 알아."

5. **정보 구조 개선**: 에이전트 A에게 내용을 더 효과적으로 구성해 달라고 요청합니다. 예: "테이블 스키마는 별도의 참조 파일에 두도록 정리해 줘. 나중에 테이블을 더 추가할 수도 있어."

6. **비슷한 작업으로 테스트**: 관련된 사용 사례에서 에이전트 B(스킬이 로드된 새 인스턴스)로 스킬을 사용합니다. 에이전트 B가 올바른 정보를 찾는지, 규칙을 정확히 적용하는지, 작업을 성공적으로 처리하는지 관찰합니다.

7. **관찰에 따라 반복**: 에이전트 B가 어려워하거나 무언가를 놓치면 구체적인 내용을 들고 에이전트 A에게 돌아갑니다. "에이전트가 이 스킬을 쓸 때 4분기 날짜 필터링을 잊었어. 날짜 필터링 패턴에 대한 절을 추가해야 할까?"

**기존 스킬 반복 개선:**

스킬을 개선할 때도 같은 계층 패턴이 이어집니다. 다음을 번갈아 합니다.

* **에이전트 A와 작업** (스킬을 다듬도록 돕는 전문가)
* **에이전트 B로 테스트** (실제 작업을 수행하려고 스킬을 사용하는 에이전트)
* **에이전트 B의 행동을 관찰**하고 통찰을 에이전트 A에게 가져가기

1. **실제 워크플로에서 스킬 사용**: (스킬이 로드된) 에이전트 B에게 테스트 시나리오가 아니라 실제 작업을 줍니다

2. **에이전트 B의 행동 관찰**: 어디서 어려워하고, 성공하고, 예상 밖의 선택을 하는지 기록합니다

   **관찰 예시**: "에이전트 B에게 지역별 영업 보고서를 요청했더니, 스킬에 이 규칙이 적혀 있는데도 쿼리를 쓰면서 테스트 계정을 걸러내는 것을 잊었다."

3. **개선을 위해 에이전트 A에게 돌아가기**: 현재 SKILL.md를 공유하고 관찰한 내용을 설명합니다. 이렇게 요청합니다. "지역 보고서를 요청했을 때 에이전트 B가 테스트 계정 필터링을 잊은 걸 봤어. 스킬에 필터링이 언급되어 있는데, 아마 충분히 눈에 띄지 않는 걸까?"

4. **에이전트 A의 제안 검토**: 에이전트 A는 규칙이 더 눈에 띄도록 재구성하거나, "always filter" 대신 "MUST filter" 같은 더 강한 표현을 쓰거나, 워크플로 절을 재구조화하라고 제안할 수 있습니다.

5. **변경 적용과 테스트**: 에이전트 A의 개선안으로 스킬을 업데이트한 뒤, 비슷한 요청으로 에이전트 B로 다시 테스트합니다

6. **사용에 따라 반복**: 새로운 시나리오를 만날 때마다 이 관찰-개선-테스트 사이클을 이어 갑니다. 매 반복은 가정이 아니라 실제 에이전트 행동에 바탕을 두고 스킬을 개선합니다.

**팀 피드백 수집:**

1. 동료와 스킬을 공유하고 그들의 사용 방식을 관찰합니다
2. 이렇게 묻습니다. 스킬이 기대한 때 활성화되는가? 지침이 명확한가? 빠진 것은 무엇인가?
3. 자신의 사용 패턴에서 생기는 사각지대를 메우도록 피드백을 반영합니다

**이 접근 방식이 효과적인 이유**: 에이전트 A는 에이전트의 요구를 이해하고, 당신은 도메인 전문성을 제공하며, 에이전트 B는 실제 사용을 통해 공백을 드러내고, 반복적인 개선은 가정이 아니라 관찰된 행동에 바탕을 두고 스킬을 개선합니다.

### 에이전트가 스킬을 탐색하는 방식 관찰

스킬을 반복 개선하면서, 에이전트가 실제로 스킬을 어떻게 사용하는지 주의 깊게 보십시오. 다음을 살핍니다.

* **예상치 못한 탐색 경로**: 에이전트가 예상하지 못한 순서로 파일을 읽는가? 구조가 생각만큼 직관적이지 않다는 신호일 수 있습니다
* **놓친 연결**: 에이전트가 중요한 파일로 가는 참조를 따라가지 못하는가? 링크를 더 명시적이거나 눈에 띄게 만들어야 할 수 있습니다
* **특정 절에 대한 과도한 의존**: 에이전트가 같은 파일을 반복해서 읽는다면, 그 내용을 메인 SKILL.md에 넣어야 하는지 고려하십시오
* **무시되는 내용**: 에이전트가 묶어 둔 파일에 한 번도 접근하지 않는다면, 그 파일이 불필요하거나 메인 지침에서 제대로 안내되지 않은 것일 수 있습니다

가정이 아니라 이런 관찰에 따라 반복하십시오. 스킬 메타데이터의 'name'과 'description'은 특히 중요합니다. 에이전트는 현재 작업에 대응해 스킬을 발동할지 정할 때 이를 사용합니다. 스킬이 무엇을 하는지, 언제 사용해야 하는지 분명히 설명하도록 하십시오.

## 피해야 할 안티패턴

### Windows 스타일 경로 피하기

Windows에서도 파일 경로에는 항상 슬래시를 사용하십시오.

* ✓ **좋음**: `scripts/helper.py`, `reference/guide.md`
* ✗ **피할 것**: `scripts\helper.py`, `reference\guide.md`

Unix 스타일 경로는 모든 플랫폼에서 동작하지만, Windows 스타일 경로는 Unix 시스템에서 오류를 일으킵니다.

### 너무 많은 선택지 제시 피하기

꼭 필요하지 않다면 여러 접근 방식을 제시하지 마십시오.

````markdown  theme={null}
**Bad example: Too many choices** (confusing):
"You can use pypdf, or pdfplumber, or PyMuPDF, or pdf2image, or..."

**Good example: Provide a default** (with escape hatch):
"Use pdfplumber for text extraction:
```python
import pdfplumber
```

For scanned PDFs requiring OCR, use pdf2image with pytesseract instead."
````

## 고급: 실행 가능한 코드가 있는 스킬

아래 절은 실행 가능한 스크립트가 있는 스킬에 초점을 맞춥니다. 스킬이 마크다운 지침만 사용한다면 [효과적인 스킬 체크리스트](#효과적인-스킬-체크리스트)로 건너뛰십시오.

### 에이전트에게 떠넘기지 말고 해결하기

스킬용 스크립트를 쓸 때는 오류 상황을 에이전트에게 떠넘기지 말고 직접 처리하십시오.

**좋은 예: 오류를 명시적으로 처리**:

```python  theme={null}
def process_file(path):
    """Process a file, creating it if it doesn't exist."""
    try:
        with open(path) as f:
            return f.read()
    except FileNotFoundError:
        # Create file with default content instead of failing
        print(f"File {path} not found, creating default")
        with open(path, 'w') as f:
            f.write('')
        return ''
    except PermissionError:
        # Provide alternative instead of failing
        print(f"Cannot access {path}, using default")
        return ''
```

**나쁜 예: 에이전트에게 떠넘김**:

```python  theme={null}
def process_file(path):
    # Just fail and let the agent figure it out
    return open(path).read()
```

설정 매개변수도 "부두 상수(voodoo constants)"(Ousterhout의 법칙)를 피하도록 정당화하고 문서화해야 합니다. 올바른 값을 당신도 모른다면, 에이전트가 어떻게 정하겠습니까?

**좋은 예: 스스로 설명함**:

```python  theme={null}
# HTTP requests typically complete within 30 seconds
# Longer timeout accounts for slow connections
REQUEST_TIMEOUT = 30

# Three retries balances reliability vs speed
# Most intermittent failures resolve by the second retry
MAX_RETRIES = 3
```

**나쁜 예: 매직 넘버**:

```python  theme={null}
TIMEOUT = 47  # Why 47?
RETRIES = 5   # Why 5?
```

### 유틸리티 스크립트 제공

에이전트가 스크립트를 직접 쓸 수 있더라도, 미리 만든 스크립트에는 장점이 있습니다.

**유틸리티 스크립트의 이점**:

* 생성된 코드보다 더 신뢰할 수 있음
* 토큰 절약(코드를 컨텍스트에 넣을 필요 없음)
* 시간 절약(코드 생성이 필요 없음)
* 사용할 때마다 일관성 보장

<img src="https://mintcdn.com/anthropic-claude-docs/4Bny2bjzuGBK7o00/images/agent-skills-executable-scripts.png?fit=max&auto=format&n=4Bny2bjzuGBK7o00&q=85&s=4bbc45f2c2e0bee9f2f0d5da669bad00" alt="Bundling executable scripts alongside instruction files" data-og-width="2048" width="2048" data-og-height="1154" height="1154" data-path="images/agent-skills-executable-scripts.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/anthropic-claude-docs/4Bny2bjzuGBK7o00/images/agent-skills-executable-scripts.png?w=280&fit=max&auto=format&n=4Bny2bjzuGBK7o00&q=85&s=9a04e6535a8467bfeea492e517de389f 280w, https://mintcdn.com/anthropic-claude-docs/4Bny2bjzuGBK7o00/images/agent-skills-executable-scripts.png?w=560&fit=max&auto=format&n=4Bny2bjzuGBK7o00&q=85&s=e49333ad90141af17c0d7651cca7216b 560w, https://mintcdn.com/anthropic-claude-docs/4Bny2bjzuGBK7o00/images/agent-skills-executable-scripts.png?w=840&fit=max&auto=format&n=4Bny2bjzuGBK7o00&q=85&s=954265a5df52223d6572b6214168c428 840w, https://mintcdn.com/anthropic-claude-docs/4Bny2bjzuGBK7o00/images/agent-skills-executable-scripts.png?w=1100&fit=max&auto=format&n=4Bny2bjzuGBK7o00&q=85&s=2ff7a2d8f2a83ee8af132b29f10150fd 1100w, https://mintcdn.com/anthropic-claude-docs/4Bny2bjzuGBK7o00/images/agent-skills-executable-scripts.png?w=1650&fit=max&auto=format&n=4Bny2bjzuGBK7o00&q=85&s=48ab96245e04077f4d15e9170e081cfb 1650w, https://mintcdn.com/anthropic-claude-docs/4Bny2bjzuGBK7o00/images/agent-skills-executable-scripts.png?w=2500&fit=max&auto=format&n=4Bny2bjzuGBK7o00&q=85&s=0301a6c8b3ee879497cc5b5483177c90 2500w" />

위 다이어그램은 실행 가능한 스크립트가 지침 파일과 함께 동작하는 방식을 보여 줍니다. 지침 파일(forms.md)이 스크립트를 참조하고, 에이전트는 그 내용을 컨텍스트에 로드하지 않고도 스크립트를 실행할 수 있습니다.

**중요한 구분**: 지침에서 에이전트가 다음 중 무엇을 해야 하는지 분명히 하십시오.

* **스크립트를 실행** (가장 흔함): "`analyze_form.py`를 실행해 필드를 추출한다"
* **참조로 읽기** (복잡한 로직의 경우): "필드 추출 알고리즘은 `analyze_form.py`를 참조한다"

대부분의 유틸리티 스크립트는 더 신뢰할 수 있고 효율적이므로 실행을 권장합니다. 스크립트 실행이 어떻게 동작하는지는 아래 [런타임 환경](#런타임-환경) 절을 참조하십시오.

**예시**:

````markdown  theme={null}
## Utility scripts

**analyze_form.py**: Extract all form fields from PDF

```bash
python scripts/analyze_form.py input.pdf > fields.json
```

Output format:
```json
{
  "field_name": {"type": "text", "x": 100, "y": 200},
  "signature": {"type": "sig", "x": 150, "y": 500}
}
```

**validate_boxes.py**: Check for overlapping bounding boxes

```bash
python scripts/validate_boxes.py fields.json
# Returns: "OK" or lists conflicts
```

**fill_form.py**: Apply field values to PDF

```bash
python scripts/fill_form.py input.pdf fields.json output.pdf
```
````

### 시각 분석 활용

입력을 이미지로 렌더링할 수 있다면 에이전트가 분석하게 하십시오.

````markdown  theme={null}
## Form layout analysis

1. Convert PDF to images:
   ```bash
   python scripts/pdf_to_images.py form.pdf
   ```

2. Analyze each page image to identify form fields
3. The agent can see field locations and types visually
````

<Note>
  이 예시에서는 `pdf_to_images.py` 스크립트를 직접 작성해야 합니다.
</Note>

에이전트의 시각 능력은 레이아웃과 구조를 이해하는 데 도움이 됩니다.

### 검증 가능한 중간 산출물 만들기

에이전트가 복잡하고 열린 작업을 수행할 때는 실수할 수 있습니다. "계획-검증-실행" 패턴은 에이전트가 먼저 구조화된 형식으로 계획을 만들고, 실행하기 전에 스크립트로 그 계획을 검증하게 해서 오류를 일찍 잡아냅니다.

**예시**: 스프레드시트를 바탕으로 PDF의 양식 필드 50개를 갱신하라고 에이전트에게 요청한다고 상상해 보십시오. 검증이 없으면 존재하지 않는 필드를 참조하거나, 충돌하는 값을 만들거나, 필수 필드를 놓치거나, 갱신을 잘못 적용할 수 있습니다.

**해결책**: 위에 나온 워크플로 패턴(PDF 양식 채우기)을 쓰되, 변경을 적용하기 전에 검증하는 중간 `changes.json` 파일을 추가합니다. 워크플로는 분석 → **계획 파일 생성** → **계획 검증** → 실행 → 검증이 됩니다.

**이 패턴이 효과적인 이유:**

* **오류를 일찍 잡음**: 변경을 적용하기 전에 검증이 문제를 찾아냄
* **기계로 검증 가능**: 스크립트가 객관적인 검증을 제공함
* **되돌릴 수 있는 계획**: 에이전트가 원본을 건드리지 않고 계획을 반복해서 다듬을 수 있음
* **분명한 디버깅**: 오류 메시지가 구체적인 문제를 가리킴

**사용 시점**: 일괄 작업, 파괴적인 변경, 복잡한 검증 규칙, 위험도가 높은 작업.

**구현 팁**: 에이전트가 문제를 고치도록 돕기 위해, 검증 스크립트가 "Field 'signature\_date' not found. Available fields: customer\_name, order\_total, signature\_date\_signed"처럼 구체적인 오류 메시지를 자세히 출력하게 만드십시오.

### 의존성 패키징

스킬은 플랫폼별 제약이 있는 코드 실행 환경에서 실행됩니다.

* **claude.ai**: npm과 PyPI에서 패키지를 설치하고 GitHub 저장소에서 가져올 수 있음
* **Anthropic API**: 네트워크 접근과 런타임 패키지 설치가 없음

필요한 패키지를 SKILL.md에 나열하고, [코드 실행 도구 문서](https://platform.claude.com/docs/en/agents-and-tools/tool-use/code-execution-tool)에서 사용 가능한지 확인하십시오.

### 런타임 환경

스킬은 파일시스템 접근, bash 명령, 코드 실행 기능이 있는 코드 실행 환경에서 실행됩니다. 이 아키텍처의 개념적 설명은 개요의 [스킬 아키텍처](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview#the-skills-architecture)를 참조하십시오.

**이것이 작성에 미치는 영향:**

**에이전트가 스킬에 접근하는 방식:**

1. **메타데이터 사전 로드**: 시작할 때 모든 스킬의 YAML 머리말에 있는 이름과 설명이 시스템 프롬프트에 로드됩니다
2. **필요할 때 파일 읽기**: 에이전트는 필요할 때 파일 읽기 도구로 파일시스템에서 SKILL.md와 다른 파일에 접근합니다
3. **스크립트의 효율적 실행**: 유틸리티 스크립트는 전체 내용을 컨텍스트에 로드하지 않고 bash로 실행할 수 있습니다. 스크립트의 출력만 토큰을 소모합니다
4. **큰 파일에 컨텍스트 부담 없음**: 참조 파일, 데이터, 문서는 실제로 읽기 전까지 컨텍스트 토큰을 소모하지 않습니다

* **파일 경로가 중요함**: 에이전트는 스킬 디렉터리를 파일시스템처럼 탐색합니다. 역슬래시가 아니라 슬래시(`reference/guide.md`)를 사용하십시오
* **파일 이름을 설명적으로 짓기**: 내용을 나타내는 이름을 쓰십시오. `doc2.md`가 아니라 `form_validation_rules.md`
* **발견을 위한 구성**: 디렉터리를 도메인이나 기능별로 구조화하십시오
  * 좋음: `reference/finance.md`, `reference/sales.md`
  * 나쁨: `docs/file1.md`, `docs/file2.md`
* **포괄적인 자원 묶기**: 완전한 API 문서, 방대한 예시, 큰 데이터셋을 포함하십시오. 접근하기 전까지는 컨텍스트 부담이 없습니다
* **결정적인 작업에는 스크립트 선호**: 에이전트에게 검증 코드를 생성하라고 요청하기보다 `validate_form.py`를 작성하십시오
* **실행 의도를 분명히 하기**:
  * "`analyze_form.py`를 실행해 필드를 추출한다" (실행)
  * "추출 알고리즘은 `analyze_form.py`를 참조한다" (참조로 읽기)
* **파일 접근 패턴 테스트**: 실제 요청으로 테스트해 에이전트가 디렉터리 구조를 탐색할 수 있는지 확인하십시오

**예시:**

```
bigquery-skill/
├── SKILL.md (overview, points to reference files)
└── reference/
    ├── finance.md (revenue metrics)
    ├── sales.md (pipeline data)
    └── product.md (usage analytics)
```

사용자가 매출을 물으면 에이전트는 SKILL.md를 읽고, `reference/finance.md`에 대한 참조를 보고, bash를 호출해 그 파일만 읽습니다. sales.md와 product.md는 필요할 때까지 파일시스템에 남아 컨텍스트 토큰을 전혀 소모하지 않습니다. 이 파일시스템 기반 모델이 점진적 공개를 가능하게 합니다. 에이전트는 각 작업에 필요한 것만 정확히 골라 탐색하고 로드할 수 있습니다.

기술 아키텍처의 전체 세부 사항은 스킬 개요의 [스킬이 동작하는 방식](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview#how-skills-work)을 참조하십시오.

### MCP 도구 참조

스킬이 MCP(Model Context Protocol) 도구를 사용한다면 "도구를 찾을 수 없음" 오류를 피하도록 항상 정규화된 도구 이름을 사용하십시오.

**형식**: `ServerName:tool_name`

**예시**:

```markdown  theme={null}
Use the BigQuery:bigquery_schema tool to retrieve table schemas.
Use the GitHub:create_issue tool to create issues.
```

여기서:

* `BigQuery`와 `GitHub`는 MCP 서버 이름입니다
* `bigquery_schema`와 `create_issue`는 해당 서버 안의 도구 이름입니다

서버 접두사가 없으면, 특히 MCP 서버가 여러 개 있을 때 에이전트가 도구를 찾지 못할 수 있습니다.

### 도구가 설치되어 있다고 가정하지 않기

패키지를 사용할 수 있다고 가정하지 마십시오.

````markdown  theme={null}
**Bad example: Assumes installation**:
"Use the pdf library to process the file."

**Good example: Explicit about dependencies**:
"Install required package: `pip install pypdf`

Then use it:
```python
from pypdf import PdfReader
reader = PdfReader("file.pdf")
```"
````

## 기술 참고 사항

### YAML 머리말 요건

SKILL.md 머리말에는 `name`(최대 64자)과 `description`(최대 1024자) 필드가 필요합니다. 전체 구조 세부 사항은 [스킬 개요](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview#skill-structure)를 참조하십시오.

### 토큰 예산

최적의 성능을 위해 SKILL.md 본문을 500줄 미만으로 유지하십시오. 내용이 이를 넘으면 앞서 설명한 점진적 공개 패턴으로 별도 파일로 나누십시오. 아키텍처 세부 사항은 [스킬 개요](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview#how-skills-work)를 참조하십시오.

## 효과적인 스킬 체크리스트

스킬을 공유하기 전에 다음을 확인하십시오.

### 핵심 품질

* [ ] description이 구체적이고 핵심 용어를 포함한다
* [ ] description이 스킬이 무엇을 하는지와 언제 사용하는지를 모두 포함한다
* [ ] SKILL.md 본문이 500줄 미만이다
* [ ] 추가 세부 사항이 별도 파일에 있다(필요한 경우)
* [ ] 시간에 민감한 정보가 없다(또는 "옛 패턴" 절에 있다)
* [ ] 용어가 전체에서 일관된다
* [ ] 예시가 추상적이지 않고 구체적이다
* [ ] 파일 참조가 한 단계 깊이다
* [ ] 점진적 공개를 적절히 사용했다
* [ ] 워크플로의 단계가 명확하다

### 코드와 스크립트

* [ ] 스크립트가 에이전트에게 떠넘기지 않고 문제를 해결한다
* [ ] 오류 처리가 명시적이고 도움이 된다
* [ ] "부두 상수"가 없다(모든 값이 정당화됨)
* [ ] 필요한 패키지를 지침에 나열했고 사용 가능한지 확인했다
* [ ] 스크립트에 명확한 문서가 있다
* [ ] Windows 스타일 경로가 없다(모두 슬래시)
* [ ] 중요한 작업에 검증/확인 단계가 있다
* [ ] 품질이 결정적인 작업에 피드백 루프가 포함되어 있다

### 테스트

* [ ] 평가를 최소 세 개 만들었다
* [ ] Haiku, Sonnet, Opus로 테스트했다
* [ ] 실제 사용 시나리오로 테스트했다
* [ ] 팀 피드백을 반영했다(해당하는 경우)

## 다음 단계

<CardGroup cols={2}>
  <Card title="Agent Skills 시작하기" icon="rocket" href="https://platform.claude.com/docs/en/agents-and-tools/agent-skills/quickstart">
    첫 번째 스킬 만들기
  </Card>

  <Card title="Claude Code에서 스킬 사용하기" icon="terminal" href="https://code.claude.com/docs/en/skills">
    Claude Code에서 스킬을 만들고 관리하기
  </Card>

  <Card title="API로 스킬 사용하기" icon="code" href="https://platform.claude.com/docs/en/build-with-claude/skills-guide">
    스킬을 프로그래밍 방식으로 업로드하고 사용하기
  </Card>
</CardGroup>
