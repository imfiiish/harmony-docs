---
title: "OpenSL ES音频录制示例调用崩溃"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-audio-3
fileName: faqs-audio-3
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 媒体开发 > 音频和视频 > 音频（Audio）"
updated: "2026-10-27 03:22:35"
---
# OpenSL ES音频录制示例调用崩溃

#### 问题现象

OpenSL ES音频录制接口调用失败，程序崩溃。报错日志信息如下：

08-06 00:39:20.042 5198-5219/? E C02b00/AudioFramework: [audio_service_client.cpp] Client doesn't have MICROPHONE permission

#### 解决措施

需要申请ohos.permission.MICROPHONE权限。详情请参见[开放权限（用户授权）](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/permissions-for-all-user)。
