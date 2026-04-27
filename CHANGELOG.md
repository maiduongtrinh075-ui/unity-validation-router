# Changelog

All notable changes to this skill will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- `.gitignore` file for IDE and system files
- `CONTRIBUTING.md` with contribution guidelines
- `.github/workflows/ci.yml` for CI validation (YAML syntax, markdown links, required files)
- `.github/workflows/release.yml` for release automation
- `VERSION` file for centralized version tracking
- `scripts/bump_version.py` for automated version updates
- Detailed usage examples in README.md and README_CN.md
- Error codes section in troubleshooting.md (UVR-Pxxx, UVR-Rxxx, UVR-Exxx, UVR-Txxx, UVR-Oxxx)
- Quick reference table for change types and validation layers
- **JSON Schema output format** in output-contract.md for multi-agent collaboration
- Structured evidence output (screenshots, logs, state_snapshots)
- Machine-readable verdict with confidence level
- Error code integration in findings array

## [1.1.0] - 2026-04-26

### Added
- Version number in SKILL.md frontmatter (`version: 1.1.0`)
- `validation-config.example.yaml` - Example configuration file for project-specific settings
- `references/troubleshooting.md` - Troubleshooting guide for common issues
- Preflight checks section to verify skill dependencies before execution
- Mermaid decision flowchart in route-matrix.md
- Installation section in SKILL.md

### Changed
- Improved `openai.yaml` with version info and capabilities
- Standardized reference paths with version pinning syntax
- Clarified "Project-Specific Acceptance Focus" to reference external config file

### Fixed
- Clarified recovery steps when child skills fail or timeout

## [1.0.0] - 2025-12-01

### Added
- Initial release
- Core validation routing logic with four-layer hierarchy
- Route matrix for change classification
- Runtime probes for PlayMode debugging
- Output contract for validation reports