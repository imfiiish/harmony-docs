---
title: "蓝牙BLE广播是否支持自定义广播Type数据"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-connectivity-kit-new-00002
fileName: faqs-connectivity-kit-new-00002
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 网络 > 短距通信（Connectivity）"
updated: "2026-10-27 03:22:27"
---
# 蓝牙BLE广播是否支持自定义广播Type数据

#### 问题现象

使用BLE广播时，通过nRF Connect工具解析广播包数据，获取的数据类型Type均为0xFF（厂商私有数据），没有0x01（广告标记位）、0x09（设备名称）等其他类型数据。是否可以自定义广播Type数据？

#### 解决方案

当前API不支持直接设置任意的AD Type值，不同字段对应不同的AD Type，具体如下：

| 字段 | AD Type |
| --- | --- |
| serviceUuids（服务UUID声明） | 0x02/0x03/0x06/0x07 |
| [serviceData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-bluetooth-ble#servicedata)（服务数据，带UUID的自定义数据） | 0x16 |
| [manufactureData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-bluetooth-ble#manufacturedata)（厂商私有数据） | 0xFF |
| includeDeviceName: true（设备名称） | 0x09 |

可以通过[serviceData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-bluetooth-ble#servicedata)（0x16）、includeDeviceName（0x09）等字段来使用蓝牙规范中定义的其他AD Type，而非所有数据都必须通过[manufactureData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-bluetooth-ble#manufacturedata)（0xFF）发送。

更多BLE广播相关内容可参考[BLE广播流程](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/ble-development-guide#ble广播流程)。
