# Unity Validation Router

A Claude Code skill that routes Unity game development changes to the correct validation flow.

## What It Does

Instead of ad-hoc "run some tests" behavior, this skill provides systematic validation:

1. **Classify** the change type (model, controller, input, animation, scene, UI, etc.)
2. **Route** to appropriate validation layers (static review → EditMode → Editor → PlayMode)
3. **Execute** required layers in order, escalating only when needed
4. **Probe** runtime bugs with evidence collection (screenshots, logs, state snapshots)
5. **Report** with explicit verdicts and blockers

## Installation

1. Clone or download this skill to your Claude Code skills directory
2. Ensure `unity-cli-loop` dependency is available (see Dependencies)
3. Optionally create `validation-config.yaml` in your Unity project root

### Directory Structure

```
skills/
├── unity-validation-router/
│   ├── SKILL.md                    # Main skill definition
│   ├── CHANGELOG.md                # Version history
│   ├── validation-config.example.yaml
│   ├── references/
│   │   ├── route-matrix.md         # Classification and routing decisions
│   │   ├── runtime-probes.md       # PlayMode debugging procedures
│   │   ├── output-contract.md      # Required report format
│   │   └── troubleshooting.md      # Common issues and solutions
│   └── agents/
│       └── openai.yaml             # Agent configuration
└── unity-cli-loop/                  # Required dependency
    ├── uloop-compile/
    ├── uloop-run-tests/
    ├── uloop-control-play-mode/
    └── ...
```

## Configuration

Copy `validation-config.example.yaml` to your Unity project root as `validation-config.yaml`:

```yaml
invariants:
  - name: "input_lock_during_animation"
    description: "Input must stay locked during critical animations"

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

## Dependencies

Requires [unity-cli-loop](https://github.com/maiduongtrinh075-ui/unity-cli-loop) package with these skills:
- `uloop-compile` - Project compilation
- `uloop-run-tests` - EditMode test execution
- `uloop-control-play-mode` - PlayMode control
- `uloop-screenshot` - Visual evidence capture
- `uloop-get-logs` - Log collection
- `uloop-execute-dynamic-code` - Runtime state inspection

Install dependency:
```bash
git clone https://github.com/maiduongtrinh075-ui/unity-cli-loop.git
```

## Usage

Invoke the skill in Claude Code:

```
Use $unity-validation-router to validate the input handling changes in Scripts/Input/
```

Or for pre-acceptance sweep:

```
Run full pre-acceptance validation using $unity-validation-router
```

## Output Format

Every validation produces a structured report:

```text
Route: Input / interaction + PlayMode runtime regression
Layers run:
- Static review: ran
- EditMode: skipped by route
- Unity Editor inspection: ran
- PlayMode automation: ran

Evidence: [screenshots, logs, state snapshots]

Findings: [specific issues or pass conditions]

Verdict: Acceptable now / Conditionally acceptable / Not acceptable yet
Next action: [most useful next step]
```

## Version

Current version: **1.1.0**

See [CHANGELOG.md](CHANGELOG.md) for version history.

## License

MIT License - see LICENSE file for details.