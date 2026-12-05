---
title: "如何限制剪贴板数据的复制与粘贴范围"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faq-basics-service-kit-40
fileName: faq-basics-service-kit-40
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 基础功能 > 基础服务（Basics Service）"
updated: "2026-10-27 03:22:26"
---
# 如何限制剪贴板数据的复制与粘贴范围

#### 问题现象

场景一：为了防止应用内复制的内容被粘贴到应用外部，需要对复制、粘贴行为进行限制，如何实现？

场景二：需要阻断剪贴板拷贝包含敏感数据的文件到外部，如何实现？

#### 解决方案

场景一：在HarmonyOS中，剪贴板提供了[setAppShareOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-pasteboard#setappshareoptions14)接口用于设置当前应用剪贴板数据的可粘贴范围。

场景二：设置[CopyOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-appendix-enums#copyoptions9)属性为None，表示不支持复制，从而阻断剪贴板拷贝敏感数据到外部。
