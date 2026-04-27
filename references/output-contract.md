# Output Contract
<!-- 输出规范：验证报告必须遵循的格式 -->

Use this structure when reporting validation work driven by this skill.

## Required Sections
<!-- 必需章节 -->

### 1. Route
<!-- 1. 路由 -->

State:

- the selected change class — 选择的变更类型
- why that route was chosen — 为什么选择这个路由
- which files or symptoms drove the classification — 哪些文件或症状驱动了分类

### 2. Layers Run
<!-- 2. 运行的层级 -->

List each layer that actually ran:

- Static review — 静态审查
- EditMode tests — 编辑模式测试
- Unity Editor inspection — Unity编辑器检查
- PlayMode automation — 播放模式自动化

For each layer, say whether it ran, was skipped by route, or was blocked by environment.
<!-- 对每个层级，说明是运行了、被路由跳过、还是被环境阻塞 -->

### 3. Evidence
<!-- 3. 证据 -->

Summarize the hard evidence:

- tests and their result — 测试及其结果
- hierarchy or prefab findings — 层级或预制体发现
- screenshot observations — 截图观察
- log findings — 日志发现
- runtime probe findings — 运行时探针发现

### 4. Findings
<!-- 4. 发现 -->

Call out the actual issue or confirmed pass conditions. Prefer precise statements such as:

- input lock stayed true after action completion — 操作完成后输入锁保持为 true
- controller never returned to idle state — 控制器从未返回空闲状态
- prefab was missing required component — 预制体缺失必需组件
- route passed with no logs and expected state transitions — 路由通过，无日志，状态转换符合预期

### 5. Unity-Side Completion
<!-- 5. Unity侧完成情况 -->

Separate these clearly:

- Unity Editor work completed — Unity编辑器已完成的工作
- Unity Editor work not completed — Unity编辑器未完成的工作

Do not merge them into one vague sentence.
<!-- 不要合并成一句模糊的话 -->

### 6. Verdict
<!-- 6. 结论 -->

Use one of these exact verdict styles:
<!-- 使用以下精确的结论风格之一 -->

- `Acceptable now` — 现在可接受
- `Conditionally acceptable with known gaps` — 有已知缺口，条件性可接受
- `Not acceptable yet` — 尚不可接受

Then give one sentence that explains why.
<!-- 然后用一句话解释原因 -->

### 7. Next Action
<!-- 7. 下一步行动 -->

Give the single most useful next command or manual action.
<!-- 给出最有用的下一个命令或手动操作 -->

### 8. Blockers (if any)
<!-- 8. 阻塞项（如有） -->

If any validation layers could not run, list:
- Which layer was blocked
- The exact blocker (e.g., "Unity Editor not connected", "Compilation failed")
- Whether manual verification is needed

### 9. Troubleshooting Reference
<!-- 9. 故障排除参考 -->

If issues occurred, reference [troubleshooting.md](troubleshooting.md) for relevant solutions.

## JSON Schema Output
<!-- JSON Schema 输出：多 Agent 协同所需的结构化格式 -->

For multi-agent collaboration (e.g., Claude → Codex pipeline), use this JSON format instead of Markdown. This enables lossless data transfer between agents.

