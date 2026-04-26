# Changelog

All notable changes to this skill will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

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