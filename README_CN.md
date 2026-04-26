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