# -*- coding: utf-8 -*-
"""CoDive · 当班助手：阻塞等用户的下一句话（只认 OWNER），给 Codex 桌面会话的语音当班循环用。
用法: python wait_owner.py [--offset N] [--timeout 35] [--rt 目录]
  - 不给 --offset：从 call.log 当前末尾开始（不回放旧话）。
  - 最多等 timeout 秒（默认 35）；有新 OWNER 立刻返回。
输出一行 JSON：{"ok":true,"offset":新偏移,"items":[{"speaker","text","sim","dur"}...],"ended":false}
ended=true = 通话已挂断（call.on 没了）且这段时间没有新话 → 当班循环该收尾了。"""
import sys, os, json, time, re
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
args = sys.argv[1:]
def arg(name, default=None):
    return args[args.index(name) + 1] if name in args else default
RT = Path(arg("--rt", str(HERE / "runtime")))
CALL_LOG = RT / "call.log"; CALL_ON = RT / "call.on"
timeout = float(arg("--timeout", "35"))
LINE = re.compile(r"^\[(\d\d:\d\d:\d\d)\]\s+(OWNER:(\S+)|bg)\s+\S+\s+dur=([\d.]+)\s+sim=(\S+)\s+best=\S*\s*\|\s?(.*)$")
def size():
    try: return CALL_LOG.stat().st_size
    except FileNotFoundError: return 0
off = arg("--offset")
off = int(off) if off not in (None, "") else size()
t0 = time.time(); items = []
while True:
    try:
        st = CALL_LOG.stat()
        if st.st_size < off: off = 0
        if st.st_size > off:
            with open(CALL_LOG, "rb") as f:
                f.seek(off); data = f.read(st.st_size - off)
            cut = data.rfind(b"\n")
            if cut >= 0:
                chunk = data[:cut + 1]; off += cut + 1
                for raw in chunk.decode("utf-8", "replace").splitlines():
                    m = LINE.match(raw.strip())
                    if not m: continue
                    if m.group(2) != "bg":
                        try: sim = float(m.group(5))
                        except ValueError: sim = None
                        items.append({"speaker": m.group(3), "text": (m.group(6) or "").strip(), "sim": sim, "dur": float(m.group(4))})
    except FileNotFoundError:
        pass
    if items: break
    if not CALL_ON.exists(): break
    if time.time() - t0 >= timeout: break
    time.sleep(0.2)
print(json.dumps({"ok": True, "offset": off, "items": items, "ended": (not CALL_ON.exists()) and not items}, ensure_ascii=False), flush=True)
