# Troubleshooting Guide
<!-- 故障排除指南：常见问题及解决方案 -->

Use this guide when the validation router encounters issues.

## Preflight Check Failures
<!-- 预检查失败 -->

### Child skill not found
<!-- 子技能未找到 -->

**Symptom**: Router references a child skill like `uloop-run-tests` but it doesn't exist.

**Causes**:
1. The `unity-cli-loop` skill package is not installed
2. The skill path is incorrect

**Solutions**:
1. Verify `unity-cli-loop` exists in the parent directory:
   ```
   skills/
   ├── unity-validation-router/
   └── unity-cli-loop/
       └── uloop-run-tests/
           └── SKILL.md
   ```
2. Check your skill discovery configuration
3. Install the unity-cli-loop package if missing

### Unity Editor not connected
<!-- Unity Editor 未连接 -->

**Symptom**: uLoop commands fail with connection errors.

**Causes**:
1. Unity Editor is not running
2. The target project is not open
3. uLoop MCP server is not configured
4. Firewall blocking the connection

**Solutions**:
1. Open Unity Editor with the target project
2. Verify MCP/uLoop configuration in Claude Code settings
3. Check firewall rules for Unity Editor
4. Restart Unity Editor if connection was previously working

### Compilation fails
<!-- 编译失败 -->

**Symptom**: `uloop-compile` reports compilation errors.

**Causes**:
1. Syntax errors in changed files
2. Missing assembly references
3. Package version conflicts

**Solutions**:
1. Review compilation errors in the output
2. Fix syntax errors before continuing validation
3. Do NOT proceed to PlayMode validation until compilation passes
4. If package-related, check `Packages/manifest.json`

## Routing Issues
<!-- 路由问题 -->

### Wrong route selected
<!-- 路由选择错误 -->

**Symptom**: Router selects wrong validation layer for the change type.

**Causes**:
1. File path patterns don't match project structure
2. Change classification is ambiguous
3. Custom config not loaded

**Solutions**:
1. Create `validation-config.yaml` with your project's file patterns
2. Explicitly specify the change class in your request:
   ```
   Validate this as input/interaction change
   ```
3. Check if `validation-config.yaml` exists in project root

### Router skips required layer
<!-- 路由跳过必需层 -->

**Symptom**: Router skips PlayMode when input/interaction is involved.

**Causes**:
1. Change class misidentified
2. Environment blockers not reported correctly

**Solutions**:
1. Explicitly request full validation:
   ```
   Run full pre-acceptance sweep including PlayMode
   ```
2. Check output for "blocked" vs "skipped by route"

## PlayMode Issues
<!-- PlayMode 问题 -->

### PlayMode won't start
<!-- PlayMode 无法启动 -->

**Symptom**: `uloop-control-play-mode` fails to enter PlayMode.

**Causes**:
1. Compilation errors (check Console)
2. Infinite loop in Awake/Start
3. Missing scene loaded
4. Editor in broken state

**Solutions**:
1. Check Unity Console for errors
2. Try entering PlayMode manually in Editor
3. Restart Unity Editor
4. Use `uloop-clear-console` before entering PlayMode

### Input simulation doesn't work
<!-- 输入模拟不工作 -->

**Symptom**: Click/drag simulation has no effect.

**Causes**:
1. Wrong tool used (UI tool for world-space, or vice versa)
2. Input System backend not initialized
3. Colliders missing or wrong layer
4. Event system missing

**Solutions**:
1. Verify using correct tool:
   - `simulate-mouse-ui` for UI elements (Canvas)
   - `simulate-mouse-input` for world-space gameplay
2. Check Input System project settings
3. Verify colliders exist and are on correct layers
4. Check EventSystem exists in scene

### Works once, then breaks
<!-- 工作一次后损坏 -->

**Symptom**: Validation passes once, then fails or hangs.

**Causes**:
1. State not reset between runs
2. Input lock stuck
3. Controller stuck in non-idle phase
4. Async operation never completed

**Solutions**:
1. Exit PlayMode completely between validations
2. Use `uloop-execute-dynamic-code` to probe:
   ```csharp
   // Check controller state
   var controller = UnityEngine.Object.FindObjectOfType<GameController>();
   Debug.Log($"Phase: {controller.CurrentPhase}, InputLocked: {InputManager.IsLocked}");
   ```
3. Check for stuck coroutines or async operations
4. Review logs for exceptions after first action

### Recording/replay fails
<!-- 录制/回放失败 -->

**Symptom**: `record-input` or `replay-input` fails.

**Causes**:
1. Recording format incompatible with replay
2. Screen resolution changed between record and replay
3. Timing issues

**Solutions**:
1. Re-record if replay fails
2. Ensure same resolution and window setup
3. Add delays between actions if timing-sensitive

## Timeout Issues
<!-- 超时问题 -->

### Child skill times out
<!-- 子技能超时 -->

**Symptom**: Validation step hangs or times out.

**Causes**:
1. Unity Editor frozen
2. Long-running operation
3. Network/shared resource wait

**Solutions**:
1. Increase timeout in child skill configuration
2. Break into smaller validation steps
3. Check Unity Editor is responsive
4. Report timeout explicitly in output:
   ```
   PlayMode validation: blocked by timeout (30s)
   ```

