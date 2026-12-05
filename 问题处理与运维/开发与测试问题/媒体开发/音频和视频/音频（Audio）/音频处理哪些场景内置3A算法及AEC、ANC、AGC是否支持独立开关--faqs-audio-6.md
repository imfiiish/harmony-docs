---
title: "音频处理哪些场景内置3A算法及AEC、ANC、AGC是否支持独立开关"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-audio-6
fileName: faqs-audio-6
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 媒体开发 > 音频和视频 > 音频（Audio）"
updated: "2026-10-27 03:22:36"
---
# 音频处理哪些场景内置3A算法及AEC、ANC、AGC是否支持独立开关

3A算法：指声学回声消除（Acoustic Echo Cancellation, AEC）、背景噪声抑制（Active Noise Control, ANC）和自动增益控制（Automatic Gain Control, AGC）三种音频处理算法。

配置为STREAM_USAGE_VOICE_COMMUNICATION的音频流在运行时会自动启用3A算法。普通录音场景不会启用3A，仅在VoIP通话时才会启用。在播放音频流时，需要配置相应的StreamUsage类型。

#### 参考链接

[AudioCapturer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-audio-audiocapturer)
