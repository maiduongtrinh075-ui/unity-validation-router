# Contributing to Unity Validation Router

Thank you for your interest in contributing! This document provides guidelines and instructions for contributing.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [How to Contribute](#how-to-contribute)
- [Development Setup](#development-setup)
- [Pull Request Process](#pull-request-process)
- [Style Guidelines](#style-guidelines)
- [Reporting Issues](#reporting-issues)

## Code of Conduct

Be respectful and constructive. We welcome contributions from everyone.

## How to Contribute

### Reporting Bugs

1. Check existing issues to avoid duplicates
2. Use the issue template if available
3. Include:
   - Clear description of the problem
   - Steps to reproduce
   - Expected vs actual behavior
   - Environment details (OS, Unity version, Claude Code version)

### Suggesting Enhancements

1. Check existing issues for similar suggestions
2. Describe the enhancement clearly
3. Explain why it would be useful
4. Provide examples if possible

### Submitting Changes

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/your-feature-name`)
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## Development Setup

### Prerequisites

- Git
- A text editor (VS Code recommended)
- Claude Code CLI
- Unity Editor (for testing validation flows)
- `unity-cli-loop` package installed

### Local Setup

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/unity-validation-router.git

# Navigate to the directory
cd unity-validation-router

# Ensure unity-cli-loop is available in parent directory
ls ../unity-cli-loop
```

### Testing Your Changes

1. Update the skill files as needed
2. Test with Claude Code by invoking the skill
3. Verify routing decisions match expected behavior
4. Test with a real Unity project if possible

## Pull Request Process

1. **Update Documentation**: If changing behavior, update:
   - `SKILL.md` - Main skill definition
   - `README.md` and `README_CN.md` - User-facing docs
   - Relevant reference files in `references/`

2. **Update Changelog**: Add entries to `CHANGELOG.md`:
   - Use the existing format (Keep a Changelog)
   - Place under `## [Unreleased]` section (create if needed)
   - Categorize: Added, Changed, Fixed, Removed

3. **Version Bump**: If maintainer, update version in:
   - `SKILL.md` frontmatter
   - `agents/openai.yaml`
   - `README.md` and `README_CN.md`

4. **PR Description**: Include:
   - What changes and why
   - Related issue (if any)
   - Testing performed
   - Breaking changes (if any)

5. **Review**: Wait for review and address feedback

## Style Guidelines

### Markdown

- Use proper heading hierarchy (H1 > H2 > H3)
- Include bilingual comments where applicable (see existing files)
- Keep lines under 100 characters when possible
- Use fenced code blocks with language hints

### YAML

- Use 2-space indentation
- Quote strings that contain special characters
- Add comments for complex configurations

### File Naming

- Use lowercase with hyphens: `route-matrix.md`, `runtime-probes.md`
- Match existing naming conventions

### Documentation Style

- Be concise but complete
- Provide examples for complex concepts
- Use tables for structured information
- Include both English and Chinese for user-facing docs

## Project Structure

```
unity-validation-router/
├── SKILL.md                    # Main skill definition (edit carefully)
├── CHANGELOG.md                # Version history (update on changes)
├── README.md                   # English documentation
├── README_CN.md                # Chinese documentation
├── CONTRIBUTING.md             # This file
├── LICENSE                     # MIT License
├── validation-config.example.yaml  # Example config
├── .gitignore                  # Git ignore rules
├── references/                 # Reference documentation
│   ├── route-matrix.md         # Routing decisions
│   ├── runtime-probes.md       # PlayMode debugging
│   ├── output-contract.md      # Report format
│   └── troubleshooting.md      # Problem solutions
└── agents/
    └── openai.yaml             # Agent configuration
```

## Release Process

(Maintainers only)

1. Update version in all relevant files
2. Update `CHANGELOG.md` with release date
3. Create git tag: `git tag v1.x.x`
4. Push tag: `git push origin v1.x.x`
5. Create GitHub release with changelog notes

## Getting Help

- Open an issue for questions
- Check `references/troubleshooting.md` for common issues

Thank you for contributing!