---
title: "在进行多网并发传输时，如何判断当前使用的网络是Wi-Fi还是流量"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/networkboost-faq-1
fileName: networkboost-faq-1
lang: cn
section: "指南与API参考 > 指南 > 系统 > 网络 > Network Boost Kit（网络加速服务） > Network Boost Kit常见问题"
updated: "2026-11-30 07:14:23"
---
# 在进行多网并发传输时，如何判断当前使用的网络是Wi-Fi还是流量

请求多网成功后可以获取到多个可用的netHandle，通过[connection.getNetCapabilities()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-net-connection#connectiongetnetcapabilities)方法查询网络信息，通过[NetBearType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-net-connection#netbeartype)字段判断网络类型，其中BEARER_CELLULAR是蜂窝网络，BEARER_WIFI是Wi-Fi网络。在设计多网并发策略时可以通过网络类型和网络能力调整对应网络通路的网络任务。
