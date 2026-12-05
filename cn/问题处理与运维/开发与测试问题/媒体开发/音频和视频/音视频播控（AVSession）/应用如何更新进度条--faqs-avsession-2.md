---
title: "应用如何更新进度条"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-avsession-2
fileName: faqs-avsession-2
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 媒体开发 > 音频和视频 > 音视频播控（AVSession）"
updated: "2026-10-27 03:22:35"
---
# 应用如何更新进度条

如果应用希望在播控中心支持进度显示和控制，需要将资源的时长信息设置给AVSession，并注册seek的回调接口以响应系统的进度控制。应用可以在倍速或播放状态发生变化时更新进度条，以节约系统资源。

#### 参考链接

[实现进度条控制功能](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/avsession-access-scene#实现进度条控制功能)