### Schema Definition

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://github.com/maiduongtrinh075-ui/unity-validation-router/schemas/validation-report.json",
  "title": "Unity Validation Report",
  "description": "Structured output from unity-validation-router for multi-agent collaboration",
  "type": "object",
  "required": ["route", "layers", "verdict", "timestamp"],
  "properties": {
    "timestamp": {
      "type": "string",
      "format": "date-time",
      "description": "ISO 8601 timestamp of report generation"
    },
    "route": {
      "type": "object",
      "required": ["class", "reason"],
      "properties": {
        "class": {
          "type": "string",
          "enum": [
            "model_rules",
            "controller_state_machine",
            "input_interaction",
            "animation_input_lock",
            "scene_prefab_wiring",
            "ui_hud",
            "project_settings",
            "playmode_runtime_bug",
            "pre_acceptance_sweep"
          ],
          "description": "Change classification type"
        },
        "reason": {
          "type": "string",
          "description": "Why this route was chosen"
        },
        "files": {
          "type": "array",
          "items": { "type": "string" },
          "description": "Files that drove classification"
        }
      }
    },
    "layers": {
      "type": "object",
      "required": ["static", "editmode", "editor", "playmode"],
      "properties": {
        "static": {
          "type": "object",
          "required": ["status"],
          "properties": {
            "status": {
              "type": "string",
              "enum": ["ran", "skipped_by_route", "blocked"]
            },
            "duration_ms": { "type": "integer" },
            "findings": { "type": "array", "items": { "type": "string" } }
          }
        },
        "editmode": {
          "type": "object",
          "required": ["status"],
          "properties": {
            "status": {
              "type": "string",
              "enum": ["ran", "skipped_by_route", "blocked"]
            },
            "tests_run": { "type": "integer" },
            "tests_passed": { "type": "integer" },
            "tests_failed": { "type": "integer" },
            "duration_ms": { "type": "integer" },
            "findings": { "type": "array", "items": { "type": "string" } }
          }
        },
        "editor": {
          "type": "object",
          "required": ["status"],
          "properties": {
            "status": {
              "type": "string",
              "enum": ["ran", "skipped_by_route", "blocked"]
            },
            "compilation_success": { "type": "boolean" },
            "hierarchy_issues": { "type": "array", "items": { "type": "string" } },
            "prefab_issues": { "type": "array", "items": { "type": "string" } },
            "duration_ms": { "type": "integer" },
            "findings": { "type": "array", "items": { "type": "string" } }
          }
        },
        "playmode": {
          "type": "object",
          "required": ["status"],
          "properties": {
            "status": {
              "type": "string",
              "enum": ["ran", "skipped_by_route", "blocked"]
            },
            "scene_loaded": { "type": "string" },
            "interactions_tested": { "type": "integer" },
            "duration_ms": { "type": "integer" },
            "findings": { "type": "array", "items": { "type": "string" } }
          }
        }
      }
    },
    "evidence": {
      "type": "object",
      "properties": {
        "screenshots": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "path": { "type": "string" },
              "description": { "type": "string" },
              "timestamp": { "type": "string" }
            }
          }
        },
        "logs": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "level": { "type": "string", "enum": ["info", "warning", "error"] },
              "message": { "type": "string" },
              "timestamp": { "type": "string" },
              "stack_trace": { "type": "string" }
            }
          }
        },
        "state_snapshots": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "class_name": { "type": "string" },
              "property": { "type": "string" },
              "value": {},
              "expected_value": {},
              "match": { "type": "boolean" }
            }
          }
        }
      }
    },
    "findings": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["type", "message"],
        "properties": {
          "type": {
            "type": "string",
            "enum": ["pass", "issue", "warning", "info"]
          },
          "error_code": { "type": "string" },
          "message": { "type": "string" },
          "location": {
            "type": "object",
            "properties": {
              "file": { "type": "string" },
              "line": { "type": "integer" },
              "object": { "type": "string" }
            }
          }
        }
      }
    },
    "unity_side_completion": {
      "type": "object",
      "properties": {
        "completed": {
          "type": "array",
          "items": { "type": "string" }
        },
        "not_completed": {
          "type": "array",
          "items": { "type": "string" }
        }
      }
    },
    "verdict": {
      "type": "object",
      "required": ["status", "reason"],
      "properties": {
        "status": {
          "type": "string",
          "enum": ["acceptable", "conditionally_acceptable", "not_acceptable"]
        },
        "reason": { "type": "string" },
        "confidence": {
          "type": "string",
          "enum": ["high", "medium", "low"],
          "description": "Confidence level of the verdict"
        }
      }
    },
    "next_action": {
      "type": "object",
      "properties": {
        "type": {
          "type": "string",
          "enum": ["command", "manual_verification", "code_change", "investigation"]
        },
        "description": { "type": "string" },
        "priority": {
          "type": "string",
          "enum": ["high", "medium", "low"]
        }
      }
    },
    "blockers": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["code", "description"],
        "properties": {
          "code": {
            "type": "string",
            "pattern": "^UVR-[PERTO][0-9]{3}$"
          },
          "description": { "type": "string" },
          "layer": { "type": "string" },
          "action_required": { "type": "string" }
        }
      }
    },
    "metadata": {
      "type": "object",
      "properties": {
        "skill_version": { "type": "string" },
        "unity_version": { "type": "string" },
        "project_name": { "type": "string" },
        "agent_id": { "type": "string" }
      }
    }
  }
}
```

### JSON Output Example

```json
{
  "timestamp": "2026-04-27T10:30:00Z",
  "route": {
    "class": "input_interaction",
    "reason": "Files under Scripts/Input/ and symptom appears after interactions",
    "files": ["Scripts/Input/ClickHandler.cs", "Scripts/Input/InputManager.cs"]
  },
  "layers": {
    "static": {
      "status": "ran",
      "duration_ms": 150,
      "findings": ["No null reference risks in click path"]
    },
    "editmode": {
      "status": "skipped_by_route"
    },
    "editor": {
      "status": "ran",
      "compilation_success": true,
      "hierarchy_issues": [],
      "prefab_issues": [],
      "duration_ms": 2000,
      "findings": ["Scene wiring verified"]
    },
    "playmode": {
      "status": "ran",
      "scene_loaded": "MainScene",
      "interactions_tested": 5,
      "duration_ms": 15000,
      "findings": ["Input lock stuck after third action"]
    }
  },
  "evidence": {
    "screenshots": [
      {
        "path": "evidence/before_click.png",
        "description": "Baseline before interaction",
        "timestamp": "2026-04-27T10:30:05Z"
      },
      {
        "path": "evidence/after_stuck.png",
        "description": "State after input lock stuck",
        "timestamp": "2026-04-27T10:30:20Z"
      }
    ],
    "logs": [
      {
        "level": "warning",
        "message": "InputLock not released after action completion",
        "timestamp": "2026-04-27T10:30:18Z"
      }
    ],
    "state_snapshots": [
      {
        "class_name": "InputManager",
        "property": "IsLocked",
        "value": true,
        "expected_value": false,
        "match": false
      },
      {
        "class_name": "GameController",
        "property": "CurrentPhase",
        "value": "WaitingForAction",
        "expected_value": "Idle",
        "match": false
      }
    ]
  },
  "findings": [
    {
      "type": "issue",
      "error_code": "UVR-E003",
      "message": "Input lock stuck after action completion",
      "location": {
        "file": "Scripts/Input/InputManager.cs",
        "line": 45
      }
    },
    {
      "type": "issue",
      "error_code": "UVR-E003",
      "message": "Controller phase stuck in WaitingForAction",
      "location": {
        "object": "GameController"
      }
    }
  ],
  "unity_side_completion": {
    "completed": ["compile", "scene_inspection", "playmode_repro", "state_probe"],
    "not_completed": []
  },
  "verdict": {
    "status": "not_acceptable",
    "reason": "System becomes permanently non-interactive after valid repro path",
    "confidence": "high"
  },
  "next_action": {
    "type": "investigation",
    "description": "Inspect action completion callback and unlock path in InputManager.cs",
    "priority": "high"
  },
  "blockers": [],
  "metadata": {
    "skill_version": "1.1.0",
    "unity_version": "2022.3.15f1",
    "project_name": "StrategyGame"
  }
}
```

### Usage for Multi-Agent Pipeline

When downstream agent (e.g., Codex) needs to analyze validation results:

1. Claude executes validation with `$unity-validation-router`
2. Router outputs JSON report (not Markdown)
3. JSON is passed directly to Codex agent
4. Codex parses structured data without interpretation loss

```text
Claude: Validate input changes → JSON report
        ↓
