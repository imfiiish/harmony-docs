---
title: "Kernel Tiling"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-basic-kernel-tiling
fileName: cannkit-basic-kernel-tiling
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Custom Operator Development > Ascend C Operator Development > Ascend C-to-Kirin Compatibility Porting Guide > Ascend 910B/Ascend 910C-to-Kirin X90/Kirin 9030 Porting Guide > Basic API Porting Guide"
updated: "2026-12-02 11:46:52"
---
# Kernel Tiling

Kirin X90 and Kirin 9030 do not support the following Kernel tiling APIs:

**Table 1** Kernel tiling compatibility

| Basic API | Compatibility |
| --- | --- |
| KERNEL_TASK_TYPE_DEFAULT, KERNEL_TASK_TYPE | Not supported. Kirin X90 and Kirin 9030 AI processors use a coupled architecture (AI Core: 1 x AIC + 1 x AIV). When a task is delivered for execution, the entire AI core is started. When MIX_AIC_1_2 is configured for an operator, the impact of the difference in the number of AIV cores on the operator function must be considered. |
