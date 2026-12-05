---
title: "如何实现使用AVPlayer播放音频的过程中打断当前播放去播放另一个音频"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-media-3
fileName: faqs-media-3
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 媒体开发 > 音频和视频 > 媒体（Media ）"
updated: "2026-10-27 03:22:35"
---
# 如何实现使用AVPlayer播放音频的过程中打断当前播放去播放另一个音频

需要先调用[reset()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-media-avplayer#reset9)打断前一个音频，然后切换音频源。因为reset()是异步的，所以调用reset()的语句需加上await关键字。
