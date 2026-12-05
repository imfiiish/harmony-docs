---
title: "蓝牙写入数据回调成功，无回复确认信息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-connectivity-39
fileName: faqs-connectivity-39
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 网络 > 短距通信（Connectivity）"
updated: "2026-10-27 03:22:27"
---
# 蓝牙写入数据回调成功，无回复确认信息

#### 问题现象

蓝牙回调提示已经发送成功，但设备没有回复确认信息，排查了设备和特征没有问题。相关核心代码如下：

this.connectDevice.writeCharacteristicValue(characteristic, ble.GattWriteType.WRITE_NO_RESPONSE, this.writeCharacteristicValueCallBack);

#### 解决方案

[writeCharacteristicValue](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-bluetooth-ble#writecharacteristicvalue)方法的writeType参数指定写入特征值的方式：

- WRITE：写入特征值后，对端蓝牙设备需要回复确认；
- WRITE_NO_RESPONSE：写入特征值后，对端蓝牙设备不需要回复。

将ble.GattWriteType.WRITE_NO_RESPONSE，改成ble.GattWriteType.WRITE即可。
