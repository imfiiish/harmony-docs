---
title: "应用能否指定使用某一网络来发请求"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-network-32
fileName: faqs-network-32
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 网络 > 网络（Network）"
updated: "2026-10-27 03:22:22"
---
# 应用能否指定使用某一网络来发请求

**问题现象**

发网络请求时，指定使用Wi-Fi或蜂窝数据。

**解决措施**

应用可以使用[connection.setAppNet()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-net-connection#connectionsetappnet9-1)接口将应用绑定到指定网络，此时该应用的所有网络请求将使用该网络。若要使用其他网络，需再次通过[connection.setAppNet()](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-net-connection#connectionsetappnet9-1)将应用绑定到其他网络。

**参考链接**

[@ohos.net.connection (网络连接管理)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-net-connection)
