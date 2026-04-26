# Route Matrix
<!-- 路由矩阵：根据变更类型选择验证层级 -->

Use this file to map a change to the minimum reliable validation stack.

## Decision Flowchart

```mermaid
flowchart TD
    START[Start: Gather change surface] --> Q1{Pure code?}
    Q1 -->|Yes| Q2{Model/rules only?}
    Q1 -->|No| Q3{Scene/prefab change?}

    Q2 -->|Yes| L_STATIC[Static + EditMode]
    Q2 -->|No| Q4{Controller/state machine?}

    Q4 -->|Yes| Q5{Input/animation timing?}
    Q4 -->|No| Q6{UI only?}

    Q5 -->|Yes| L_PLAY_STATIC[Static + EditMode + PlayMode]
    Q5 -->|No| L_STATIC

    Q6 -->|Yes| L_EDITOR[Static + Editor + PlayMode]
    Q6 -->|No| Q7{Pre-acceptance sweep?}

    Q3 -->|Yes| L_EDITOR
    Q3 -->|No| Q8{Input/interaction bug?}

    Q8 -->|Yes| L_INPUT[Static + Editor + PlayMode]
    Q8 -->|No| Q9{Project settings?}

    Q9 -->|Yes| L_EDITOR
    Q9 -->|No| Q10{PlayMode-only bug?}

    Q10 -->|Yes| L_PLAYMODE[Static + Editor + PlayMode + Probes]
    Q10 -->|No| L_STATIC

    Q7 -->|Yes| L_ALL[All layers]
    Q7 -->|No| L_STATIC

    L_STATIC --> REPORT[Report with verdict]
    L_PLAY_STATIC --> REPORT
    L_EDITOR --> REPORT
    L_PLAYMODE --> REPORT
    L_INPUT --> REPORT
    L_ALL --> REPORT
```

## Preflight
<!-- 预检查：路由前先回答这些问题 -->

Before routing, answer these questions:

1. Which files changed? — 改了哪些文件？
2. Is this pure code, or does it depend on scene/prefab/editor state? — 纯代码还是依赖场景/预制体/编辑器状态？
3. Is the bug visible only during PlayMode? — bug只在PlayMode可见？
4. Does the symptom involve input, animation timing, or state transitions? — 症状涉及输入、动画时机、状态转换？
5. Is this a local regression check or a pre-acceptance pass? — 是本地回归检查还是预验收？

## Layer Legend
<!-- 层级说明 -->

| Layer | Description | Cost |
|-------|-------------|------|
| `Static` | 读diff，检查代码路径，审查不变量 | 最低 |
| `EditMode` | 运行确定性测试或添加最小测试 | 低 |
| `Editor` | 编译、层级、预制体、检视面板、日志、序列化连线 | 中 |
| `PlayMode` | 进入播放模式、模拟输入、检查运行时状态、截图和日志 | 高 |

## Routing Table
<!-- 路由表：变更类型 → 必需层级 -->

| Change class | Common signals | Required layers | Typical focus |
| --- | --- | --- | --- |
| **Model / rules** 模型/规则 | model classes, business logic, scoring, calculation, rules | Static, EditMode | deterministic rule correctness, edge cases 确定性规则正确性，边界情况 |
| **Controller / state machine** 控制器/状态机 | controller, state machine, phase changes, event flow | Static, EditMode, PlayMode | state transitions, callbacks, unlock timing 状态转换，回调，解锁时机 |
| **Input / interaction** 输入/交互 | click, drag, touch, selection, input handling | Static, Editor, PlayMode | input backend, collider hit path, camera, layer mask 输入后端，碰撞体命中路径，相机，层蒙版 |
| **Animation / input lock** 动画/输入锁 | tween, coroutine, async sequence, lock/unlock timing | Static, PlayMode | animation completion, lock release, stuck phase 动画完成，锁释放，卡住阶段 |
| **Scene / prefab / inspector wiring** 场景/预制体/连线 | `Assets/Scenes`, `Assets/Prefabs`, serialized references | Static, Editor | missing object, missing component, null field, wrong reference 缺失对象，缺失组件，空字段，错误引用 |
| **UI / HUD** 界面 | buttons, labels, UI canvas, menus | Static, Editor, PlayMode | UI object presence, references, button click path, visible state updates UI对象存在性，引用，按钮点击路径，可见状态更新 |
| **Project settings / package backend** 项目设置/包后端 | `ProjectSettings`, `Packages`, Input System, render pipeline | Static, Editor, PlayMode | compile, backend compatibility, runtime input path 编译，后端兼容性，运行时输入路径 |
| **PlayMode-only runtime bug** 仅运行时bug | "works for a while", "after some actions", "freezes", "no response" | Static, Editor, PlayMode | logs, runtime state probes, record/replay, stuck lock/state 日志，运行时状态探针，录制/回放，卡住的锁/状态 |
| **Pre-acceptance sweep** 预验收检查 | "ready to accept", "before merge", "full verification" | Static, EditMode, Editor, PlayMode | compile, targeted tests, scene/prefab audit, smoke interaction 编译，针对性测试，场景/预制体审计，冒烟交互 |

