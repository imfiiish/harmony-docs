---
title: "Resource management"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-basic-resource-management
fileName: cannkit-basic-resource-management
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Custom Operator Development > Ascend C Operator Development > Ascend C-to-Kirin Compatibility Porting Guide > Ascend 910B/Ascend 910C-to-Kirin X90/Kirin 9030 Porting Guide > Basic API Porting Guide"
updated: "2026-12-02 11:46:52"
---
# Resource management

The Kirin X90 and Kirin 9030 AI processors use a single-core coupling architecture and do not support resource management APIs. The details are as follows.

**Table 1** Resource management compatibility

| Basic API | Compatibility |
| --- | --- |
| CubeResGroupHandle, GroupBarrier, KfcWorkspace | Not supported. These APIs are used to manage AI Core compute resources by group in decoupled mode. The Kirin X90 and Kirin 9030 AI processors use a single-core coupling architecture and do not require them. |
