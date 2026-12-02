---
name: codex-faster-whisper
description: "用本机已有语音模型离线转写，按片段输出文字和时间戳；通过 FFmpeg 解码音频。"
---

# 离线语音转写

Use a locally installed faster-whisper model with FFmpeg. Run scripts/transcribe_local.py --help for inputs. The helper takes an explicit model directory, converts the source to a mono waveform, and writes timestamped segments. Compare a sample against the actual audio.

Use the project’s authorized toolchain and assets. Verify the expected output on the target; do not treat installation or a preview as a completed export.
