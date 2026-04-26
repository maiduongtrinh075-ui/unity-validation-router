# Runtime Probes
<!-- 运行时探针：PlayMode验证的详细步骤 -->

Use this file when the selected route requires PlayMode validation or when the bug only appears during interaction.

## Preconditions
<!-- 前置条件 -->

Before probing runtime behavior, confirm:

- Unity Editor is open on the target project — Unity Editor 已打开目标项目
- the project can compile — 项目可以编译
- uLoop can reach the running Editor — uLoop 可以访问运行中的 Editor
- the target scene is known — 目标场景已知

If any of these fail, report the exact blocker and do not pretend runtime validation happened.
<!-- 如果任何一项失败，报告具体阻塞原因，不要假装完成了运行时验证 -->

## Probe Ladder
<!-- 探针阶梯：按顺序执行 -->

Run this ladder in order unless the task clearly needs fewer steps.

### 1. Stabilize the baseline
<!-- 1. 稳定基线 -->

- compile the project — 编译项目
- clear Console if available — 清空控制台（如果可用）
- make sure the intended scene is open — 确保目标场景已打开
- capture one baseline screenshot — 捕获一张基线截图

Recommended child skills:

- `../unity-cli-loop/uloop-compile/SKILL.md`
- `../unity-cli-loop/uloop-clear-console/SKILL.md`
- `../unity-cli-loop/uloop-screenshot/SKILL.md`

### 2. Enter PlayMode
<!-- 2. 进入播放模式 -->

Enter PlayMode and confirm it actually started before sending input.
<!-- 进入 PlayMode 并确认真正启动后再发送输入 -->

Recommended child skill:

- `../unity-cli-loop/uloop-control-play-mode/SKILL.md`

### 3. Choose the correct input tool
<!-- 3. 选择正确的输入工具 -->

Use the tool that matches the interaction path:

| Tool | Use case |
|------|----------|
| `simulate-mouse-ui` | Unity UI buttons, toggles, sliders, and other UI event system targets Unity UI按钮、开关、滑块等UI事件系统目标 |
| `simulate-mouse-input` | Gameplay input that reads the Input System directly 直接读取输入系统的游戏输入 |
| `record-input` + `replay-input` | When failure is easier to reproduce manually than from guessed coordinates 手动复现比猜测坐标更容易时 |

Do not use a UI click tool for world-space colliders. Do not use gameplay mouse injection to prove a UI button works.
<!-- 不要用UI点击工具处理世界空间碰撞体。不要用游戏鼠标注入证明UI按钮工作 -->

### 4. Capture evidence after each action
<!-- 4. 每个操作后捕获证据 -->

After the important interaction steps, collect:

- screenshot — 截图
- logs — 日志
- relevant runtime state — 相关运行时状态

Do this after the first successful step and again when the bug appears. The difference often explains the failure.
<!-- 在第一个成功步骤后和 bug 出现时都做一次。差异往往解释了失败原因 -->

### 5. Probe runtime state
<!-- 5. 探测运行时状态 -->

Use `uloop execute-dynamic-code` to inspect live state instead of guessing. For concrete snippets, read:

- `../unity-cli-loop/uloop-execute-dynamic-code/references/playmode-inspection.md`
- `../unity-cli-loop/uloop-execute-dynamic-code/references/playmode-automation-powershell.md`

For your project, prefer checking:
<!-- 针对你的项目，优先检查 -->

- primary controller current phase/state — 主控制器当前阶段/状态
- whether input is locked — 输入是否锁定
- current selection or target state — 当前选择或目标状态
- whether game objects still exist and remain interactive — 游戏对象是否仍然存在且可交互
- whether an async operation or tween flag never cleared — 异步操作或补间标志是否未清除
- whether the camera, colliders, or layer masks still line up with the input path — 相机、碰撞体或层蒙版是否仍然与输入路径对齐

### 6. Exit or reset cleanly
<!-- 6. 干净退出或重置 -->

Stop PlayMode after collecting enough evidence unless the task explicitly needs a longer-running observation.
<!-- 收集足够证据后停止 PlayMode，除非任务明确需要更长时间观察 -->

