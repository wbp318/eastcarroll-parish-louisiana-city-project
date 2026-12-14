"""CI doc checks: every Markdown doc has a Mermaid diagram, fences are balanced, relative links resolve."""
import pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
KINDS = ("flowchart", "graph", "gantt", "sequenceDiagram", "classDiagram", "stateDiagram", "erDiagram",
         "journey", "pie", "mindmap", "timeline", "quadrantChart", "gitGraph", "sankey", "xychart")
try:
    TRACKED = set(subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split("\n"))
except Exception:
    TRACKED = None   # not a git checkout: fall back to the filesystem

def in_repo(target):
    rel = target.relative_to(ROOT).as_posix() if ROOT in target.parents or target == ROOT else None
    if rel is None:
        return False
    if TRACKED is None:
        return target.exists()
    return rel in TRACKED or any(t.startswith(rel.rstrip("/") + "/") for t in TRACKED)

docs = [p for p in ROOT.rglob("*.md") if ".git" not in p.parts and ".github" not in p.parts and "node_modules" not in p.parts]
errors = []
for p in sorted(docs):
    rel = p.relative_to(ROOT).as_posix()
    text = p.read_text(encoding="utf-8")
    if text.count("```") % 2:
        errors.append(f"{rel}: unbalanced ``` fences")
    prose = re.sub(r"```.*?```", "", text, flags=re.S)
    if "`" in prose:
        errors.append(f"{rel}: inline backticks found - use plain text or a direct file link")
    if re.search(r"\]\([^)]*\\\\", text):
        errors.append(f"{rel}: backslash in a link target")
    blocks = re.findall(r"```mermaid\n(.*?)```", text, flags=re.S)
    if not blocks:
        errors.append(f"{rel}: no ```mermaid diagram (every doc needs one)")
    for i, b in enumerate(blocks, 1):
        first = b.strip().split("\n", 1)[0].strip()
        if not first.startswith(KINDS):
            errors.append(f"{rel}: mermaid block {i} starts with '{first[:30]}', not a known diagram type")
        if b.count("[") != b.count("]") or b.count("(") != b.count(")"):
            errors.append(f"{rel}: mermaid block {i} has unbalanced brackets")
    for m in re.finditer(r"\]\((?!https?://|#|mailto:)([^)\s]+)\)", text):
        target = (p.parent / m.group(1).split("#")[0]).resolve()
        if m.group(1).split("#")[0] and not in_repo(target):
            errors.append(f"{rel}: broken relative link {m.group(1)}")
print(f"checked {len(docs)} markdown files")
for e in errors:
    print("ERROR", e)
sys.exit(1 if errors else 0)
