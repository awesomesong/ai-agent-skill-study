# Windsurf에서 agent-skills 사용하기

## 설정

### 프로젝트 규칙

Windsurf는 프로젝트별 에이전트 지침에 `.windsurfrules`를 사용합니다.

```bash
# 가장 중요한 스킬들로 통합 규칙 파일 만들기
cat /path/to/agent-skills/skills/test-driven-development/SKILL.md > .windsurfrules
printf '\n---\n\n' >> .windsurfrules
cat /path/to/agent-skills/skills/incremental-implementation/SKILL.md >> .windsurfrules
printf '\n---\n\n' >> .windsurfrules
cat /path/to/agent-skills/skills/code-review-and-quality/SKILL.md >> .windsurfrules
```

### 글로벌 규칙

모든 프로젝트에 적용하고 싶은 스킬은 Windsurf의 글로벌 규칙에 추가합니다.

1. Windsurf → Settings → AI → Global Rules를 엽니다
2. 가장 자주 쓰는 스킬의 내용을 붙여 넣습니다

## 권장 구성

컨텍스트 한도를 넘기지 않도록 `.windsurfrules`에는 핵심 스킬 2~3개만 담으세요.

```
# .windsurfrules
# 이 프로젝트의 핵심 agent-skills

[test-driven-development SKILL.md 붙여넣기]

---

[incremental-implementation SKILL.md 붙여넣기]

---

[code-review-and-quality SKILL.md 붙여넣기]
```

## 사용 팁

1. **선별해서 쓰세요** — Windsurf의 컨텍스트는 제한적입니다. 품질 면에서 가장 약한 부분을 보완하는 스킬을 고르세요.
2. **대화에서 참조하세요** — 특정 단계를 작업할 때는 추가 스킬 내용을 채팅에 붙여 넣으세요(예: 인증을 만들 때 `security-and-hardening`을 붙여 넣기).
3. **참고 자료를 체크리스트로 쓰세요** — `references/security-checklist.md`를 붙여 넣고 Windsurf에게 항목을 하나씩 확인하게 하세요.
