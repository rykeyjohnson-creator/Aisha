#!/usr/bin/env python3
"""Replace Jarvis -> Aisha inside Kotlin string literals, leaving ${...} expressions and identifiers untouched."""
import pathlib
import re

OLD = "Jarvis"
NEW = "Aisha"
# a whole word only: never part of an identifier, JSON field or i18n key
WORD = re.compile(r"(?<![A-Za-z0-9_])Jarvis(?![A-Za-z0-9_])")


def split_interpolations(s: str):
    """Split a literal body into (text, expression) chunks: expressions are ${...}."""
    out = []
    i = 0
    n = len(s)
    buf = []
    while i < n:
        if s.startswith("${", i):
            # find matching close brace, counting nested braces
            depth = 0
            j = i
            while j < n:
                if s[j] == "{":
                    depth += 1
                elif s[j] == "}":
                    depth -= 1
                    if depth == 0:
                        j += 1
                        break
                j += 1
            if buf:
                out.append(("text", "".join(buf)))
                buf = []
            out.append(("expr", s[i:j]))
            i = j
            continue
        buf.append(s[i])
        i += 1
    if buf:
        out.append(("text", "".join(buf)))
    return out


def rewrite(src: str):
    res = []
    i = 0
    n = len(src)
    count = 0
    while i < n:
        if src.startswith("//", i):
            j = src.find("\n", i)
            j = n if j == -1 else j
            res.append(src[i:j]); i = j; continue
        if src.startswith("/*", i):
            j = src.find("*/", i + 2)
            j = n if j == -1 else j + 2
            res.append(src[i:j]); i = j; continue
        if src.startswith('"""', i):
            j = src.find('"""', i + 3)
            j = n if j == -1 else j + 3
            body = src[i + 3:j - 3]
            parts = split_interpolations(body)
            newbody = "".join(WORD.sub(NEW, t) if k == "text" else t for k, t in parts)
            count += len(WORD.findall(body)) - len(WORD.findall(newbody))
            res.append('"""' + newbody + '"""'); i = j; continue
        if src[i] == '"':
            j = i + 1
            while j < n:
                if src[j] == "\\":
                    j += 2; continue
                if src[j] == '"':
                    j += 1; break
                if src[j] == "\n":
                    break
                j += 1
            body = src[i + 1:j - 1]
            parts = split_interpolations(body)
            newbody = "".join(WORD.sub(NEW, t) if k == "text" else t for k, t in parts)
            count += len(WORD.findall(body)) - len(WORD.findall(newbody))
            res.append('"' + newbody + '"'); i = j; continue
        res.append(src[i]); i += 1
    return "".join(res), count


files = 0
hits = 0
for p in pathlib.Path("app/src").rglob("*.kt"):
    s = p.read_text(encoding="utf-8")
    if OLD not in s:
        continue
    new, c = rewrite(s)
    if c:
        p.write_text(new, encoding="utf-8")
        files += 1
        hits += c

j = pathlib.Path("app/src/main/assets/i18n/en.json")
t = j.read_text(encoding="utf-8")
jc = len(WORD.findall(t))
j.write_text(WORD.sub(NEW, t), encoding="utf-8")

print(f"kotlin: {hits} in {files} files; en.json: {jc}")
