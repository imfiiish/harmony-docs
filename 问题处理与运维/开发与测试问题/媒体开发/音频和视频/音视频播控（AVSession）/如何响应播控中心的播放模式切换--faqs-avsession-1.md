---
title: "如何响应播控中心的播放模式切换"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-avsession-1
fileName: faqs-avsession-1
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 媒体开发 > 音频和视频 > 音视频播控（AVSession）"
updated: "2026-10-27 03:22:35"
---
# 如何响应播控中心的播放模式切换

应用创建AVSession后，需监听系统切换播放模式的接口，以处理播控中心的控制命令。目前支持四种播放模式：顺序播放、随机播放、单曲循环和列表循环。收到回调时，应用将获取当前的播放模式，并可自行决定下一个播放模式，然后将新的播放模式设置给AVSession。

#### 参考链接

[实现循环模式功能](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/avsession-access-scene#实现循环模式功能)
