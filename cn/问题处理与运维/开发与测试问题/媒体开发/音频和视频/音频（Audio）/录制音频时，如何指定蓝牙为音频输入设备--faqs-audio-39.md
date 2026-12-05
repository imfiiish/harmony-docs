---
title: "录制音频时，如何指定蓝牙为音频输入设备"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-audio-39
fileName: faqs-audio-39
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 媒体开发 > 音频和视频 > 音频（Audio）"
updated: "2026-10-27 03:22:44"
---
# 录制音频时，如何指定蓝牙为音频输入设备

#### 问题现象

音频录制时，如何在连接蓝牙耳机之后指定蓝牙作为音频输入设备？

#### 背景知识

- AVInputCastPicker是录音设备选择组件，可用于切换音频输入设备，仅在PC/2in1设备可用。
- 应用音频输入时，系统会根据音频流类型选择对应的输入设备，如果默认音频输入设备不满足应用需求，应用可通过setBluetoothAndNearlinkPreferredRecordCategory或selectMediaInputDevice实现音频输入设备切换。

#### 解决方案

1. API 20后，在PC/2in1设备上，在需要切换设备的通话界面创建AVInputCastPicker组件，实现音频输入设备的选择。具体实现可参考：切换通话输入设备。
2. API 21后，应用可使用AudioSessionManager的setBluetoothAndNearlinkPreferredRecordCategory设置应用程序的输入设备选择偏好，当蓝牙或星闪设备上线时生效。
3. API 21后，应用可使用AudioSessionManager的selectMediaInputDevice选择音频输入设备。
