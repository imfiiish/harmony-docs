---
title: "签名时，提示'Failed to query agreement signing records'"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-signature-service-11
fileName: faqs-signature-service-11
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 签名服务"
updated: "2026-10-27 03:14:43"
---
# 签名时，提示"Failed to query agreement signing records"

**问题现象**

使用未实名认证的华为账号登录会导致签名错误。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/h3k9QKAmSXKVxpf2uJXJPQ/zh-cn_image_0000002654838047.png?HW-CC-KV=V1&HW-CC-Date=20261205T121403Z&HW-CC-Expire=31536000000&HW-CC-Sign=60A7AD07699AB431B93BC6A2883C9E6CF5635AC239C472EBAF95370AF0A7AF0E)

**解决措施**

出现该问题的原因是签名过程中，DevEco Studio与查询协议的连接通道发生异常

请尝试以下两种方法解决此问题

方式一：该问题可能是由于DevEco Studio的HTTP代理问题引起的，请参考[配置代理](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-environment-config)。

方式二：进行开发者实名认证，具体指导可以参考[实名认证介绍](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/hdc-verification-introduction-0000002752607793)。
