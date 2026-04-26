---
name: unity-validation-router
version: "1.1.0"
description: Route Unity changes to the correct validation flow. Use when deciding, executing, and reporting reliable validation for gameplay logic, controller/state-machine changes, input and interaction, animation and input-lock timing, scene or prefab wiring, UI/HUD changes, ProjectSettings or package changes, PlayMode-only regressions, or final pre-acceptance checks. Especially use after edits under Assets/Scripts, Assets/Scenes, Assets/Prefabs, ProjectSettings, Packages, or when a bug appears only after playing for a while.
dependencies:
  - unity-cli-loop/uloop-compile
  - unity-cli-loop/uloop-run-tests
  - unity-cli-loop/uloop-control-play-mode
  - unity-cli-loop/uloop-screenshot
  - unity-cli-loop/uloop-get-logs
---

# Unity Validation Router

<!--
【技能定位】
这是一个 Unity 验证路由器，用于将代码变更或 bug 报告转化为具体的验证流程。
核心价值：避免"随便跑几个测试"的随意行为，提供系统化的验证决策。

【适用场景】
- 涉及运行时行为的变更
- Scene/Prefab 引用问题
- 输入交互问题
- 动画/状态时机问题
- "玩了一会儿就坏了"这类 bug
-->

## Overview

Use this skill to turn a Unity change or bug report into a concrete validation route instead of ad hoc "run some tests" behavior. This skill decides which layers must run, in what order, which evidence to collect, and what cannot be claimed when Unity-side tooling is unavailable.

Prefer this skill whenever the task involves runtime behavior, scene wiring, prefab correctness, input issues, animation/state timing, or a "works for a while then breaks" bug.

## Core Contract
<!-- 核心契约：每次执行必须遵守 -->

Follow this contract on every run:

1. **Classify first** — 先分类变更类型，再选择工具
2. **Cheapest first** — 从最便宜的验证层开始
3. **Escalate when needed** — 只在变更类型需要时才升级到 Editor/PlayMode
4. **Probe runtime bugs** — PlayMode bug 是探针任务，不只是单元测试
5. **Be honest about blockers** — Unity 工具不可用时明确说明，不要假装完成
6. **No premature acceptance** — 必需的验证层未执行时，不要标记"可接受"

## Installation

This skill is part of the Claude Code skills system. To use it:

1. Ensure the skill is in your skills directory
2. Verify the dependency `unity-cli-loop` is available in the parent directory
3. (Optional) Create `validation-config.yaml` in your project root using `validation-config.example.yaml` as a template

### Directory Structure

```
skills/
├── unity-validation-router/
│   ├── SKILL.md                    # This file
│   ├── CHANGELOG.md                # Version history
│   ├── validation-config.example.yaml
│   ├── references/
│   │   ├── route-matrix.md
│   │   ├── runtime-probes.md
│   │   ├── output-contract.md
│   │   └── troubleshooting.md
│   └── agents/
│       └── openai.yaml
└── unity-cli-loop/                  # Required dependency
    ├── uloop-compile/
    ├── uloop-run-tests/
    ├── uloop-control-play-mode/
    └── ...
```

## Preflight Checks

Before executing validation, verify:

| Check | Action on Failure |
|-------|-------------------|
| `unity-cli-loop` exists | Report missing dependency, halt |
| Unity Editor is open | Continue with non-Editor layers, report blocker |
| Project compiles | Fix compilation errors before PlayMode |
| Target scene is known | Ask user or infer from recent changes |

If any check fails, report it explicitly in the output and continue with available layers. Do not pretend a layer ran when it couldn't.

## Quick Start

1. Run preflight checks.
2. Read [references/route-matrix.md](references/route-matrix.md) and classify the change.
3. Run the required validation layers for that class.
4. If the issue is PlayMode-only or flaky, read [references/runtime-probes.md](references/runtime-probes.md) and gather runtime evidence.
5. Report using [references/output-contract.md](references/output-contract.md).

If the task spans multiple categories, validate against the **strictest** route, not the cheapest one.

For issues encountered during validation, see [references/troubleshooting.md](references/troubleshooting.md).

## Validation Layers
<!-- 四层验证体系：从便宜到昂贵，按需升级 -->

Use these layers as building blocks. Do not skip a required layer for the routed category.

### Layer 1: Static Review
<!-- 第一层：静态代码审查，成本最低 -->