## File Path Hints
<!-- 文件路径提示：根据路径推断变更类型 -->

Use these file patterns as routing hints when the request is vague. Customize for your project:
<!-- 根据你的项目自定义 -->

```
Model / rules 模型/规则:
  - Scripts that contain domain logic, business rules, or data models
  - 包含领域逻辑、业务规则或数据模型的脚本

Controller / state machine 控制器/状态机:
  - Scripts that manage game flow, state transitions, or orchestrate behavior
  - 管理游戏流程、状态转换或编排行为的脚本

Input / interaction 输入/交互:
  - Scripts that handle player input, clicks, drags, or touch events
  - 处理玩家输入、点击、拖动或触摸事件的脚本

Animation / timing 动画/时机:
  - Scripts that control tweens, coroutines, or timed sequences
  - 控制补间动画、协程或定时序列的脚本

Scene / prefab wiring 场景/预制体连线:
  - Assets/Scenes/**
  - Assets/Prefabs/**

UI / HUD 界面:
  - Scripts that update UI elements, canvases, or menus
  - 更新UI元素、画布或菜单的脚本

Project settings / backend 项目设置/后端:
  - ProjectSettings/**
  - Packages/**
```

## Escalation Rules
<!-- 升级规则：什么时候必须用更贵的层 -->

### When EditMode is enough
<!-- EditMode 就够的情况 -->

EditMode may be enough when:

- the change is pure rules/model logic — 变更是纯规则/模型逻辑
- no scene, prefab, input, animation, or runtime state is involved — 不涉及场景、预制体、输入、动画或运行时状态
- the acceptance criteria are deterministic and already covered by tests — 验收标准是确定性的且已有测试覆盖

### When PlayMode is mandatory
<!-- 必须用 PlayMode 的情况 -->

PlayMode is mandatory when:

- the user mentions clicks, touches, dragging, or buttons — 用户提到点击、触摸、拖动或按钮
- the failure depends on tween timing or input lock timing — 失败依赖于补间时机或输入锁时机
- the bug appears only after interacting with the game — bug只在交互后才出现
- scene/prefab setup can influence runtime behavior — 场景/预制体设置可能影响运行时行为
- the feature must be shown as actually runnable — 功能必须展示为实际可运行

### When Editor inspection is mandatory
<!-- 必须用 Editor 检查的情况 -->

Editor inspection is mandatory when:

- scripts depend on serialized references — 脚本依赖序列化引用
- a prefab or scene object might be missing a component — 预制体或场景对象可能缺失组件
- Input System or package settings changed — 输入系统或包设置已更改
- UI objects or event routing might be miswired — UI对象或事件路由可能接线错误

## Review Prompts
<!-- 审查提示：路由时要问的问题 -->

During routing, always ask these internal questions:

1. Can the model and view become desynchronized? — 模型和视图会不同步吗？
2. Can input remain locked forever on any failure path? — 任何失败路径上输入会永远锁定吗？
3. Can an async operation or callback fail to restore state? — 异步操作或回调会无法恢复状态吗？
4. Can the current scene/prefab state make the code look broken even if scripts compile? — 当前场景/预制体状态会让代码看起来坏了即使脚本编译通过？
5. Does the route include enough runtime evidence to explain "stops responding after some actions"? — 路由是否包含足够的运行时证据来解释"某些操作后停止响应"？