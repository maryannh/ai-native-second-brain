"""Dependency-free structural check. Run: python starter/validate.py [template-root]."""
from pathlib import Path
import re
import sys

root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "template"
required = ["README.md", "AGENTS.md", "governance.md", "information-sources.md",
            "knowledge-gaps.md", "knowledge/README.md", "decisions/README.md",
            "templates/README.md", "templates/knowledge-record.md",
            "templates/evidence-record.md", "templates/decision-record.md"]
errors = []
for name in required:
    if not (root / name).is_file():
        errors.append("Missing: " + name)
for folder in [root, *root.rglob("*")]:
    if folder.is_dir() and not any(p.startswith(".") for p in folder.relative_to(root).parts):
        if not (folder / "README.md").is_file():
            errors.append("Missing index: " + str(folder))
for file in root.rglob("*.md"):
    for target in re.findall(r"\]\(([^)]+)\)", file.read_text(encoding="utf-8")):
        if "://" in target or target.startswith(("mailto:", "#")):
            continue
        target = target.split("#", 1)[0]
        if target and not (file.parent / target).exists():
            errors.append(f"Broken link: {file}: {target}")
for error in errors:
    print(error)
print(f"{len(errors)} structural errors; semantic conformance not assessed.")
sys.exit(bool(errors))
