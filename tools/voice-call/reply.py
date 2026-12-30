# -*- coding: utf-8 -*-
"""嘴的投递口：把一句话放进 runtime/outbox，CoDive浮窗会说出口（正在通话时立即说，否则排队等接通）。
用法: python reply.py "要说的话"   ｜  echo "话" | python reply.py --stdin"""
import sys, time, json
from pathlib import Path
HERE = Path(__file__).resolve().parent; OB = HERE / "runtime" / "outbox"; OB.mkdir(parents=True, exist_ok=True)
sys.stdout.reconfigure(encoding="utf-8")
text = sys.stdin.read().strip() if "--stdin" in sys.argv else " ".join(sys.argv[1:]).strip()
if not text: print("empty"); sys.exit(2)
p = OB / f"reply-{int(time.time()*1000)}.txt"; p.write_text(text, encoding="utf-8")
print(json.dumps({"ok": True, "queued": p.name, "chars": len(text)}, ensure_ascii=False))
