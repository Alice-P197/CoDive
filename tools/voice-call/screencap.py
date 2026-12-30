# -*- coding: utf-8 -*-
"""眼睛①：屏幕。抓当前屏幕存 PNG（默认 runtime/screen.png，供看）。仅本机、不自动发送。
用法: python screencap.py [--out PATH] [--monitor 0|1|2...] [--list] [--scale 1.0]"""
import sys, json, argparse, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
ap = argparse.ArgumentParser(); ap.add_argument("--out", default=str(HERE / "runtime" / "screen.png")); ap.add_argument("--monitor", type=int, default=1); ap.add_argument("--list", action="store_true"); ap.add_argument("--scale", type=float, default=1.0)
a = ap.parse_args()
import mss
from PIL import Image
sys.stdout.reconfigure(encoding="utf-8")
with mss.mss() as sct:
    if a.list:
        for i, m in enumerate(sct.monitors): print(i, m)
        sys.exit(0)
    mon = sct.monitors[a.monitor if a.monitor < len(sct.monitors) else 0]
    raw = sct.grab(mon)
    img = Image.frombytes("RGB", raw.size, raw.rgb)
    if a.scale != 1.0: img = img.resize((max(1, int(img.width * a.scale)), max(1, int(img.height * a.scale))))
    out = Path(a.out); out.parent.mkdir(parents=True, exist_ok=True); img.save(out)
    print(json.dumps({"ok": True, "path": str(out), "width": img.width, "height": img.height, "monitor": a.monitor, "ts": time.strftime("%H:%M:%S")}, ensure_ascii=False))
