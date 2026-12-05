---
title: "同步控制"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cannkit-basic-sync
fileName: cannkit-basic-sync
lang: cn
section: "指南与API参考 > 指南 > AI > CANN Kit（CANN异构计算框架服务） > 自定义算子开发 > AscendC算子开发 > AscendC昇腾到麒麟兼容性迁移指南 > Ascend910B/Ascend910C到KirinX90/Kirin9030迁移指导 > 基础API迁移指导"
updated: "2026-11-30 07:04:34"
---
# 同步控制

KirinX90/Kirin9030处理器不支持多个NPU核之间硬同步能力（硬件同步是利用硬件自带的全核同步指令由硬件保证多核同步）。但由于KirinX90/Kirin9030处理器的NPU是单核耦合架构(AICORE: 1*AIC +1*AIV)，所以针对如下涉及多核的同步API进行软件兼容，开发者无需感知细节。

**表1** 多核同步兼容说明

| 基础API | 兼容说明 |
| --- | --- |
| SyncAll（硬同步）、CrossCoreSetFlag、CrossCoreWaitFlag | 软件兼容。 |
