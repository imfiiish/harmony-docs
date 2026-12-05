---
title: "Synchronization Control"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-basic-sync
fileName: cannkit-basic-sync
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Custom Operator Development > Ascend C Operator Development > Ascend C-to-Kirin Compatibility Porting Guide > Ascend 910B/Ascend 910C-to-Kirin X90/Kirin 9030 Porting Guide > Basic API Porting Guide"
updated: "2026-12-02 11:46:52"
---
# Synchronization Control

The Kirin X90 and Kirin 9030 processors do not support hard synchronization between multiple NPU cores. (Hardware synchronization uses the full-core synchronization instructions of the hardware to ensure multi-core synchronization.) However, the NPUs of the Kirin X90 and Kirin 9030 processors use a single-core coupling architecture (AICORE: 1 x AIC + 1 x AIV). Therefore, software compatibility is implemented for the following multi-core synchronization APIs, and developers do not need to be aware of the details.

**Table 1** Multi-core synchronization compatibility

| Basic API | Compatibility |
| --- | --- |
| SyncAll (hard synchronization), CrossCoreSetFlag, and CrossCoreWaitFlag | Compatible in software. |
