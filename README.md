# CoDive

![Made with GPT](https://img.shields.io/badge/Made%20with-GPT-412991?logo=openai&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
![Platform: Windows 10/11](https://img.shields.io/badge/Platform-Windows%2010%2F11-0078D6?logo=windows&logoColor=white)

作者：小黑喵工作室 · [@Alice-P197](https://github.com/Alice-P197)

Codex 的语音插件：屏幕右下角一个圆形浮窗，点一下、打个响指或喊一声 CoDive 就能接通。接通后你直接说话，当前 Codex 对话实时接你的话——看屏幕、开摄像头、操作鼠标键盘，回答由浮窗念出来。

语音引擎、模型、sherpa-onnx、Electron 都在本仓库内，不依赖外部目录。
<img width="797" height="428" alt="image" src="https://github.com/user-attachments/assets/f96ca4b5-ada0-4a82-a029-b75d840539bd" />

## 功能
- **浮窗**：龙瞳小眼睛 ⇄ 灵动岛，同一壳体弹簧变形；可拖动、可停靠右缘；设置面板内置。
- **打电话**：点浮窗、打响指，或说唤醒词（默认 `CoDive / 助手 / 打电话 / 接电话`）；说「挂了吧」或点一下挂断。
- **接入当前会话**：语音转文字送进当前 Codex 对话，回复由浮窗口播并显示字幕。
- **语音与声纹**：SenseVoice 实时转写；3D-Speaker 声纹只认登记过的人，电视、音乐、旁人滤掉。
- **朗读**：edge-tts，音色、语速、音量、问候语可调。
- **看屏幕**：`screencap.py` 截屏；`screencast.py` 连续画面流。
- **摄像头**：`camcap.py` 抓帧。
- **键鼠**：`control.py` 点击、打字、按键、拖拽、滚动、切换窗口。
- **设置面板**：悬停浮窗左上角的齿轮。

## 安装（Windows 10/11 x64）
需要 Python 3.10+ 和 Node.js 18+。

到 [Releases](https://github.com/Alice-P197/CoDive/releases) 下载 `CoDive-1.0.0-win64.zip` 解压即用；或用 `git clone` 后运行 `setup.ps1`，它会自动下载 Electron 与模型（约 400 MB）。

```powershell
powershell -ExecutionPolicy Bypass -File .\setup.ps1
powershell -ExecutionPolicy Bypass -File .\enroll-voice.ps1 -Name 我
powershell -ExecutionPolicy Bypass -File .\start-codive.ps1
```

把本目录作为 Codex 插件加载（marketplace 指向本目录，启用 `realtime-companion`），在对话里说「打电话」。

## 声纹录入
CoDive 用声纹认人：只有登记过的人说话才会送进对话，没登记时谁说话都被当背景（bg）。

1. 安静环境，对着麦克风自然连续说 5–10 秒。
2. 运行（录 6 秒并自动登记）：
   ```powershell
   powershell -ExecutionPolicy Bypass -File .\enroll-voice.ps1 -Name 我
   ```
   - `-Seconds 10` 录久一点；`-Wav D:\voice.wav` 用已有录音；同名再录会覆盖。
3. 成功会打印 `speakers: 我(dim 512)`；提示「没听到声音」就检查默认输入设备和麦克风权限。
4. `enroll-voice.ps1 -List` 查看，`-Remove 我` 删除。
5. 门槛默认 0.42；偶尔误认电视/旁人时，在设置面板把「相似度门槛」调高（或改 `tools\voice-call\data\voiceprints.json` 的 `threshold`）。

声纹库 `tools\voice-call\data\voiceprints.json` 只在本机，已在 `.gitignore`。

## 目录

```
.codex-plugin/plugin.json       Codex 插件清单
skills/realtime-companion/      SKILL.md：语音当班说明书
app/                            Electron 浮窗（动效 / 字幕 / 设置面板）
tools/voice-call/               语音引擎
  ear.py                        耳朵：VAD 切句、字幕、响指、唤醒词
  judge_daemon.js               判官：声纹先筛 -> SenseVoice 转写
  say.py                        嘴：edge-tts 朗读
  enroll.js                     声纹登记 / 列表 / 删除 / 打分
  reply.py                      口播投递（__call__ / __hangup__）
  wait_owner.py                 当班循环：等下一句 OWNER 的话
  screencap.py / screencast.py  看屏幕 / 连续画面流
  camcap.py                     摄像头
  control.py                    键鼠
  voice_train.py                录音（声纹 / 响指 / 设备列表）
  data/voiceprints.json         声纹库（运行时生成，git 忽略）
  runtime/                      运行态（git 忽略）
vendor/                         Electron、sherpa-onnx-node、模型（由 Release 提供，setup.ps1 自动补齐）
setup.ps1 / enroll-voice.ps1 / start-codive.ps1
```

## 隐私
- 语音、声纹、截屏、摄像头、日志只在本机。
- edge-tts 会把要朗读的文字发给微软语音服务合成语音。
- 摄像头由 `runtime\settings.json` 的 `camera` 控制，默认开。

## 许可
MIT，见 `LICENSE`；第三方组件见 `THIRD_PARTY_NOTICES.md`。
