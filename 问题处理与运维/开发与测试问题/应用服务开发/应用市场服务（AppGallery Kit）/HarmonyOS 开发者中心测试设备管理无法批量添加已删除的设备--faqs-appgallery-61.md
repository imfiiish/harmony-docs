---
title: "HarmonyOS 开发者中心测试设备管理无法批量添加已删除的设备"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-appgallery-61
fileName: faqs-appgallery-61
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用服务开发 > 应用市场服务（AppGallery Kit）"
updated: "2026-10-27 03:02:35"
---
# HarmonyOS 开发者中心测试设备管理无法批量添加已删除的设备

#### 问题现象

HarmonyOS 开发者中心上在设备列表删除了一些设备后，无法通过批量添加再将这些设备添加上来？

#### 解决方案

已删除的设备自创建之日起一年后才会过期，批量添加时会与所有未过期的设备的UDID进行匹配然后添加，所以再次批量添加已删除的设备时会提示已存在，如果需要再次添加已删除的设备目前只能通过单个添加设备的方式重新添加，且需要修改设备名称。详细可参考[删除设备](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-delete-device-0000002248111074)。
