---
title: "Atomic Operation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-basic-atomic
fileName: cannkit-basic-atomic
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Custom Operator Development > Ascend C Operator Development > Ascend C-to-Kirin Compatibility Porting Guide > Ascend 910B/Ascend 910C-to-Kirin X90/Kirin 9030 Porting Guide > Basic API Porting Guide"
updated: "2026-12-02 11:46:52"
---
# Atomic Operation

Kirin X90/Kirin 9030 does not support the Atomic feature, including the following APIs:

**Table 1** APIs for atomic operations

| Basic API | Compatibility |
| --- | --- |
| SetAtomicAdd, SetAtomicType, SetAtomicNone, SetAtomicMax, SetAtomicMin, SetStoreAtomicConfig, GetStoreAtomicConfig | Not supported. Kirin X90/Kirin 9030 does not allow developers to perform atomic operations in the GM. After the computation is complete in the buffer on the NPU, you need to use the basic API DataCopy to transfer the computation result from the buffer on the NPU to the GM. |
