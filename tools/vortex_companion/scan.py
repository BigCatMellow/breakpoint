"""Read-only inventory of explicitly selected, extracted Vortex mod directories."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import stat

FORGE = re.compile(r"DataPC[\w]*\.forge", re.I | re.ASCII)
ENTRY = re.compile(r"\d+_-_(.+?)\.data", re.I)
DOC = {".txt", ".md", ".pdf", ".png", ".jpg", ".jpeg", ".webp"}


def linked(path):
    info = path.lstat()
    return stat.S_ISLNK(info.st_mode) or bool(getattr(info, "st_file_attributes", 0) & 0x400)


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def scan(roots):
    packages, claims, issues = [], {}, []
    seen = set()
    for root in roots:
        root = Path(root).absolute()
        if any(linked(p) for p in [root, *root.parents]) or not root.is_dir():
            raise ValueError("Each mod root must be an existing non-linked directory")
        key = os.path.normcase(str(root.resolve()))
        if key in seen or any(Path(key).is_relative_to(Path(x)) or Path(x).is_relative_to(Path(key)) for x in seen):
            raise ValueError("Mod roots must be distinct and non-overlapping")
        seen.add(key)
        mod = len(packages)
        files = []
        packages.append({"index": mod, "name": root.name, "files": files})
        def visit(folder):
            for path in sorted(folder.iterdir(), key=lambda p: (p.name.casefold(), p.name)):
                rel = path.relative_to(root)
                parts = rel.parts
                record = {"path": rel.as_posix()}
                if linked(path):
                    record["kind"] = "linked_path"
                elif path.is_dir():
                    visit(path)
                    continue
                elif not path.is_file():
                    record["kind"] = "special_file"
                else:
                    parents = [p for p in parts[:-1] if FORGE.fullmatch(p)]
                    match = ENTRY.fullmatch(path.name)
                    ext = path.suffix.casefold()
                    if len(parents) == 1 and FORGE.fullmatch(parts[-2]) and match:
                        target = parents[0].casefold()
                        name = match.group(1).casefold()
                        record.update(kind="atk_entry_candidate", target=target, name_hint=name,
                                      sha256=digest(path), size=path.stat().st_size)
                        claims.setdefault((target, name), []).append({"mod": mod, **record})
                    elif parents:
                        record["kind"] = "nested_or_other_forge_payload"
                    elif ext in DOC:
                        record["kind"] = "documentation_hint"
                    elif ext == ".forge":
                        record["kind"] = "whole_forge"
                    elif ext == ".grbmod":
                        record["kind"] = "grbmod_package"
                    elif ext in {".zip", ".7z", ".rar"}:
                        record["kind"] = "archive_not_extracted"
                    elif ext in {".dll", ".asi", ".exe"}:
                        record["kind"] = "binary_manual_review"
                    else:
                        record["kind"] = "unrecognized"
                files.append(record)
                if record["kind"] not in {"atk_entry_candidate", "documentation_hint"}:
                    issues.append({"mod": mod, "path": record["path"], "reason": record["kind"]})
        visit(root)
        if not any(f["kind"] == "atk_entry_candidate" for f in files):
            issues.append({"mod": mod, "reason": "no_atk_entry_candidates"})
    collisions = []
    for (target, name), entries in sorted(claims.items()):
        if len(entries) > 1:
            collisions.append({"target": target, "name_hint": name,
                               "same_bytes": len({e["sha256"] for e in entries}) == 1,
                               "entries": entries})
    return {"schema": 1, "mode": "read_only", "packages": packages,
            "issues": issues, "possible_name_collisions": collisions,
            "status": "review_required" if issues or collisions else "candidates_only",
            "deployment_verified": False,
            "limits": "Names are hints, not resource IDs; variants, dependencies, archive validity and runtime compatibility are not established."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mod_dirs", nargs="+", type=Path)
    args = parser.parse_args()
    try:
        report = scan(args.mod_dirs)
    except (OSError, ValueError, RuntimeError) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2))
    return 2 if report["status"] == "review_required" else 0


if __name__ == "__main__":
    raise SystemExit(main())
