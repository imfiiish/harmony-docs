---
title: "在使用Video组件时，为Video添加本地视频播放源后，立刻播放，为什么会播放失败"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-media-6
fileName: faqs-media-6
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 媒体开发 > 音频和视频 > 媒体（Media ）"
updated: "2026-10-27 03:22:35"
---
# 在使用Video组件时，为Video添加本地视频播放源后，立刻播放，为什么会播放失败

从Video组件加载资源到播放，必须经过加载过程，这需要一定时间。建议将开始播放的逻辑写入Video组件的onPrepared回调函数中，确保资源准备完毕后自动播放。
