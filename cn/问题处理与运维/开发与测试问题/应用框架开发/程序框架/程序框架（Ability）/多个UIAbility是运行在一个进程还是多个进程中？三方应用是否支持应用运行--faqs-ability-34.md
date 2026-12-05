---
title: "多个UIAbility是运行在一个进程还是多个进程中？三方应用是否支持应用运行在多个进程下？主进程结束了，会影响子进程的运行吗"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-ability-34
fileName: faqs-ability-34
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 程序框架 > 程序框架（Ability）"
updated: "2026-10-27 03:20:28"
---
# 多个UIAbility是运行在一个进程还是多个进程中？三方应用是否支持应用运行在多个进程下？主进程结束了，会影响子进程的运行吗

**PC/2in1设备**

- 不同模块的UIAbility运行在不同的进程中。
- 多个进程相互独立，其他进程的退出不会影响当前进程。

**其他设备**

- 多个UIAbility运行在同一个进程中。
- 三方应用的UIAbility不支持多进程运行，而Extension则运行在独立的进程中。
- 手机设备上的UIAbility均运行在单个进程中，不包含子进程。

**参考链接**

[进程模型](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/process-model-stage)
