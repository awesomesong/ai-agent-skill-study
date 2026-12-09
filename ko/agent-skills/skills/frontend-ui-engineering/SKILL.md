---
name: frontend-ui-engineering
description: 프로덕션 품질의 접근성 있고 반응형인 사용자 대면 UI를 만듭니다. 인터페이스와 페이지를 만들거나 수정할 때, 컴포넌트를 만들 때, 레이아웃을 구현할 때, WCAG 접근성 요구사항을 충족해야 할 때, 상태를 관리할 때, 또는 결과물이 AI가 생성한 느낌이 아니라 프로덕션 품질로 보이고 느껴져야 할 때 사용합니다.
---

# 프론트엔드 UI 엔지니어링

## 개요

접근성이 좋고, 성능이 우수하며, 시각적으로 다듬어진 프로덕션 품질의 사용자 인터페이스를 만듭니다. 목표는 AI가 생성한 것처럼 보이는 UI가 아니라, 일류 회사에서 디자인 감각을 갖춘 엔지니어가 만든 것처럼 보이는 UI입니다. 이는 실제 디자인 시스템 준수, 올바른 접근성, 세심한 상호작용 패턴을 뜻하며, 흔한 "AI 미학"은 없다는 뜻입니다.

## 사용 시점

- 새로운 UI 컴포넌트나 페이지를 만들 때
- 기존 사용자 대면 인터페이스를 수정할 때
- 반응형 레이아웃을 구현할 때
- 상호작용이나 상태 관리를 추가할 때
- 시각적 또는 UX 문제를 고칠 때

## 프로젝트가 가진 것으로 검증한다

