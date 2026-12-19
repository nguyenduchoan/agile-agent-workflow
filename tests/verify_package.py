#!/usr/bin/env python3
"""Check the distributed files without importing or executing the installer."""

import json
import os
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/agile-agent-workflow"
SKILL = PLUGIN / "skills" / PLUGIN.name
REQUIRED = {
    "LICENSE", "SKILL.md", "skill-manifest.txt", "agents/openai.yaml",
    "assets/mark.svg", "assets/logo.png", "scripts/init.py", "scripts/workflow.py",
}


def check() -> None:
    for path in PLUGIN.rglob("*"):
        if path.is_symlink():
            raise ValueError(f"Linked plugin path: {path.relative_to(ROOT)}")
    manifest = (SKILL / "skill-manifest.txt").read_text(encoding="utf-8").splitlines()
    actual = sorted(p.relative_to(SKILL).as_posix() for p in SKILL.rglob("*")
                    if p.is_file() and "__pycache__" not in p.parts)
    if actual != manifest or not REQUIRED.issubset(manifest):
        raise ValueError("The sorted manifest must include every skill file exactly once")
    for name in manifest:
        if name not in REQUIRED and not re.fullmatch(r"references/[^/]+\.md", name):
            raise ValueError(f"Unexpected runtime file: {name}")
        if (SKILL / name).stat().st_size == 0:
            raise ValueError(f"Empty runtime file: {name}")
    for path in (ROOT / "install-agile.sh", SKILL / "scripts/init.py", SKILL / "scripts/workflow.py",
                 ROOT / "agile-software-delivery/scripts/init.py", ROOT / "agile-software-delivery/scripts/workflow.py"):
        if (not path.is_file() or path.is_symlink() or not os.access(path, os.X_OK)
                or path.stat().st_mode & 0o022):
            raise ValueError(f"Invalid executable or permissions: {path.relative_to(ROOT)}")
    portable = json.loads((PLUGIN / "plugin.json").read_text(encoding="utf-8"))
    claude = json.loads((PLUGIN / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    metadata = (SKILL / "SKILL.md").read_text(encoding="utf-8").split("\n---\n", 1)[0]
    helper = (SKILL / "scripts/workflow.py").read_text(encoding="utf-8")
    version = re.search(r'(?m)^__version__ = "(\d+\.\d+\.\d+)"$', helper)
    if not version or f'version: "{version[1]}"' not in metadata or f"name: {PLUGIN.name}\n" not in metadata:
        raise ValueError("Skill, helper and directory identity disagree")
    for host in (portable, claude):
        if host["name"] != PLUGIN.name or host["version"] != version[1]:
            raise ValueError("Host manifest disagrees with the skill identity")
    print(f"Verified {PLUGIN.name} {version[1]} with {len(manifest)} skill files and both host manifests.")


if __name__ == "__main__":
    try:
        check()
    except (KeyError, ValueError, OSError) as exc:
        sys.exit(str(exc))
