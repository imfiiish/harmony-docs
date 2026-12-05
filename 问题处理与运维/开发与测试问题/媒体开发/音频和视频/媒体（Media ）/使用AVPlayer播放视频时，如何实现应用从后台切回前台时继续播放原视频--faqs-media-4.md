---
title: "使用AVPlayer播放视频时，如何实现应用从后台切回前台时继续播放原视频"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-media-4
fileName: faqs-media-4
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 媒体开发 > 音频和视频 > 媒体（Media ）"
updated: "2026-10-27 03:22:35"
---
# 使用AVPlayer播放视频时，如何实现应用从后台切回前台时继续播放原视频

在切换到前台的生命周期方法onPageShow()里调用AVPlayer的播放方法[avPlayer.play()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-media-avplayer#play9)，并在切换到后台的生命周期方法onPageHide()里调用AVPlayer的暂停方法[avPlayer.pause()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-media-avplayer#pause9)即可。