Read the diff and inspect the relevant code paths. Focus on:

- architecture boundaries (MVC, MVP, ECS, etc.) — 架构边界
- phase boundaries and task scope — 阶段边界和任务范围
- model/view ownership — 模型/视图所有权
- input lock acquire and release timing — 输入锁获取释放时机
- animation callback completion paths — 动画回调完成路径
- null-sensitive prefab or inspector references — 空敏感的预制体/检视面板引用
- changes to ProjectSettings, packages, or input backends — 项目设置/包/输入后端的变更

### Layer 2: EditMode / Test Runner
<!-- 第二层：编辑模式测试，确定性逻辑验证 -->

Use this layer for deterministic gameplay logic, rules, and controller contracts. Prefer the repo-local child skill:

- `../unity-cli-loop/uloop-run-tests/SKILL.md`

If no suitable test exists and the change is logic-heavy, add the smallest targeted test that proves the regression.

### Layer 3: Unity Editor / Wiring Validation
<!-- 第三层：编辑器状态检查，Scene/Prefab/引用验证 -->

Use this layer when scenes, prefabs, inspector references, UI objects, or ProjectSettings may be involved. Prefer:

- `../unity-cli-loop/uloop-compile/SKILL.md`
- `../unity-cli-loop/uloop-get-hierarchy/SKILL.md`
- `../unity-cli-loop/uloop-find-game-objects/SKILL.md`
- `../unity-cli-loop/uloop-execute-dynamic-code/SKILL.md`
- `../unity-cli-loop/uloop-get-logs/SKILL.md`

This layer answers "is the scene/prefab/editor state actually assembled the way the code expects?"
<!-- 这层回答：场景/预制体/编辑器状态是否真的按代码期望的方式组装？ -->

### Layer 4: PlayMode Automation
<!-- 第四层：运行模式自动化，输入交互/动画/运行时bug验证 -->

Use this layer for input, interaction, animation/state transitions, UI button flows, and any runtime-only bug. Prefer:

- `../unity-cli-loop/uloop-control-play-mode/SKILL.md`
- `../unity-cli-loop/uloop-screenshot/SKILL.md`
- `../unity-cli-loop/uloop-simulate-mouse-input/SKILL.md`
- `../unity-cli-loop/uloop-simulate-mouse-ui/SKILL.md`
- `../unity-cli-loop/uloop-record-input/SKILL.md`
- `../unity-cli-loop/uloop-replay-input/SKILL.md`
- `../unity-cli-loop/uloop-get-logs/SKILL.md`
- `../unity-cli-loop/uloop-execute-dynamic-code/SKILL.md`

This layer is required for "I played a few times and then it stopped responding" bugs.
<!-- 这层是必需的，针对"玩了几次然后没反应了"这类bug -->

## Routing Workflow

### Step 1: Gather the change surface
<!-- 步骤1：收集变更范围 -->

Before running tools, identify:

- changed files — 改了哪些文件
- touched subsystems — 涉及哪些子系统
- whether Unity scene or prefab state is part of the behavior — 是否依赖场景/预制体状态
- whether the bug is deterministic, intermittent, or only visible after multiple interactions — bug是确定的、间歇的、还是多次交互后才出现

If the change is unclear, infer from file paths first. Do not stop for a question unless the target scene or feature area is genuinely ambiguous.

### Step 2: Classify the change
<!-- 步骤2：分类变更类型 -->

Use [references/route-matrix.md](references/route-matrix.md). Typical classes:

- model/rules — 模型/规则
- controller/state machine — 控制器/状态机
- input/interaction — 输入/交互
- animation/input lock — 动画/输入锁
- scene/prefab wiring — 场景/预制体连线
- UI/HUD — 界面
- project settings or package backend — 项目设置/包后端
- PlayMode runtime regression — 运行时回归
- pre-acceptance regression sweep — 预验收检查

### Step 3: Execute required layers
<!-- 步骤3：按顺序执行验证层 -->

Run the required layers in order. A typical order is:

1. static review — 静态审查
2. compile or EditMode tests — 编译或编辑模式测试
3. Unity wiring inspection — Unity连线检查
4. PlayMode automation and runtime probes — 运行模式自动化和运行时探针

If a layer fails for environmental reasons, say so explicitly and continue with the remaining non-blocked layers. Do not silently downgrade the verdict.

