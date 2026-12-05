---
title: "子线程和主线程的优先级及任务执行策略是什么"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-35
fileName: faqs-arkts-35
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > ArkTS线程模型和并发"
updated: "2026-10-27 03:20:28"
---
# 子线程和主线程的优先级及任务执行策略是什么

主线程作为UI线程，拥有最高优先级。在高负载情况下，响应更及时；在低负载情况下，效率与其他线程差异不大。

子线程的调度可以受优先级设置和任务优先级的影响。
