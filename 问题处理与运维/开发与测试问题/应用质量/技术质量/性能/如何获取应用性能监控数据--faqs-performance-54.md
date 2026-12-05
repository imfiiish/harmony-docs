---
title: "如何获取应用性能监控数据"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-performance-54
fileName: faqs-performance-54
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用质量 > 技术质量 > 性能"
updated: "2026-10-27 03:20:07"
---
# 如何获取应用性能监控数据

#### 问题现象

场景一：应用的性能监控平台中，HarmonyOS如何收集应用的内存占用率和CPU使用率？

场景二：HarmonyOS如何获取磁盘平均每秒读字节数信息？

#### 解决方案

场景一：

可以使用IDE的调优工具DevEco Profiler来监控应用的CPU、内存、帧率等数据，参考文档如下：[DevEco Profiler性能调优概述](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-insight-description)，如果想通过API获取相关信息，可以参考如下接口文档：[Debug调试](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-hidebug)。

场景二：

可以使用[diskio plugin插件](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hiprofiler#diskio-plugin插件)获取整机磁盘I/O使用率的相关信息。
