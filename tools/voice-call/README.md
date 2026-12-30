# voice-call · CoDive 的耳朵、嘴、声纹、眼睛和手（随包引擎 v1.0）

> CoDive 自带引擎，全在包内：运行态 `runtime\`；声纹库 `data\voiceprints.json`；依赖在 `..\..\vendor\`（sherpa-onnx-node + SenseVoice / 3D-Speaker 模型）。
> 浮窗：`..\..\app`；Electron：`..\..\vendor\electron\electron.exe`；启动脚本 `..\..\start-codive.ps1`。

## 组成
| 文件 | 作用 |
|---|---|
| `ear.py` | 常驻耳朵（v3.3）：VAD 切句、边说边出 partial 字幕、响指、唤醒词监听；通话中（`runtime\call.on`）写 `runtime\clips\*.wav`，事件写 `runtime\events.jsonl` |
| `judge_daemon.js` | 常驻判官（v3.3）：声纹先筛（3D-Speaker）+ SenseVoice 转写；结果写 `runtime\events.jsonl`（heard/partial/wake）与 `runtime\call.log`；模型与 node 依赖在 `..\..\vendor` |
| `say.py` | 嘴：edge-tts → wav → 默认喇叭同步播（`--rate --voice --vol --stdin`）；播放时写 `runtime\mute.flag` |
| `enroll.js` | 声纹管理：`add 名字 wav...` / `list` / `remove 名字` / `score wav...`；库在 `data\voiceprints.json` |
| `reply.py` | 回话投递口：`python reply.py "话"` → `runtime\outbox\reply-*.txt`，浮窗立即口播 + 字幕；`__call__` 接通、`__hangup__` 挂断 |
| `wait_owner.py` | 当班等待：`--offset N --timeout 35` 阻塞等用户下一句（只认 OWNER），输出一行 JSON：`items` / `offset` / `ended` |
| `screencap.py` | 看屏幕：截当前屏 → `runtime\screen.png`（`--monitor 1|2 --scale .5 --out 路径`） |
| `screencast.py` | 连续画面流：每 N 秒截一帧覆盖写 `runtime\screen_live.png`（`--interval 0.8 --seconds N`） |
| `camcap.py` | 摄像头：抓一帧 → `runtime\cam.jpg`（需 `runtime\settings.json` 里 `"camera": true`，浮窗默认已开） |
| `control.py` | 键鼠：`pos|size|move X Y|click X Y|drag …|scroll N|type "字"|key ctrl+s|windows|focus "标题"` |
| `voice_train.py` | 录音：`devices` / `enroll`（录声纹）/ `snap`（录响指） |

## 说明
- 声纹库初始为空：先用 `..\..\enroll-voice.ps1` 录一个人的声纹，否则谁说话都判 `bg`（背景）不送进对话。
- 判官与声纹登记从 `..\..\vendor` 找 sherpa-onnx 与模型；可用环境变量 `CODIVE_VENDOR` 覆盖。
- 浮窗启动时自动拉起 `ear.py` 和 `judge_daemon.js`，勿重复手动起。
- 运行时产物（`runtime\`）可随时清掉，重启浮窗会重建。
