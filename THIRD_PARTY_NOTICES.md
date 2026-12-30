# 第三方组件与模型声明

本项目的 MIT 许可见 `LICENSE`，只覆盖本项目自己的代码。下面这些第三方组件/模型**随本仓库一起分发**（或由 pip 安装），各自遵循其上游许可证。

| 组件 | 用途 | 许可证（以上游仓库为准） |
|---|---|---|
| Electron（`vendor/electron`） | 浮窗运行时 | MIT |
| sherpa-onnx / sherpa-onnx-node、sherpa-onnx-win-x64（`vendor/node_modules`） | 本机语音识别与声纹推理 | Apache-2.0 |
| SenseVoice 模型 `sherpa-onnx-sense-voice-zh-en-ja-ko-yue-int8-2024-07-17`（`vendor/models/sensevoice`） | 语音转写 | 模型卡与 FunAudioLLM/SenseVoice 仓库许可（MIT） |
| 3D-Speaker 模型 `3dspeaker_eres2net_base_sv_zh-cn_3dspeaker_16k.onnx`（`vendor/models/speaker`） | 声纹向量 | 模型卡与 3D-Speaker 仓库许可（Apache-2.0） |
| edge-tts（Python 包）+ Microsoft Edge 在线朗读服务 | 文字转语音 | 包为 LGPL-3.0；服务受微软条款约束 |
| FFmpeg（可选，外部） | mp3→wav、音量调整 | LGPL/GPL（视构建而定），未随包分发；从 PATH 或 `CODIVE_FFMPEG` 找 |
| Python 包：numpy、scipy、sounddevice、mss、Pillow、opencv-python、pyautogui、pyperclip、PyGetWindow、pywin32 | 采集、截屏、摄像头、键鼠 | 各包上游许可（BSD / MIT / HPND / Apache-2.0 / PSF 等） |
| DeepSeek API（可选） | 浮窗「快脑」 | DeepSeek 服务条款 |
| OpenAI Codex CLI/桌面端 | 当班对话与工具调用 | OpenAI 条款 |

模型来源（随仓库副本的原始出处）：
- `https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-int8-2024-07-17.tar.bz2`
- `https://github.com/k2-fsa/sherpa-onnx/releases/download/speaker-recongition-models/3dspeaker_speech_eres2net_base_sv_zh-cn_3dspeaker_16k.onnx`

如与上游许可证文本有出入，以各上游仓库为准。
