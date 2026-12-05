---
title: "默认界面扫码取消后，如何感知"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/scan-faq-12
fileName: scan-faq-12
lang: cn
section: "指南与API参考 > 指南 > 媒体 > Scan Kit（统一扫码服务） > Scan Kit常见问题"
updated: "2026-11-30 07:06:04"
---
# 默认界面扫码取消后，如何感知

**问题现象**

调用默认界面扫码功能，没有扫码直接关闭，如何在逻辑中判断？

**解决措施**

开启扫码，却没有进行任何扫码操作而直接取消扫码，可以从回调中获取返回错误码：[1000500002](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/errorcode-scan#section1000500002-用户取消扫码)，用户取消扫码，据此自行修改逻辑操作。
