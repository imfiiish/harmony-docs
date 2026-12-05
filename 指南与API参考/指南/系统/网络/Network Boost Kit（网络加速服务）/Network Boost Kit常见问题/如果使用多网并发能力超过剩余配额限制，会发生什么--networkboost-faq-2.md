---
title: "如果使用多网并发能力超过剩余配额限制，会发生什么"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/networkboost-faq-2
fileName: networkboost-faq-2
lang: cn
section: "指南与API参考 > 指南 > 系统 > 网络 > Network Boost Kit（网络加速服务） > Network Boost Kit常见问题"
updated: "2026-11-30 07:14:35"
---
# 如果使用多网并发能力超过剩余配额限制，会发生什么

配额（次数或时长）耗尽会限制使用，多网会自动释放，应用可以在[netHandover.on('multiPathStateChange')](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/networkboost-nethandover#nethandoveronmultipathstatechange)中监听到多网退出回调。如果此时再请求多网会抛出错误码，应用可以在[netHandover.requestMultiPath()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/networkboost-nethandover#nethandoverrequestmultipath)的错误码中判断错误类型。应用配额以24小时的周期进行刷新。
