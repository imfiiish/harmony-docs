---
title: "Kernel Tiling"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cannkit-basic-kernel-tiling
fileName: cannkit-basic-kernel-tiling
lang: cn
section: "指南与API参考 > 指南 > AI > CANN Kit（CANN异构计算框架服务） > 自定义算子开发 > AscendC算子开发 > AscendC昇腾到麒麟兼容性迁移指南 > Ascend910B/Ascend910C到KirinX90/Kirin9030迁移指导 > 基础API迁移指导"
updated: "2026-11-30 07:04:34"
---
# Kernel Tiling

KirinX90/Kirin9030处理器不支持如下Kernel Tiling接口。

**表1** Kernel Tiling兼容说明

| 基础API | 兼容说明 |
| --- | --- |
| KERNEL_TASK_TYPE_DEFAULT、KERNEL_TASK_TYPE | 不支持。 KirinX90/Kirin9030 AI处理器为耦合架构(AI Core: 1 * AIC + 1 * AIV)，下发Task执行时，会将整个AI Core启动。当算子配置MIX_AIC_1_2时，需要关注AIV核个数的差异对算子功能的影响。 |
