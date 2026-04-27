# Unity Validation Router (中文说明)

Claude Code 技能，用于将 Unity 游戏开发变更路由到正确的验证流程。

## 功能概述

替代随意的"跑几个测试"行为，提供系统化验证：

1. **分类** 变更类型（模型、控制器、输入、动画、场景、UI 等）
2. **路由** 到合适的验证层级（静态审查 → EditMode → Editor → PlayMode）
3. **执行** 按顺序执行必需的层级，仅在需要时升级
4. **探针** 收集证据（截图、日志、状态快照）诊断运行时问题
5. **报告** 明确的结论和阻塞项

## 安装

1. 克隆或下载此技能到 Claude Code skills 目录
2. 确保 `unity-cli-loop` 依赖可用（见下方）
3. 可选：在 Unity 项目根目录创建 `validation-config.yaml`

### 目录结构

```
skills/
├── unity-validation-router/
│   ├── SKILL.md                    # 主技能定义
│   ├── CHANGELOG.md                # 版本历史
│   ├── validation-config.example.yaml
│   ├── references/
│   │   ├── route-matrix.md         # 分类和路由决策
│   │   ├── runtime-probes.md       # PlayMode 调试流程
│   │   ├── output-contract.md      # 报告格式规范
│   │   └── troubleshooting.md      # 问题解决方案
│   └── agents/
│       └── openai.yaml             # Agent 配置
└── unity-cli-loop/                  # 必需依赖
    ├── uloop-compile/
    ├── uloop-run-tests/
    ├── uloop-control-play-mode/
    └── ...
```

## 配置

复制 `validation-config.example.yaml` 到 Unity 项目根目录：

```yaml
invariants:
  - name: "input_lock_during_animation"
    description: "关键动画期间输入必须锁定"

key_classes:
  controller:
    class_name: "GameController"
  input_lock:
    class_name: "InputManager"
    property_name: "IsLocked"

file_patterns:
  model_rules:
    - "Scripts/Model/**"
  controller_state_machine:
    - "Scripts/Controller/**"
```

## 依赖

需要 [unity-cli-loop](https://github.com/maiduongtrinh075-ui/unity-cli-loop) 包及其技能：
- `uloop-compile` - 项目编译
- `uloop-run-tests` - EditMode 测试执行
- `uloop-control-play-mode` - PlayMode 控制
- `uloop-screenshot` - 视觉证据捕获
- `uloop-get-logs` - 日志收集
- `uloop-execute-dynamic-code` - 运行时状态检查

安装依赖：
```bash
git clone https://github.com/maiduongtrinh075-ui/unity-cli-loop.git
```

## 使用方法

在 Claude Code 中调用：

```
使用 $unity-validation-router 验证 Scripts/Input/ 的输入处理变更
```

预验收检查：

```
使用 $unity-validation-router 运行完整的预验收验证
```

### 使用示例

#### 示例 1：模型/规则验证
修改纯业务逻辑时：

```
验证 Scripts/Rules/ScoringSystem.cs 的评分逻辑变更
```

路由将使用：**静态审查 + EditMode**（确定性逻辑的最便宜路由）

#### 示例 2：输入/交互验证
修改输入处理时：

```
验证 Scripts/Input/ClickHandler.cs 的点击检测变更
```

路由将使用：**静态审查 + Editor + PlayMode**（需要运行时输入测试）

#### 示例 3：场景/预制体连线
更新场景或预制体时：

```
检查添加新组件后预制体引用是否正确连线
```

路由将使用：**静态审查 + Editor**（检查序列化引用）

#### 示例 4：仅运行时 Bug
问题只在游戏过程中出现：

```
调试点击开始有效但几次操作后停止响应的问题
```

路由将使用：**静态审查 + Editor + PlayMode + 探针**（完整运行时调试）

#### 示例 5：预验收检查
合并功能分支前：

```
对动画系统变更运行完整的预验收验证
```

路由将使用：**所有层级**（编译、测试、场景审计、冒烟测试）

### 快速参考

| 变更类型 | 验证层级 | 调用示例 |
|---------|---------|---------|
| 模型/规则 | 静态 + EditMode | `验证 Scripts/Model/ 的规则` |
| 控制器 | 静态 + EditMode + PlayMode | `验证状态机变更` |
| 输入 | 静态 + Editor + PlayMode | `验证输入处理` |
| 动画 | 静态 + PlayMode | `验证动画时机` |
| 场景/预制体 | 静态 + Editor | `检查预制体连线` |
| UI | 静态 + Editor + PlayMode | `验证 UI 按钮流程` |
| 运行时 Bug | 静态 + Editor + PlayMode + 探针 | `调试 PlayMode 问题` |
| 预验收 | 所有层级 | `运行完整预验收检查` |

## 输出格式

每次验证生成结构化报告：

```text
Route: 输入/交互 + PlayMode 运行时回归
Layers run:
- 静态审查: 已运行
- EditMode: 被路由跳过
- Unity Editor 检查: 已运行
- PlayMode 自动化: 已运行

Evidence: [截图、日志、状态快照]

Findings: [具体问题或通过条件]

Verdict: 现在可接受 / 有缺口条件性可接受 / 尚不可接受
Next action: [最有用的下一步]
```

## 版本

当前版本：**1.1.0**

版本历史见 [CHANGELOG.md](CHANGELOG.md)。

## 许可证

MIT License - 见 LICENSE 文件。