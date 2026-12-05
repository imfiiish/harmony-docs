---
title: "BackgroundProcessManager"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-backgroundprocessmanager
fileName: capi-backgroundprocessmanager
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Background Tasks Kit（后台任务开发服务） > C API > 模块"
updated: "2026-11-30 07:18:51"
---
# BackgroundProcessManager

#### 概述

提供后台子进程调度策略管控C接口。

**起始版本：** 17

#### 文件汇总

| 名称 | 描述 |
| --- | --- |
| [background_process_manager.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-background-process-manager-h) | 本模块提供了后台子进程管控接口。开发者可以通过本模块接口对子进程进行压制、解压制，避免子进程过多占用系统资源，导致系统使用卡顿。本模块接口仅对通过OH_Ability_StartNativeChildProcess接口创建的子进程生效。 |
