---
title: "静音播放音频时，如何做到不抢音频焦点"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-audio-9
fileName: faqs-audio-9
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 媒体开发 > 音频和视频 > 音频（Audio）"
updated: "2026-10-27 03:22:36"
---
# 静音播放音频时，如何做到不抢音频焦点

若应用以静音状态开始播放音频或视频，并且希望静音阶段不影响其他音频，后续解除静音时，再以正常策略申请音频焦点，可以调用静音并发播放模式的相关接口。

- 若使用AVPlayer开发音频播放功能(ArkTS)，可以调用setMediaMuted函数。
- 若使用AudioRenderer开发音频播放功能，可调用setSilentModeAndMixWithOthers函数。
- 若使用WebView开发音频播放功能，播放前将流音量设为0，系统默认优先与其他音频流并发，解除静音时申请音频焦点。
