# GitHub 이슈

`gh`가 설치되어 있고 인증되어 있으면 `gh`를 사용합니다. 인증, 속도 제한, JSON을 알아서 처리해 줍니다. 그렇지 않으면 curl로 공개 API를 쓰고, 그것도 안 되면 파트너가 열 URL을 건넵니다.

## 검색

```bash
gh search issues --repo obra/superpowers --limit 10 "<terms>" \
  --json number,state,title --jq '.[] | "\(.number)\t\(.state)\t\(.title)"'
```

`gh`가 없을 때 (인증 없이, 분당 10회 요청):

```bash
curl -s -H "Accept: application/vnd.github+json" \
  "https://api.github.com/search/issues?q=repo:obra/superpowers+is:issue+<url-encoded terms>&per_page=10" \
  | jq -r '.items[] | "\(.number)\t\(.state)\t\(.title)"'
```

curl도 없으면 `https://github.com/obra/superpowers/issues?q=<terms>`를 건넵니다.

## 등록

채워 넣은 `templates/issue.md`를 작업 공간에 쓰고 정확한 본문을 보여 줍니다. 승인을 받은 뒤 다음을 실행합니다.

```bash
gh issue create --repo obra/superpowers --title "<title>" --body-file <path> \
  --label bug --label automated-issue-report
```

보고자에게 push 권한이 없으면 GitHub이 라벨을 조용히 버리므로, 라벨은 협업자에게만 붙습니다. 그래도 템플릿 바닥글이 이슈가 스킬로 등록되었음을 표시합니다. `gh`는 파일을 첨부할 수 없습니다. 이슈를 만든 뒤 브라우저에서 첨부할 수 있도록 파트너에게 번들 경로를 알려 줍니다.

`gh`가 없으면 `bug_report.md` 템플릿에 값을 미리 채운 링크를 건넵니다. 이 템플릿은 어떤 보고자에게든 `bug` 라벨을 붙여 줍니다.

```
https://github.com/obra/superpowers/issues/new?template=bug_report.md&title=<url-encoded title>&body=<url-encoded body>
```

GitHub은 약 8,000자를 넘는 URL을 거부합니다. 넘으면 제목만 담은 링크를 보내고, 본문은 파일에서 붙여 넣으라고 파트너에게 안내합니다.
