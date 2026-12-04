import io, os, sys
BASE = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(BASE, "game_source.py")
s = io.open(p, "r", encoding="utf-8").read()

i = s.find("function __boot(msg){")
if i < 0:
    print("[OK] debug overlay already removed")
else:
    j = s.find("</script>", i)
    if j < 0:
        print("[FATAL] cannot locate end of head script"); sys.exit(2)
    repl = ('window.addEventListener("error",function(ev){\n'
            '  try{console.error("[DragonRrr]",ev.message,ev.filename,ev.lineno);}catch(e){}\n'
            '});\n')
    s = s[:i] + repl + s[j:]
    io.open(p, "w", encoding="utf-8", newline="\n").write(s)
    print("[OK] removed boot overlay + boot check (it fired after the start screen closed)")

if "__boot" in s:
    print("[WARN] leftover __boot reference"); sys.exit(3)
if "window.WebSocket=W;" not in s:
    print("[FATAL] port shim was damaged"); sys.exit(4)
for m in ("makeCore", "applyLocale", "startVeil", "winSfx", "free_girl"):
    if m not in s:
        print("[FATAL] game source lost " + m); sys.exit(5)
print("[OK] game source intact, nothing can cover the interface now")