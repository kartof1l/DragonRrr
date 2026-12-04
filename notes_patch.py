import io, os
BASE = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(BASE, "RELEASE_NOTES.md")
s = io.open(p, encoding="utf-8").read()
line = "- Removed the debug overlay that could cover the game interface (it was a false-positive boot check).\n"
if line not in s:
    k = "## What's new\n\n"
    s = s.replace(k, k + line, 1) if k in s else (s + "\n" + line)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("[OK] release notes updated")