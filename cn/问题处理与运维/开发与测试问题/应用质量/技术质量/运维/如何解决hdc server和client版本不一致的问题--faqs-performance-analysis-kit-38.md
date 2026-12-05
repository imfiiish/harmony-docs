---
title: "如何解决hdc server和client版本不一致的问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-performance-analysis-kit-38
fileName: faqs-performance-analysis-kit-38
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用质量 > 技术质量 > 运维"
updated: "2026-10-27 03:19:56"
---
# 如何解决hdc server和client版本不一致的问题

**问题现象**

hdc.log 中的报错信息为“Daemon Session Handshake failed”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/bSTwWw8DSDegMmFysamQJg/zh-cn_image_0000002624476472.png?HW-CC-KV=V1&HW-CC-Date=20261205T121409Z&HW-CC-Expire=31536000000&HW-CC-Sign=999B9B123CEB8F6E36D2A20ACF27A85BE27CB705CBB5B0F93131D23444F53B97)

**解决措施**

1. 通过以下命令检查server和client的版本是否匹配。
  hdc checkserver
2. 执行以下命令，终止其他版本的服务器。
  hdc kill
