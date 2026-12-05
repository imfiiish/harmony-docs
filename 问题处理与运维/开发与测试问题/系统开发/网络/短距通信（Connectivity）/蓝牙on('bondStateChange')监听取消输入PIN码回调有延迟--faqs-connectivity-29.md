---
title: "蓝牙on('bondStateChange')监听取消输入PIN码回调有延迟"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-connectivity-29
fileName: faqs-connectivity-29
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 网络 > 短距通信（Connectivity）"
updated: "2026-10-27 03:22:25"
---
# 蓝牙on('bondStateChange')监听取消输入PIN码回调有延迟

#### 问题现象

在蓝牙扫描到后进行连接，连接成功后30s内再次扫描该设备，会获取到该设备广播数据，然后使用拿到的PIN码在PIN码输入框，取消输入PIN码需要提示用户，点击取消输入后，等待十几秒后才会触发取消的监听。

#### 解决方案

蓝牙connection中PIN码配对状态可以通过[connection.on('bondStateChange')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-bluetooth-connection#connectiononbondstatechange)监听，点击取消之后会将拒绝配对的消息发给对端，收到对端回复后才能认为这次bond的流程结束，等待回调的过程中会有一定的时间差，具体回调的状态可以参考文档[配对失败原因](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-bluetooth-connection#unbondcause12)。