### Step 4: Probe failures, not just symptoms
<!-- 步骤4：探针失败原因，不只是症状 -->

When PlayMode behavior is wrong, do not stop at "click did nothing." Gather:

- logs — 日志
- screenshots — 截图
- current controller/state-machine phase — 当前控制器/状态机阶段
- input lock state — 输入锁状态
- selection state — 选择状态
- whether colliders, camera, and raycast path line up — 碰撞体/相机/射线检测是否对齐
- whether an animation callback or resolve callback never returned — 动画回调是否未返回

Use [references/runtime-probes.md](references/runtime-probes.md) for the exact probe ladder.

### Step 5: Report with a hard verdict
<!-- 步骤5：输出硬性结论 -->

Always state:

- what route was chosen — 选择了什么路由
- what layers actually ran — 实际运行了哪些层
- what evidence was collected — 收集了什么证据
- what remains blocked — 还有什么被阻塞
- whether the change is acceptable now, acceptable with known gaps, or not acceptable — 是否可接受

Use [references/output-contract.md](references/output-contract.md).

## Project-Specific Acceptance Focus
<!-- 项目特定验收重点 -->

This skill supports project-specific configuration via `validation-config.yaml`.

### Setting Up Configuration

1. Copy `validation-config.example.yaml` to your Unity project root
2. Rename to `validation-config.yaml`
3. Customize for your project:
   - **invariants**: Key behaviors that must not regress
   - **key_classes**: Core classes for runtime probing
   - **file_patterns**: Project-specific path patterns for routing hints
   - **tests**: Test assembly and category configuration
   - **acceptance**: Thresholds for acceptance verdicts

### Core Invariants to Guard

Define invariants your project must protect. Examples:

| Invariant | Check Method |
|-----------|--------------|
| Input locked during critical animations | Probe `InputLock.IsLocked` in PlayMode |
| View never mutates model directly | Static review: look for Model writes in View |
| Controller always returns to idle | Probe `CurrentPhase` after action |
| Scene wiring matches script assumptions | Editor inspection: serialized references |

### Key Classes to Probe

Configure these for runtime state inspection:

```
controller:
  class_name: "YourController"
  assembly: "Assembly-CSharp"
state_machine:
  enum_name: "YourPhaseEnum"
input_lock:
  class_name: "YourInputManager"
  property_name: "IsLocked"
```

If no config file exists, the router will use generic heuristics and prompt for clarification when needed.

## Runtime Bug Policy
<!-- 运行时bug策略 -->

When a bug appears only after repeated manual play:

1. Reproduce in PlayMode. — 在PlayMode中复现
2. Prefer `record-input` plus `replay-input` if the failure can be reproduced manually but not reliably from guessed coordinates. — 手动可复现但不稳定时，用录制/回放
3. Capture at least one before/after screenshot and logs. — 至少捕获一张前后截图和日志
4. Inspect runtime state with `uloop execute-dynamic-code`. — 用动态代码检查运行时状态
5. Report the stuck state, not just the visible symptom. — 报告卡住的状态，不只是可见症状

If automated PlayMode probing is blocked because Unity is not open, the Editor version is missing, or MCP/uLoop is disconnected, explicitly report that the runtime route is incomplete.

## Do Not Do This
<!-- 禁止行为 -->

- Do not rely on EditMode tests alone for input or animation bugs. — 输入/动画bug不能只靠EditMode测试
- Do not claim prefab or scene setup is correct without inspecting the Editor state. — 没检查Editor状态不能声称预制体/场景正确
- Do not mark a feature "verified" because it compiles. — 编译通过不等于验证通过
- Do not replace required PlayMode validation with manual guesswork when uLoop can probe the issue. — uLoop能探针时不要用手工猜测替代
- Do not hide blocked Unity-side steps inside a generic "manual verification needed" sentence. Name the exact missing step. — 不要用"需要手工验证"掩盖阻塞步骤，要明确说缺什么

## Output Expectation

Use the structure in [references/output-contract.md](references/output-contract.md). Keep the report short but decisive. The user should be able to see:

- why this route was chosen — 为什么选这个路由
- what passed — 通过了什么
- what failed — 失败了什么
- what still needs Unity-side work — 还需要什么Unity侧工作
- the next most useful command or action — 下一步最有用的命令或操作