---
title: "aip_retrieval_condition_vector.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-aip-retrieval-condition-vector
fileName: dataaugmentation-aip-retrieval-condition-vector
lang: en
section: "Guides and API references > API references > Application Framework > Data Augmentation Kit > C API > Header Files"
updated: "2026-12-02 11:57:10"
---
# aip_retrieval_condition_vector.h

#### Overview

Provides APIs related to vector conditions.

**File to include**: #include "dataaugmentation/retrieval/aip_retrieval_condition_vector.h"

**Library**: libretrieval_ndk.so

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

**Related module**: [Retrieval](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval)

#### Summary

#### Types

| Name | Description |
| --- | --- |
| typedef struct [OH_Retrieval_SubCondition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_subcondition) [OH_Retrieval_VectorCondition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_vectorcondition) | Defines a vector retrieval condition, including the retrieval parameters and filter conditions. |

#### Functions

| Name | Description |
| --- | --- |
| [OH_Retrieval_VectorCondition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_vectorcondition) * [OH_Retrieval_CreateVectorCondition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_createvectorcondition) () | Creates a vector retrieval condition. |
| int [OH_Retrieval_DestroyVectorCondition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_destroyvectorcondition) ([OH_Retrieval_VectorCondition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_vectorcondition) *condition) | Destroys the retrieval condition obtained through [OH_Retrieval_CreateVectorCondition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_createvectorcondition). |
| int [OH_Retrieval_SetVectorRecallLimit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_setvectorrecalllimit) ([OH_Retrieval_VectorCondition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_vectorcondition) *condition, uint32_t limit) | Sets the maximum number of vector retrieval results in the retrieval conditions. |
| int [OH_Retrieval_SetSimilarityThreshold](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_setsimilaritythreshold) ([OH_Retrieval_VectorCondition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_vectorcondition) *condition, double threshold) | Sets the similarity threshold of vector retrieval in a retrieval condition. |
