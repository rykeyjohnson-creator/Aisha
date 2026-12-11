#!/usr/bin/env python3
"""Replace AntiGem -> Aisha inside Kotlin string literals only (never identifiers, package names or file names)."""
import sys, pathlib, re

def replace_in_literals(src: str) -> tuple[str, int]:
    out = []
    i = 0
    n = len(src)
    count = 0
    while i < n:
        c = src[i]
        # comments: copy verbatim (avoids touching quotes inside comments)
        if src.startswith("//", i):
            j = src.find("\n", i)
            j = n if j == -1 else j
            out.append(src[i:j]); i = j; continue
        if src.startswith("/*", i):
            j = src.find("*/", i + 2)
            j = n if j == -1 else j + 2
            out.append(src[i:j]); i = j; continue
        if src.startswith('"""', i):
            j = src.find('"""', i + 3)
            j = n if j == -1 else j + 3
            body = src[i:j]
            new = body.replace("AntiGem", "Aisha")
            count += body.count("AntiGem")
            out.append(new); i = j; continue
        if c == '"':
            j = i + 1
            while j < n:
                if src[j] == "\\":
                    j += 2; continue
                if src[j] == '"':
                    j += 1; break
                if src[j] == "\n":
                    break
                j += 1
            body = src[i:j]
            new = body.replace("AntiGem", "Aisha")
            count += body.count("AntiGem")
            out.append(new); i = j; continue
        out.append(c); i += 1
    return "".join(out), count

total_files = 0
total_hits = 0
for p in pathlib.Path("app/src").rglob("*.kt"):
    s = p.read_text(encoding="utf-8")
    if "AntiGem" not in s:
        continue
    new, c = replace_in_literals(s)
    if c:
        p.write_text(new, encoding="utf-8")
        total_files += 1
        total_hits += c
        print(f"{c:3d}  {p}")
print(f"\n{total_hits} strings in {total_files} files")