Codex: Parse JSON → Analyze findings → Generate fix suggestions
```

This eliminates:
- Markdown parsing ambiguity
- Information loss in human-readable formatting
- Manual state extraction for downstream analysis

## Short Example
<!-- 简短示例 -->

```text
Route: Input / interaction + PlayMode runtime regression.
路由：输入/交互 + PlayMode运行时回归。
Why: The changed files are under input handling and the symptom appears only after several interactions.
原因：变更文件在输入处理下，症状只在多次交互后出现。

Layers run:
层级运行情况：
- Static review: ran — 静态审查：已运行
- EditMode: skipped by route — 编辑模式测试：被路由跳过
- Unity Editor inspection: ran — Unity编辑器检查：已运行
- PlayMode automation: ran — PlayMode自动化：已运行

Evidence:
证据：
- Compile passed. — 编译通过。
- Scene wiring was valid. — 场景连线有效。
- After the third action, input lock remained true. — 第三次操作后，输入锁保持为 true。
- Logs were clean. — 日志干净。

Findings:
发现：
- Action completed visually, but the controller never released input.
- 操作视觉上完成，但控制器从未释放输入。

Unity-side completion:
Unity侧完成情况：
- Completed: compile, scene inspection, PlayMode click repro, runtime state probe
- 已完成：编译、场景检查、PlayMode点击复现、运行时状态探针
- Not completed: none
- 未完成：无

Verdict: Not acceptable yet.
结论：尚不可接受。
Reason: The system can become permanently non-interactive after a valid repro path.
原因：系统在有效复现路径后可能永久不可交互。

Next action: inspect the action completion callback and unlock path.
下一步：检查操作完成回调和解锁路径。

Blockers:
阻塞项：
- None
- 无

Troubleshooting reference: N/A
故障排除参考：不适用
```