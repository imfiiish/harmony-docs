---
title: "播放短促提示音（如点赞、收藏、新消息等场景的提示音或音效），应该如何处理"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-audio-8
fileName: faqs-audio-8
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 媒体开发 > 音频和视频 > 音频（Audio）"
updated: "2026-10-27 03:22:36"
---
# 播放短促提示音（如点赞、收藏、新消息等场景的提示音或音效），应该如何处理

- 推荐优先使用SoundPool，若应用使用SoundPool开发音频播放功能，且StreamUsage指定为Music、Movie、AudioBook等类型，播放短音，则其申请焦点时默认为并发模式，不会影响其他音频。
- 若应用不希望使用SoundPool，并且当前使用的流类型会打断其他音频播放，推荐使用AudioSession相关接口，指定为MIX_WITH_OTHERS策略。
