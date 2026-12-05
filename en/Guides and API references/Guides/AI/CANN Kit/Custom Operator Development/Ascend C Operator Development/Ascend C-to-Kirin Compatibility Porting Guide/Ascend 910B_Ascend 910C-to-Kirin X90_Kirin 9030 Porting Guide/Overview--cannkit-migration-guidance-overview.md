---
title: "Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-migration-guidance-overview
fileName: cannkit-migration-guidance-overview
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Custom Operator Development > Ascend C Operator Development > Ascend C-to-Kirin Compatibility Porting Guide > Ascend 910B/Ascend 910C-to-Kirin X90/Kirin 9030 Porting Guide"
updated: "2026-12-02 11:46:49"
---
# Overview

For details about the differences between the ASC APIs of Ascend 910B/Ascend 910C and Kirin X90/Kirin 9030, see [Ascend C Operator APIs](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-ascend-c-apis). This section focuses on the main differences and compatibility adaptation solutions. For other cases, refer to this section.

The architecture version represents the capabilities of the AI processor. For details about the AI processor architecture versions of Ascend 910B/Ascend 910C and Kirin X90/Kirin 9030, see Table 1.

**Table 1** Mapping between processor models and NPU_ARCH

| Processor Model | NPU_ARCH |
| --- | --- |
| Ascend910B/Ascend910C | 2201 |
| Kirin X90 | 3003 |
| Kirin 9030 | 3113 |

Due to the differences in the AI processor architecture versions, the main differences between Ascend 910B/Ascend 910C and Kirin X90/Kirin 9030 are listed in the following table. For details about the affected APIs, see [Basic API Migration Guide](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-basic-l2cache) and [High-level API Migration Guide](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-adv-api).

**Table 2** Main differences between Kirin X90/Kirin 9030 and Ascend 910B/Ascend 910C

| Difference | Impact and Countermeasure |
| --- | --- |
| L2 cache cannot be enabled through GM operations. | The performance is affected, but the function is not affected. |
| Atomic operations are not supported. | Developers cannot perform atomic operations in the GM. After the computation is complete in the buffer on the NPU, you need to use the basic API DataCopy to transfer the computation result from the buffer on the NPU to the GM. |
| Data type differences (bfloat16_t is not supported, float is not supported for Cube computing, and the Mmad data format is different) | You are advised to replace it with another data type (such as half) and perform data conversion according to this guide. |
| Synchronization between AI Cores is not supported. | The Kirin X90 and Kirin 9030 AI processors use a single-core coupling architecture and are software compatible. This is equivalent to internal synchronization within a single core. When programming, avoid hard coding the number of cores. |
| Communication features are not supported. | Not supported. |
| Training features are not supported, including the right matrix Load 3D function and some LoadDataTranspose features. | Not supported. |
| The Kirin X90 and Kirin 9030 AI processors use a coupling architecture, while the Ascend 910B and Ascend 910C AI processors use a decoupled architecture. | When programming, do not use the **ASCENDC_IS_AIV/ASCENDC_IS_AIC** macro to distinguish between AIV and AIC programming. |
| Hardware Specifications | When programming, avoid hard coding hardware specifications. Instead, obtain hardware specifications from the platform to implement parameterized programming. |