## Suggested Probe Recipes
<!-- 建议的探针配方 -->

### A. Input / interaction bug
<!-- A. 输入/交互bug -->

Use this recipe for:

- click does nothing — 点击无效
- interaction does not start — 交互不开始
- action does not complete or return — 操作不完成或不返回
- works for a few actions, then freezes — 几次操作后冻结

Run:

1. compile — 编译
2. baseline screenshot — 基线截图
3. enter PlayMode — 进入播放模式
4. perform the interaction — 执行交互
5. capture screenshot + logs — 捕获截图和日志
6. inspect controller state and input lock — 检查控制器状态和输入锁
7. repeat the sequence until failure or enough confidence — 重复序列直到失败或足够信心

If it only fails after several actions, prefer `record-input` once manually and then `replay-input` for deterministic repro.
<!-- 如果只在几次操作后失败，优先手动录制一次然后用回放进行确定性复现 -->

### B. UI bug
<!-- B. UI bug -->

Use this recipe for:

- button does nothing — 按钮无效
- UI text does not update — UI文本不更新
- panel exists but is not wired — 面板存在但未连线

Run:

1. hierarchy / object presence check — 层级/对象存在性检查
2. serialized reference inspection — 序列化引用检查
3. enter PlayMode — 进入播放模式
4. click UI with `simulate-mouse-ui` — 用 simulate-mouse-ui 点击 UI
5. capture screenshot + logs — 捕获截图和日志
6. inspect live fields if needed — 如需要检查运行时字段

### C. Scene / prefab bug
<!-- C. 场景/预制体bug -->

Use this recipe for:

- object exists but looks wrong — 对象存在但看起来不对
- prefab instantiated without component/reference — 预制体实例化但缺组件/引用
- scene compiles but runtime is broken — 场景编译通过但运行时坏了

Run:

1. compile — 编译
2. inspect hierarchy and prefab references — 检查层级和预制体引用
3. check logs — 检查日志
4. enter PlayMode only after editor-side wiring looks sane — 编辑器侧连线看起来正常后才进入播放模式
5. capture screenshot and inspect live components — 捕获截图并检查运行时组件

## Failure Signatures
<!-- 失败特征：常见问题的诊断方向 -->

### Clicks never work from the first frame
<!-- 点击从一开始就不工作 -->

Check:

- Input System backend and project settings — 输入系统后端和项目设置
- collider existence and size — 碰撞体存在性和大小
- layer mask — 层蒙版
- camera mode and screen-to-world conversion — 相机模式和屏幕到世界转换
- whether the code listens to the same input path the tool is injecting — 代码是否监听工具注入的相同输入路径

### Works briefly, then stops responding
<!-- 工作一会儿后停止响应 -->

Check:

- input lock still held — 输入锁仍被持有
- controller phase never returned to idle — 控制器阶段从未返回空闲
- async callback never fired — 异步回调从未触发
- exception in logs after a specific action — 特定操作后日志中的异常
- selection state stuck on a destroyed or replaced object — 选择状态卡在已销毁或替换的对象上

### Action animates incorrectly or never completes
<!-- 动画不正确或从未完成 -->

Check:

- callback path for completion — 完成的回调路径
- visual state restoration — 视觉状态恢复
- logical state restoration — 逻辑状态恢复
- unlock timing after the action completes — 操作完成后的解锁时机

### Objects render but interactions are dead
<!-- 对象渲染但交互死亡 -->

Check:

- prefabs have correct colliders — 预制体有正确的碰撞体
- raycast path — 射线检测路径
- event system interference for UI overlays — UI覆盖层的事件系统干扰
- whether camera and layer mask match the interactive objects — 相机和层蒙版是否匹配可交互对象

## Evidence Minimum
<!-- 证据最低要求 -->

For any runtime bug report, collect at least:

- one screenshot before the problematic interaction — 问题交互前的一张截图
- one screenshot after the bug appears — bug出现后的一张截图
- one log capture from the same session — 同一会话的一次日志捕获
- one runtime state snapshot that explains whether the system is stuck, unlocked, missing references, or silently failing — 一个运行时状态快照，解释系统是卡住、解锁、缺失引用还是静默失败