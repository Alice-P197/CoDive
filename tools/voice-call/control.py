# -*- coding: utf-8 -*-
"""手：电脑操作（pyautogui）。给智能体在用户授意时点鼠标、打字、按键、滚轮、切窗口。
用法:
  python control.py pos
  python control.py move X Y
  python control.py click [X Y] [--double] [--button right]
  python control.py drag X1 Y1 X2 Y2 [--dur 0.4]
  python control.py scroll N            (正=上滚, 负=下滚)
  python control.py type "文字/ascii"  (中文走剪贴板粘贴)
  python control.py key enter|tab|esc|ctrl+s|alt+tab ...
  python control.py windows              列出可见窗口标题
  python control.py focus "标题片段"     把窗口切到前台
  python control.py size                 屏幕分辨率
安全：pyautogui 的左上角急停保留；只执行明确指令。"""
import sys, json, argparse, time
sys.stdout.reconfigure(encoding="utf-8")
import pyautogui
pyautogui.FAILSAFE = True; pyautogui.PAUSE = 0.06
def out(d): print(json.dumps(d, ensure_ascii=False))
cmd = sys.argv[1] if len(sys.argv) > 1 else "pos"
args = sys.argv[2:]
if cmd == "pos": out({"ok": True, "pos": list(pyautogui.position())})
elif cmd == "size": out({"ok": True, "size": list(pyautogui.size())})
elif cmd == "move": pyautogui.moveTo(int(args[0]), int(args[1]), duration=0.15); out({"ok": True, "moved": [int(args[0]), int(args[1])]})
elif cmd == "click":
    nums = [int(x) for x in args if x.lstrip("-").isdigit()]; btn = "right" if "--button" in args and "right" in args else ("middle" if "middle" in args else "left"); clicks = 2 if "--double" in args else 1
    if len(nums) >= 2: pyautogui.click(nums[0], nums[1], clicks=clicks, button=btn, interval=0.08)
    else: pyautogui.click(clicks=clicks, button=btn, interval=0.08)
    out({"ok": True, "click": nums or "current", "button": btn, "clicks": clicks})
elif cmd == "drag": pyautogui.moveTo(int(args[0]), int(args[1])); pyautogui.dragTo(int(args[2]), int(args[3]), duration=float(args[4]) if len(args) > 4 else 0.4, button="left"); out({"ok": True, "drag": args[:4]})
elif cmd == "scroll": out({"ok": True, "scrolled": int(args[0]), "at": list(pyautogui.position())}) if pyautogui.scroll(int(args[0])) is None else None
elif cmd == "type":
    text = " ".join(args) if args else sys.stdin.read()
    try: text.encode("ascii"); pyautogui.write(text, interval=0.02)
    except Exception:
        import pyperclip; old = None
        try: old = pyperclip.paste()
        except Exception: pass
        pyperclip.copy(text); time.sleep(0.15); pyautogui.hotkey("ctrl", "v"); time.sleep(0.15)
        if old is not None:
            try: pyperclip.copy(old)
            except Exception: pass
    out({"ok": True, "typed": len(text)})
elif cmd == "key":
    combo = args[0].lower().split("+"); pyautogui.hotkey(*combo) if len(combo) > 1 else pyautogui.press(combo[0]); out({"ok": True, "key": args[0]})
elif cmd == "windows":
    wins = [w.title for w in pyautogui.getWindowsWithTitle("") if w.title.strip() and w.visible][:40]; out({"ok": True, "windows": wins})
elif cmd == "focus":
    import pygetwindow as gw
    t = " ".join(args); ws = [w for w in gw.getAllWindows() if w.title and t.lower() in w.title.lower() and w.visible]
    if not ws: out({"ok": False, "error": "no window matched", "title": t})
    else:
        w = ws[0]
        try: w.restore()
        except Exception: pass
        try: w.activate()
        except Exception:
            import win32gui, win32con; win32gui.ShowWindow(w._hWnd, win32con.SW_RESTORE); win32gui.SetForegroundWindow(w._hWnd)
        out({"ok": True, "focused": w.title})
else: out({"ok": False, "error": "unknown command " + cmd})

