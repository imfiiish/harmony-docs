---
title: "是否支持开发者自行管理线程数量"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-69
fileName: faqs-arkts-69
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > 方舟编程语言（ArkTS）"
updated: "2026-10-27 03:20:30"
---
# 是否支持开发者自行管理线程数量

ArkTS 侧不支持，而 Native 侧没有限制。

**线程上限：**

- taskpool的线程上限是重要配置参数，需根据系统资源、任务类型和性能需求合理设置。taskpool具备动态扩容机制，线程池可按任务负载调整线程数量，但不会超过最大线程数。
- Worker：开发者管理Worker的数量和生命周期，最多可开启64个Worker，超出会报异常。
- C++中创建线程没有数量限制。
