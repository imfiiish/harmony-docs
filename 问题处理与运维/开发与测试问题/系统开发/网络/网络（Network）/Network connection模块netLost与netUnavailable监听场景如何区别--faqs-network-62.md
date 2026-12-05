---
title: "Network connection模块netLost与netUnavailable监听场景如何区别"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-network-62
fileName: faqs-network-62
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 网络 > 网络（Network）"
updated: "2026-10-27 03:22:27"
---
# Network connection模块netLost与netUnavailable监听场景如何区别

[on('netLost')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-net-connection#onnetlost)事件监听用于网络状态丢失。例如：Wi-Fi或移动网络断开时。

[on('netUnavailable')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-net-connection#onnetunavailable)事件监听为网络连接成功但是发生异常无法正常访问互联网。例如：设备上显示桌面Wi-Fi图标有“!”。
