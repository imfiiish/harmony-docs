---
title: "使用AudioRenderer播放音频时，如何跳转到指定播放位置"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-audio-22
fileName: faqs-audio-22
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 媒体开发 > 音频和视频 > 音频（Audio）"
updated: "2026-10-27 03:22:40"
---
# 使用AudioRenderer播放音频时，如何跳转到指定播放位置

#### 问题根因

跳转播放是播放器功能之一，而AudioRenderer主要用于音频渲染播放，未提供跳转播放API接口。

#### 解决方案

在AudioRenderer注册writeDataCallback时，通过跳转的时间戳，计算出新的offset位置，待下次read音频数据时，从该offset开始读取，就能跳转到指定位置播放了。
