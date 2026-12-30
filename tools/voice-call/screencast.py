# -*- coding: utf-8 -*-
"""连续画面流：每隔 N 秒截一帧覆盖写 runtime/screen_live.png（只留最新帧，不攒历史）。给桌面端 Codex 会话当班的“连续视频流”：智能体在轮询里反复 view_image 最新帧即可。
用法: python screencast.py [--interval 0.8] [--monitor 1] [--out PATH] [--seconds 0(一直跑)]"""
import argparse, time, sys, os
from pathlib import Path
HERE = Path(__file__).resolve().parent
ap = argparse.ArgumentParser(); ap.add_argument("--interval", type=float, default=0.8); ap.add_argument("--monitor", type=int, default=1); ap.add_argument("--out", default=str(HERE / "runtime" / "screen_live.png")); ap.add_argument("--seconds", type=float, default=0)
a = ap.parse_args(); sys.stdout.reconfigure(encoding="utf-8")
import mss
from PIL import Image
out = Path(a.out); out.parent.mkdir(parents=True, exist_ok=True); tmp = out.with_suffix(".tmp.png")
t0 = time.time(); n = 0
with mss.mss() as sct:
    mon = sct.monitors[a.monitor if a.monitor < len(sct.monitors) else 0]
    while True:
        raw = sct.grab(mon); img = Image.frombytes("RGB", raw.size, raw.rgb)
        img.save(tmp); os.replace(tmp, out); n += 1
        if n % 10 == 1: print(f"STREAM frames={n} t={time.strftime('%H:%M:%S')}", flush=True)
        if a.seconds and time.time() - t0 >= a.seconds: break
        time.sleep(a.interval)
print("STREAM_DONE", n, flush=True)
