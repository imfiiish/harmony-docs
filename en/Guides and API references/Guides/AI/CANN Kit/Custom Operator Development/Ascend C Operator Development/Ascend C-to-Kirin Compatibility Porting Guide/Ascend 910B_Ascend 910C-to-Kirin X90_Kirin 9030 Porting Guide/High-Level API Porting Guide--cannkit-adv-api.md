---
title: "High-Level API Porting Guide"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-adv-api
fileName: cannkit-adv-api
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Custom Operator Development > Ascend C Operator Development > Ascend C-to-Kirin Compatibility Porting Guide > Ascend 910B/Ascend 910C-to-Kirin X90/Kirin 9030 Porting Guide"
updated: "2026-12-02 11:46:50"
---
# High-Level API Porting Guide

The supported data types of high-level APIs vary. For details, see [Ascend C Operator APIs](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-ascend-c-apis). For details about the compatibility strategy for data type differences, see [Data Types](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-basic-datatype). The following describes the compatibility of API function differences.

#### HCCL Communication

High-level APIs for Huawei Collective Communication Library (HCCL) communication are not supported.

#### Matrix Computing

Kirin X90 and Kirin 9030 support high-level APIs for Matmul, but are incompatible with some domain-specific features.

**Table 1** High-level Matmul APIs

| API | Compatibility |
| --- | --- |
| SetHF32 | Not supported. |
| SetSparseIndex | Not supported. |
| MatmulConfig | The IBShare template is not supported. |