### Screenshot capture hangs
<!-- 截图捕获挂起 -->

**Symptom**: `uloop-screenshot` never returns.

**Causes**:
1. PlayMode not fully entered
2. Editor window minimized
3. Graphics driver issue

**Solutions**:
1. Ensure PlayMode is active
2. Keep Editor window visible
3. Try manual screenshot via Unity menu

## Output Issues
<!-- 输出问题 -->

### Verdict is unclear
<!-- 结论不清晰 -->

**Symptom**: Router gives vague verdict without clear next action.

**Causes**:
1. Multiple issues found
2. Environment blockers mixed with real issues

**Solutions**:
1. Request specific focus:
   ```
   Focus on the input lock issue first
   ```
2. Report environment issues separately:
   ```
   Route: ...
   Unity-side blockers:
   - Unity Editor not connected (reported separately)
   Findings: ...
   ```

### Missing evidence
<!-- 缺少证据 -->

**Symptom**: Router claims pass without screenshots/logs.

**Causes**:
1. PlayMode validation skipped
2. Evidence collection failed silently

**Solutions**:
1. Explicitly request evidence:
   ```
   Capture screenshots and logs for each step
   ```
2. Check output for "blocked" markers

## Recovery Procedures
<!-- 恢复过程 -->

### When Unity Editor is frozen

1. Force-quit Unity Editor
2. Kill any hanging Unity processes
3. Restart Unity Editor
4. Open the target scene
5. Re-run validation from Layer 1 (static review)

### When validation state is corrupted

1. Exit PlayMode if stuck
2. Use `uloop-clear-console`
3. Close and reopen the target scene
4. Re-run from Layer 2 (EditMode tests)

### When all else fails

1. Document the blocker explicitly:
   ```
   PlayMode validation: blocked by environment
   Unity Editor version: 2022.3.x
   Error: Connection refused after 3 retries
   ```
2. Complete available layers (static, EditMode)
3. Report as "Conditionally acceptable with known gaps"
4. Provide manual testing steps for the user

## Error Codes
<!-- 错误代码：标准化错误标识 -->

When reporting issues, use these error codes for consistency:

### Preflight Errors (UVR-Pxxx)

| Code | Name | Description |
|------|------|-------------|
| `UVR-P001` | `DEPENDENCY_NOT_FOUND` | Required child skill `unity-cli-loop` not installed |
| `UVR-P002` | `UNITY_NOT_CONNECTED` | Unity Editor not reachable via MCP/uLoop |
| `UVR-P003` | `COMPILATION_FAILED` | Project has compilation errors, cannot proceed |
| `UVR-P004` | `SCENE_UNKNOWN` | Target scene not specified or could not be inferred |
| `UVR-P005` | `UNITY_VERSION_INCOMPATIBLE` | Unity Editor version incompatible with uLoop |

### Routing Errors (UVR-Rxxx)

| Code | Name | Description |
|------|------|-------------|
| `UVR-R001` | `ROUTE_MISMATCH` | Selected route doesn't match change type |
| `UVR-R002` | `LAYER_SKIPPED_REQUIRED` | Required layer skipped without justification |
| `UVR-R003` | `CONFIG_NOT_LOADED` | `validation-config.yaml` not found or invalid |
| `UVR-R004` | `PATTERN_NO_MATCH` | File patterns don't match project structure |

### PlayMode Errors (UVR-Exxx)

| Code | Name | Description |
|------|------|-------------|
| `UVR-E001` | `PLAYMODE_START_FAILED` | Cannot enter PlayMode (compilation or infinite loop) |
| `UVR-E002` | `INPUT_SIMULATION_FAILED` | Click/drag simulation has no effect |
| `UVR-E003` | `STATE_STUCK` | System stuck after action (input lock or phase) |
| `UVR-E004` | `RECORD_REPLAY_FAILED` | Input recording/replay incompatible |
| `UVR-E005` | `SCREENSHOT_HANG` | Screenshot capture timeout |
| `UVR-E006` | `EVIDENCE_MISSING` | Required evidence not captured |

### Timeout Errors (UVR-Txxx)

| Code | Name | Description |
|------|------|-------------|
| `UVR-T001` | `CHILD_SKILL_TIMEOUT` | Child skill execution exceeded timeout |
| `UVR-T002` | `EDITOR_FROZEN` | Unity Editor unresponsive |
| `UVR-T003` | `OPERATION_TIMEOUT` | Long-running operation exceeded limit |

### Output Errors (UVR-Oxxx)

| Code | Name | Description |
|------|------|-------------|
| `UVR-O001` | `VERDICT_VAGUE` | Verdict lacks clear next action |
| `UVR-O002` | `EVIDENCE_INCOMPLETE` | Report claims pass without required evidence |
| `UVR-O003` | `BLOCKER_UNREPORTED` | Environment blocker not explicitly stated |

### Using Error Codes

In output reports, include error codes when issues occur:

```text
Blockers:
- [UVR-P002] Unity Editor not connected
  Action: Open Unity Editor with target project

Findings:
- [UVR-E003] Input lock stuck after action completion
  State: InputLock.IsLocked = true (expected: false)
```

This format allows:
1. Quick identification of issue type
2. Automated tracking of common problems
3. Clear communication between user and skill