프로젝트 자체의 테스트, 타입 검사, 린트 명령을 실행하십시오. 작업을 확인하자고 프레임워크, 테스트 러너, 타입 검사기를 설치하지 마십시오. 프로젝트에 그런 것이 없다면 [검증](#검증) 목록에 비추어 코드를 검토하고, 실행하지 못한 것이 무엇인지 말하십시오.

## 컴포넌트 아키텍처

### 파일 구조

컴포넌트와 관련된 모든 것을 한곳에 모읍니다(colocate).

```
src/components/
  TaskList/
    TaskList.tsx          # 컴포넌트 구현
    TaskList.test.tsx     # 테스트
    TaskList.stories.tsx  # Storybook 스토리 (사용하는 경우)
    use-task-list.ts      # 커스텀 훅 (상태가 복잡한 경우)
    types.ts              # 컴포넌트 전용 타입 (필요한 경우)
```

### 컴포넌트 패턴

**설정보다 합성(composition)을 선호한다:**

```tsx
// 좋음: 합성 가능
<Card>
  <CardHeader>
    <CardTitle>Tasks</CardTitle>
  </CardHeader>
  <CardBody>
    <TaskList tasks={tasks} />
  </CardBody>
</Card>

// 피할 것: 과도하게 설정된 형태
<Card
  title="Tasks"
  headerVariant="large"
  bodyPadding="md"
  content={<TaskList tasks={tasks} />}
/>
```

**컴포넌트를 집중된 상태로 유지한다:**

```tsx
// 좋음: 하나의 일만 한다
export function TaskItem({ task, onToggle, onDelete }: TaskItemProps) {
  return (
    <li className="flex items-center gap-3 p-3">
      <Checkbox checked={task.done} onChange={() => onToggle(task.id)} />
      <span className={task.done ? 'line-through text-muted' : ''}>{task.title}</span>
      <Button variant="ghost" size="sm" onClick={() => onDelete(task.id)}>
        <TrashIcon />
      </Button>
    </li>
  );
}
```

**데이터 가져오기와 표현을 분리한다:**

```tsx
// 컨테이너: 데이터를 처리
export function TaskListContainer() {
  const { tasks, isLoading, error, refetch, toggleTask, deleteTask } = useTasks();

  if (isLoading) return <TaskListSkeleton />;
  if (error) return <ErrorState message="Failed to load tasks" retry={refetch} />;
  if (tasks.length === 0) return <EmptyState message="No tasks yet" />;

  return <TaskList tasks={tasks} onToggle={toggleTask} onDelete={deleteTask} />;
}

// 프레젠테이션: 렌더링을 처리
export function TaskList({ tasks, onToggle, onDelete }: { tasks: Task[] } & Pick<TaskItemProps, 'onToggle' | 'onDelete'>) {
  return (
    <ul role="list" className="divide-y">
      {tasks.map(task => <TaskItem key={task.id} task={task} onToggle={onToggle} onDelete={onDelete} />)}
    </ul>
  );
}
```

## 상태 관리

**동작하는 가장 단순한 접근을 선택한다:**

```
로컬 상태 (useState)             → 컴포넌트 전용 UI 상태
끌어올린 상태(lifted state)      → 형제 컴포넌트 2~3개 사이에서 공유
Context                          → 테마, 인증, 로케일 (읽기가 많고 쓰기는 드문 것)
URL 상태 (searchParams)          → 필터, 페이지네이션, 공유 가능한 UI 상태
서버 상태 (React Query, SWR)     → 캐싱이 필요한 원격 데이터
전역 스토어 (Zustand, Redux)     → 앱 전체에서 공유되는 복잡한 클라이언트 상태
```

**3단계보다 깊은 prop drilling은 피하십시오.** 사용하지 않는 컴포넌트를 거쳐 props를 전달하고 있다면, context를 도입하거나 컴포넌트 트리를 재구성하십시오.

## 디자인 시스템 준수

### 레퍼런스 기반 UI 품질

제품에 뚜렷한 시각적 방향이 필요할 때는, 레이아웃을 정하기 전에 근거를 모으십시오.

1. 신뢰할 만한 레퍼런스 카탈로그를 검색하거나 제품 팀이 제공한 레퍼런스를 사용합니다.
2. 관련 있는 화면 두세 개를 연구합니다. 위계, 밀도, 내비게이션, 컨트롤, 반응형 동작, 상호작용 상태에 대한 결정을 기록합니다.
3. 구현에 앞서 그 결정들을 짧은 디자인 계약으로 정리합니다. 화면의 역할, 주요 행동, 필요한 상태, 반응형 규칙, 거부할 패턴을 명시합니다.
4. 유용한 구조를 제품 자체의 컴포넌트, 토큰, 콘텐츠, 시각 언어로 다시 만듭니다. 다른 제품의 브랜딩, 고유한 텍스트, 이미지, 정확한 레이아웃을 절대 복사하지 마십시오.

레퍼런스는 템플릿이 아니라 근거로 사용하십시오. 레퍼런스를 구할 수 없다면 가정을 문서화하고, 그 결과를 제품의 기존 디자인 시스템과 대조해 검증하십시오.

### AI 미학을 피한다

AI가 생성한 UI에는 알아볼 수 있는 패턴이 있습니다. 모두 피하십시오.

| AI의 기본값 | 문제인 이유 | 프로덕션 품질 |
|---|---|---|
| 모든 것이 보라/남색 | 모델은 시각적으로 "안전한" 팔레트를 기본으로 삼아 모든 앱이 똑같아 보이게 만듭니다 | 프로젝트의 실제 색상 팔레트를 사용 |
| 과도한 그라디언트 | 그라디언트는 시각적 잡음을 더하고 대부분의 디자인 시스템과 충돌합니다 | 디자인 시스템에 맞는 플랫하거나 은은한 그라디언트 |
| 모든 것이 둥글게 (rounded-2xl) | 최대한 둥글게 하면 "친근함"을 전하지만, 실제 디자인에 있는 모서리 반경의 위계를 무시합니다 | 디자인 시스템의 일관된 border-radius |
| 일반적인 히어로 섹션 | 실제 콘텐츠나 사용자 필요와 무관한 템플릿 주도 레이아웃 | 콘텐츠 우선 레이아웃 |
| Lorem ipsum 식 카피 | 자리표시 텍스트는 실제 콘텐츠가 드러내는 레이아웃 문제(길이, 줄바꿈, 넘침)를 가립니다 | 현실적인 자리표시 콘텐츠 |
| 어디서나 지나치게 큰 패딩 | 똑같이 넉넉한 패딩은 시각적 위계를 무너뜨리고 화면 공간을 낭비합니다 | 일관된 간격 스케일 |
| 획일적인 카드 그리드 | 균일한 그리드는 정보의 우선순위와 훑어보기 패턴을 무시하는 레이아웃의 지름길입니다 | 목적에 맞는 레이아웃 |
| 그림자 과다 디자인 | 겹겹의 그림자는 콘텐츠와 경쟁하는 깊이를 더하고 저사양 기기에서 렌더링을 느리게 합니다 | 디자인 시스템이 지정하지 않는 한 은은하거나 없는 그림자 |

### 간격과 레이아웃

일관된 간격 스케일을 사용하십시오. 값을 지어내지 마십시오.

```css
/* 스케일을 사용: 0.25rem 단위 (또는 프로젝트가 쓰는 단위) */
/* 좋음 */  padding: 1rem;      /* 16px */
/* 좋음 */  gap: 0.75rem;       /* 12px */
/* 나쁨 */  padding: 13px;      /* 어떤 스케일에도 없음 */
/* 나쁨 */  margin-top: 2.3rem; /* 어떤 스케일에도 없음 */
```

### 타이포그래피

타입 위계를 존중하십시오.

```
h1 → 페이지 제목 (페이지당 하나)
h2 → 섹션 제목
h3 → 하위 섹션 제목
body → 기본 텍스트
small → 보조/도움말 텍스트
```

제목 단계를 건너뛰지 마십시오. 제목이 아닌 콘텐츠에 제목 스타일을 쓰지 마십시오.

### 색상

- 원시 hex 값이 아니라 의미 기반 색상 토큰을 사용합니다: `text-primary`, `bg-surface`, `border-default`
- 충분한 대비를 확보합니다 (일반 텍스트 4.5:1, 큰 텍스트 3:1)
- 정보를 전달할 때 색상에만 의존하지 않습니다 (아이콘, 텍스트, 패턴도 함께 사용)

## 접근성 (WCAG 2.1 AA)

모든 컴포넌트는 다음 기준을 충족해야 합니다.

메뉴, 대화상자, 탭, 리스트박스, 콤보박스는 [WAI-ARIA APG 패턴](https://www.w3.org/WAI/ARIA/apg/patterns/)을 정확히 따르십시오.

### 키보드 내비게이션

```tsx
// 모든 상호작용 요소는 키보드로 접근할 수 있어야 한다
<button onClick={handleClick}>Click me</button>        // ✓ 기본적으로 포커스 가능
<div onClick={handleClick}>Click me</div>               // ✗ 포커스 불가
<div role="button" tabIndex={0} onClick={handleClick}    // ✓ 하지만 <button>을 선호
     onKeyDown={e => {
       if (e.key === 'Enter') handleClick();
       if (e.key === ' ') e.preventDefault();
     }}
     onKeyUp={e => {
       if (e.key === ' ') handleClick();
     }}>
  Click me
</div>
```

### ARIA 레이블

```tsx
// 보이는 텍스트가 없는 상호작용 요소에 레이블을 붙인다
<button aria-label="Close dialog"><XIcon /></button>

// 폼 입력에 레이블을 붙인다
<label htmlFor="email">Email</label>
<input id="email" type="email" />

// 또는 보이는 레이블이 없을 때는 aria-label을 사용한다
<input aria-label="Search tasks" type="search" />
```

### 포커스 관리

```tsx
// 콘텐츠가 바뀔 때 포커스를 옮긴다
function Dialog({ isOpen, onClose }: DialogProps) {
  const closeRef = useRef<HTMLButtonElement>(null);

  useEffect(() => {
    if (isOpen) closeRef.current?.focus();
  }, [isOpen]);

  // 열려 있는 동안 대화상자 안에 포커스를 가둔다
  return (
    <dialog open={isOpen}>
      <button ref={closeRef} onClick={onClose}>Close</button>
      {/* dialog content */}
    </dialog>
  );
}
```

### 의미 있는 빈 상태와 오류 상태

```tsx
// 빈 화면을 보여 주지 않는다
function TaskList({ tasks, onCreateTask }: { tasks: Task[]; onCreateTask: () => void }) {
  if (tasks.length === 0) {
    return (
      <div role="status" className="text-center py-12">
        <TasksEmptyIcon className="mx-auto h-12 w-12 text-muted" />
        <h3 className="mt-2 text-sm font-medium">No tasks</h3>
        <p className="mt-1 text-sm text-muted">Get started by creating a new task.</p>
        <Button className="mt-4" onClick={onCreateTask}>Create Task</Button>
      </div>
    );
  }

  return <ul role="list">...</ul>;
}
```

## 반응형 디자인

모바일 우선으로 설계한 다음 확장합니다.

```tsx
// Tailwind: 모바일 우선 반응형
<div className="
  grid grid-cols-1      /* Mobile: single column */
  sm:grid-cols-2        /* Small: 2 columns */
  lg:grid-cols-3        /* Large: 3 columns */
  gap-4
">
```

다음 브레이크포인트에서 테스트하십시오: 320px, 768px, 1024px, 1440px.

## 로딩과 전환

```tsx
// 스켈레톤 로딩 (콘텐츠에는 스피너를 쓰지 않는다)
function TaskListSkeleton() {
  return (
    <div className="space-y-3" role="status" aria-busy="true" aria-label="Loading tasks">
      {Array.from({ length: 3 }).map((_, i) => (
        <div key={i} className="h-12 bg-muted animate-pulse rounded" />
      ))}
    </div>
  );
}

// 체감 속도를 위한 낙관적 업데이트
function useToggleTask() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: toggleTask,
    onMutate: async (taskId) => {
      await queryClient.cancelQueries({ queryKey: ['tasks'] });
      const previous = queryClient.getQueryData(['tasks']);

      queryClient.setQueryData(['tasks'], (old: Task[]) =>
        old.map(t => t.id === taskId ? { ...t, done: !t.done } : t)
      );

      return { previous };
    },
    onError: (_err, _taskId, context) => {
      queryClient.setQueryData(['tasks'], context?.previous);
    },
  });
}
```

## 함께 보기

자세한 접근성 요구사항과 테스트 도구는 `references/shared/accessibility-checklist.md`를 참고하십시오.

## 흔한 착각 → 바로잡기

| 흔한 착각 | 바로잡기 |
|---|---|
| "접근성은 있으면 좋은 것일 뿐이야" | 많은 법적 관할에서 법적 요구사항이며, 엔지니어링 품질 기준입니다. |
| "반응형은 나중에 만들면 돼" | 반응형 디자인을 사후에 끼워 넣는 것은 처음부터 만드는 것보다 3배 어렵습니다. |
| "디자인이 확정되지 않았으니 스타일링은 건너뛰자" | 디자인 시스템 기본값을 사용하십시오. 스타일이 없는 UI는 검토자에게 깨진 첫인상을 줍니다. |
| "이건 그냥 프로토타입이야" | 프로토타입은 프로덕션 코드가 됩니다. 기초를 제대로 세우십시오. |
| "AI 미학이라도 지금은 괜찮아" | 낮은 품질의 신호입니다. 처음부터 프로젝트의 실제 디자인 시스템을 사용하십시오. |

## 위험 신호

- 200줄이 넘는 컴포넌트 (분리할 것)
- 인라인 스타일이나 임의의 픽셀 값
- 오류 상태, 로딩 상태, 빈 상태의 누락
- 키보드 내비게이션 테스트 없음
- 상태의 유일한 지표로서의 색상 (텍스트나 아이콘 없는 빨강/초록)
- 일반적인 "AI 룩" (보라색 그라디언트, 지나치게 큰 카드, 획일적인 레이아웃)

## 검증

UI를 만든 뒤에는 프로젝트 자체의 도구로 확인할 수 있는 것을 확인하고, 나머지는 이 목록에 비추어 검토하십시오. 검증만을 위해 의존성을 추가하거나 툴체인을 설치하지 마십시오. 실행하지 못한 점검이 무엇인지 말하십시오.

- [ ] 컴포넌트가 콘솔 오류 없이 렌더링된다
- [ ] 모든 상호작용 요소를 키보드로 접근할 수 있다 (페이지를 Tab으로 이동해 본다)
- [ ] 스크린 리더가 페이지의 콘텐츠와 구조를 전달할 수 있다
- [ ] 반응형: 320px, 768px, 1024px, 1440px에서 동작한다
- [ ] 해당하는 경우 로딩, 빈 상태, 오류, 성공, 권한 상태가 처리된다
- [ ] 프로젝트의 디자인 시스템(간격, 색상, 타이포그래피)을 따른다
- [ ] 렌더링된 결과가 UI 전용 최종 마감 게이트(finish-gate) 검토를 통과한다
- [ ] 개발자 도구나 axe-core에 접근성 경고가 없다
