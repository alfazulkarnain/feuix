#!/usr/bin/env python3
"""Validate the skill tree: frontmatter, relative links, orphan files. Usage: validate.py [root | --selftest]"""
import re, sys, tempfile
from pathlib import Path

SKIP = {"docs", ".git"}
LINK = re.compile(r"\]\(([^)\s]+)\)")
FENCE = re.compile(r"^(```|~~~).*?^\1", re.S | re.M)


def frontmatter(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    # shortcut: single-line `key: value` only, switch to a YAML parser if multi-line values are needed
    return dict(l.split(":", 1) for l in m.group(1).splitlines() if ":" in l)


def validate(root):
    root = Path(root).resolve()
    errors, warnings, linked = [], [], set()
    files = [p for p in root.rglob("*.md")
             if p.relative_to(root).parts[0] not in SKIP and p.name != "context.md"]
    if not (root / "SKILL.md").is_file():
        errors.append("SKILL.md: missing at root")
    for p in files:
        rel, text = p.relative_to(root), p.read_text(encoding="utf-8")
        if p.name == "SKILL.md":
            fm = frontmatter(text)
            if fm is None:
                errors.append(f"{rel}: no frontmatter")
            else:
                fm = {k.strip(): v.strip() for k, v in fm.items()}
                name, desc = fm.get("name", ""), fm.get("description", "")
                if not re.fullmatch(r"[a-z0-9-]{1,64}", name):
                    errors.append(f"{rel}: bad name {name!r}")
                if not desc or len(desc) > 1024 or "<" in desc or ">" in desc:
                    errors.append(f"{rel}: description empty, over 1024 chars, or has < >")
                if ": " in desc and desc[:1] not in "\"'":
                    errors.append(f"{rel}: unquoted description contains ': ' (invalid YAML)")
            if text.count("\n") > 500:
                warnings.append(f"{rel}: over 500 lines")
        if re.search(r"\.pdf\b", text, re.I):
            errors.append(f"{rel}: mentions a PDF")
        for target in LINK.findall(FENCE.sub("", text)):
            if re.match(r"[a-z]+:|#", target):
                continue
            dest = (p.parent / target.split("#")[0]).resolve()
            if not dest.exists() or root not in dest.parents:
                errors.append(f"{rel}: broken link {target}")
            elif dest != p:
                linked.add(dest)
    for p in files:
        parts = p.relative_to(root).parts
        needs_link = "references" in parts or "examples" in parts or (parts[0] == "modules" and p.name == "SKILL.md")
        if needs_link and p not in linked:
            errors.append(f"{p.relative_to(root)}: orphan, nothing links to it")
    return errors, warnings


def selftest():
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "references").mkdir()
        (root / "references/lonely.md").write_text("x")
        (root / "SKILL.md").write_text("---\nname: Bad Name\ndescription: ok\n---\n[x](nope.md)\n")
        errors = " | ".join(validate(root)[0])
        for expected in ("bad name", "broken link nope.md", "orphan"):
            assert expected in errors, (expected, errors)
        (root / "SKILL.md").write_text("---\nname: ok\ndescription: ok\n---\n[x](references/lonely.md)\n")
        assert validate(root) == ([], []), validate(root)
    print("selftest ok")


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        selftest()
    else:
        errors, warnings = validate(sys.argv[1] if sys.argv[1:] else Path(__file__).parent.parent)
        for w in warnings:
            print("WARN ", w)
        for e in errors:
            print("ERROR", e)
        print(f"{len(errors)} error(s), {len(warnings)} warning(s)")
        sys.exit(1 if errors else 0)
