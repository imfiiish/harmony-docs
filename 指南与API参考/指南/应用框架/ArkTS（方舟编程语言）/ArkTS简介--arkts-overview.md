---
title: "ArkTS简介"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-overview
fileName: arkts-overview
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > ArkTS（方舟编程语言）"
updated: "2026-11-30 07:09:30"
---
# ArkTS简介

ArkTS是HarmonyOS应用开发的官方高级语言。

ArkTS在[TypeScript](https://www.typescriptlang.org/)（简称TS）生态基础上做了进一步扩展，保持了TS的基本风格，同时通过规范定义强化开发期静态检查和分析，提升代码健壮性，并实现更好的程序执行稳定性和性能。对比标准TS的差异可以参考[从TypeScript到ArkTS的适配规则](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/typescript-to-arkts-migration-guide)。ArkTS同时也支持与TS/JavaScript（简称JS）高效互操作。

ArkTS基础语法提供了语言核心概念的详细讲解，包括基础知识、基本运算符、字符串、集合类型、控制语句、函数、枚举、类、接口、错误处理、类型、泛型、并发编程、高级运算符、模块系统和注解等内容，帮助开发者全面掌握ArkTS语言特性，建议从[基础知识](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/arkts-language-guide-basics)开始学习。

ArkTS基础类库和容器类库增强了语言的基础功能，提供包括[高精度数学库Decimal](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-arkts-decimal)、[Buffer与FastBuffer](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/buffer)、[XML概述](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/xml-overview)和多种容器库等能力，协助开发者简化开发工作，提升开发效率。

针对TS/JS并发能力支持有限的问题，ArkTS对并发编程API和能力进行了增强，提供了[TaskPool](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/taskpool-introduction)和[Worker](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/worker-introduction)两种并发API供开发者选择。另外，ArkTS进一步提出了Sendable的概念来支持对象在并发实例间的引用传递，提升ArkTS对象在并发实例间的通信性能。

方舟编译运行时（ArkCompiler）支持ArkTS、TS和JS的编译运行，目前主要分为ArkTS编译工具链和ArkTS运行时两部分。ArkTS编译工具链负责将高级语言编译为方舟字节码文件（*.abc），ArkTS运行时则负责在设备侧运行字节码文件，执行程序逻辑。

未来，ArkTS会结合应用开发/运行的需求持续演进，逐步提供并发能力增强、系统类型增强、分布式开发范式等更多特性。

#### 模拟器支持情况

本Kit支持模拟器，但与真机存在部分能力差异，具体差异如下。

- 通用差异：请参见模拟器与真机的差异。
- ArkTS基础库与ArkTS并发暂不支持模拟器。
