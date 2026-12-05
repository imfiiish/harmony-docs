---
title: "如何查询和监听最高优先级输出设备信息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-audio-59
fileName: faqs-audio-59
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 媒体开发 > 音频和视频 > 音频（Audio）"
updated: "2026-10-27 03:22:46"
---
# 如何查询和监听最高优先级输出设备信息

#### 问题现象

如何查询或监听最高优先级输出设备变化信息，例如切换扬声器听筒。

#### 解决方案

[getPreferOutputDeviceForRendererInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-audio-audioroutingmanager#getpreferoutputdeviceforrendererinfo10)接口可查询优先级最高的输出设备。

[on('preferOutputDeviceChangeForRendererInfo')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-audio-audioroutingmanager#onpreferoutputdevicechangeforrendererinfo10)回调方法，可以监听最高优先级输出设备变化事件（当最高优先级输出设备发生变化时触发）。

注意事项：

- 当设备信息是蓝牙设备，且需要获取蓝牙设备名称，MAC地址等信息时，需要申请权限允许应用查看蓝牙的配置ohos.permission.USE_BLUETOOTH。
- 如果在音频流运行中切换其他设备，只会影响本次音频流，当音频流结束后，仍然会切回原默认优先级最高的设备。
- VOIP音频流不用时，需及时release释放掉，否则也会影响监听触发回调事件。
- audioSessionManager模块setDefaultOutputDevice切换默认输出设备时，不需要重复调用activateAudioSession激活audioSessionManager，否则会被重复监听到。
