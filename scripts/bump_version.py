#!/usr/bin/env python3
"""
Version bump script for unity-validation-router.
Updates version across all relevant files.

Usage:
    python scripts/bump_version.py <new_version>

Example:
    python scripts/bump_version.py 1.2.0
"""

import re
import sys
import os
from datetime import datetime

def get_project_root():
    """Get the project root directory."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.dirname(script_dir)

def update_version_file(root, new_version):
    """Update VERSION file."""
    version_file = os.path.join(root, 'VERSION')
    with open(version_file, 'w') as f:
        f.write(new_version)
    print(f"Updated VERSION: {new_version}")

def update_skill_md(root, new_version):
    """Update SKILL.md frontmatter."""
    skill_file = os.path.join(root, 'SKILL.md')
    with open(skill_file, 'r') as f:
        content = f.read()

    # Update version in frontmatter
    content = re.sub(
        r'^version:\s*"[^"]+"',
        f'version: "{new_version}"',
        content,
        count=1
    )

    with open(skill_file, 'w') as f:
        f.write(content)
    print(f"Updated SKILL.md version: {new_version}")

def update_openai_yaml(root, new_version):
    """Update agents/openai.yaml."""
    yaml_file = os.path.join(root, 'agents', 'openai.yaml')
    with open(yaml_file, 'r') as f:
        content = f.read()

    content = re.sub(
        r'^  version:\s*"[^"]+"',
        f'  version: "{new_version}"',
        content,
        count=1
    )

    with open(yaml_file, 'w') as f:
        f.write(content)
    print(f"Updated agents/openai.yaml version: {new_version}")

def update_readme(root, new_version):
    """Update README.md and README_CN.md."""
    for readme in ['README.md', 'README_CN.md']:
        readme_file = os.path.join(root, readme)
        with open(readme_file, 'r') as f:
            content = f.read()

        # Update version string
        content = re.sub(
            r'当前版本：\s*\*?\*?[\d.]+\*?\*?',
            f'当前版本：**{new_version}**',
            content
        )
        content = re.sub(
            r'Current version:\s*\*?\*?[\d.]+\*?\*?',
            f'Current version: **{new_version}**',
            content
        )

        with open(readme_file, 'w') as f:
            f.write(content)
        print(f"Updated {readme} version: {new_version}")

def update_changelog(root, new_version):
    """Add new version section to CHANGELOG.md."""
    changelog_file = os.path.join(root, 'CHANGELOG.md')
    with open(changelog_file, 'r') as f:
        content = f.read()

    today = datetime.now().strftime('%Y-%m-%d')

    # Replace [Unreleased] section or add new version
    if '## [Unreleased]' in content:
        content = content.replace(
            '## [Unreleased]',
            f'## [{new_version}] - {today}'
        )
    else:
        # Add new version after header
        header_match = re.search(r'^# Changelog.*?\n\n', content, re.MULTILINE)
        if header_match:
            insert_pos = header_match.end()
            new_section = f'## [{new_version}] - {today}\n\n### Added\n- \n\n### Changed\n- \n\n### Fixed\n- \n\n'
            content = content[:insert_pos] + new_section + content[insert_pos:]

    with open(changelog_file, 'w') as f:
        f.write(content)
    print(f"Updated CHANGELOG.md: {new_version}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python scripts/bump_version.py <new_version>")
        print("Example: python scripts/bump_version.py 1.2.0")
        sys.exit(1)

    new_version = sys.argv[1]

    # Validate version format
    if not re.match(r'^\d+\.\d+\.\d+$', new_version):
        print(f"Invalid version format: {new_version}")
        print("Expected format: X.Y.Z (e.g., 1.2.0)")
        sys.exit(1)

    root = get_project_root()

    print(f"Bumping version to {new_version}...")
    print("-" * 40)

    update_version_file(root, new_version)
    update_skill_md(root, new_version)
    update_openai_yaml(root, new_version)
    update_readme(root, new_version)
    update_changelog(root, new_version)

    print("-" * 40)
    print(f"Version bumped to {new_version} successfully!")
    print("\nNext steps:")
    print("1. Review CHANGELOG.md and fill in the changes")
    print("2. Commit changes: git add -A && git commit -m 'Bump version to {}'".format(new_version))
    print("3. Create tag: git tag v{}".format(new_version))
    print("4. Push: git push origin master --tags")

if __name__ == '__main__':
    main()