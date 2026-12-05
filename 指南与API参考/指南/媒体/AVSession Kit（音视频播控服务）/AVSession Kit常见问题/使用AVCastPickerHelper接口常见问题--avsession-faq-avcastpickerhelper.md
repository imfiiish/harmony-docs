---
title: "使用AVCastPickerHelper接口常见问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/avsession-faq-avcastpickerhelper
fileName: avsession-faq-avcastpickerhelper
lang: cn
section: "指南与API参考 > 指南 > 媒体 > AVSession Kit（音视频播控服务） > AVSession Kit常见问题"
updated: "2026-11-30 07:05:56"
---
# 使用AVCastPickerHelper接口常见问题

本文汇总音视频应用在使用[AVCastPickerHelper](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-avsession-avcastpickerhelper)接口过程中遇到的典型问题及其定位与解决方法。开发者可结合[媒体会话管理错误码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-avsession)和HiLog日志进一步定位问题。

#### pickerStateChange监听回调被重复触发

**问题现象**

注册了多次[on('pickerStateChange')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-avsession-avcastpickerhelper#onpickerstatechange14)，每次状态变化都收到多个回调。

**可能原因**

若未先注销旧监听而重复调用[on('pickerStateChange')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-avsession-avcastpickerhelper#onpickerstatechange14)，新旧监听均会触发回调。

**解决措施**

若只需执行最新监听，请先调用[off('pickerStateChange')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-avsession-avcastpickerhelper#offpickerstatechange14)注销已有监听后，再重新注册。
