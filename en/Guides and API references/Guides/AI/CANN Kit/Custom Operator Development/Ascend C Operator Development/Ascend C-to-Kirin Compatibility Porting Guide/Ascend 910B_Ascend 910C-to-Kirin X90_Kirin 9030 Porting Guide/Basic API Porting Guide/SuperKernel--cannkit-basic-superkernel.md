---
title: "SuperKernel"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-basic-superkernel
fileName: cannkit-basic-superkernel
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Custom Operator Development > Ascend C Operator Development > Ascend C-to-Kirin Compatibility Porting Guide > Ascend 910B/Ascend 910C-to-Kirin X90/Kirin 9030 Porting Guide > Basic API Porting Guide"
updated: "2026-12-02 11:46:52"
---
# SuperKernel

Kirin X90 and Kirin 9030 processors do not support SuperKernel. Therefore, the following APIs do not take effect on the Kirin platform.

**Table 1** APIs for task synchronization on Kirin X90 and Kirin 9030

| Basic API | Compatibility |
| --- | --- |
| SetNextTaskStart, WaitPreTaskEnd | Not effective. Kirin X90 and Kirin 9030 do not support the SuperKernel feature. Therefore, the APIs for task synchronization do not take effect. The operator code does not need to be modified. |
