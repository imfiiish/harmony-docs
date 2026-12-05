---
title: "资源管理"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/cannkit-basic-resource-management
fileName: cannkit-basic-resource-management
lang: cn
section: "指南与API参考 > 指南 > AI > CANN Kit（CANN异构计算框架服务） > 自定义算子开发 > AscendC算子开发 > AscendC昇腾到麒麟兼容性迁移指南 > Ascend910B/Ascend910C到KirinX90/Kirin9030迁移指导 > 基础API迁移指导"
updated: "2026-11-30 07:04:34"
---
# 资源管理

KirinX90/Kirin9030 AI处理器为单核耦合架构，不支持资源管理类接口，具体如下。

**表1** 资源管理兼容说明

| 基础API | 兼容说明 |
| --- | --- |
| CubeResGroupHandle、GroupBarrier、KfcWorkspace | 不支持。该API用于在分离模式下对AI Core计算资源分组管理，KirinX90/Kirin9030 AI处理器为单核耦合架构，不需要。 |
