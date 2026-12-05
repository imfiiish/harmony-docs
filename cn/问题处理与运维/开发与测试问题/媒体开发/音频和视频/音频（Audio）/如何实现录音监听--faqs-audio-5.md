---
title: "如何实现录音监听"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-audio-5
fileName: faqs-audio-5
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 媒体开发 > 音频和视频 > 音频（Audio）"
updated: "2026-10-27 03:22:35"
---
# 如何实现录音监听

系统音频监听功能在AudioStreamManager内，录音监听可以通过on(type: 'audioCapturerChange', callback: Callback<AudioCapturerChangeInfoArray>): void订阅接口实现。详细可参考链接：[on('audioCapturerChange')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-audio-audiostreammanager#onaudiocapturerchange9)。
