---
title: "aip_retrieval_condition.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-aip-retrieval-condition
fileName: dataaugmentation-aip-retrieval-condition
lang: en
section: "Guides and API references > API references > Application Framework > Data Augmentation Kit > C API > Header Files"
updated: "2026-12-02 11:56:55"
---
# aip_retrieval_condition.h

#### Overview

Provides APIs related to retrieval conditions.

**File to include**: #include "dataaugmentation/retrieval/aip_retrieval_condition.h"

**Library**: libretrieval_ndk.so

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

**Related module**: [Retrieval](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval)

#### Summary

#### Types

| Name | Description |
| --- | --- |
| typedef struct [OH_Retrieval_Condition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_condition) [OH_Retrieval_Condition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_condition) | Defines the retrieval condition, which can contain multiple sub-conditions. |
| typedef struct [OH_Retrieval_SubCondition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_subcondition) [OH_Retrieval_SubCondition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_subcondition) | Defines a retrieval sub-condition, which can be used for vector retrieval. |

#### Functions

| Name | Description |
| --- | --- |
| [OH_Retrieval_Condition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_condition) * [OH_Retrieval_CreateCondition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_createcondition) () | Creates a retrieval condition as the input parameter of the retrieval API. |
| int [OH_Retrieval_DestroyCondition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_destroycondition) ([OH_Retrieval_Condition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_condition) *condition) | Destroys the retrieval condition obtained through [OH_Retrieval_CreateCondition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_createcondition). |
| int [OH_Retrieval_DestroySubCondition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_destroysubcondition) ([OH_Retrieval_SubCondition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_subcondition) *condition) | Destroys the condition created through [OH_Retrieval_SubCondition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_subcondition). |
| int [OH_Retrieval_AddSubCondition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_addsubcondition) ([OH_Retrieval_Condition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_condition) *condition, [OH_Retrieval_SubCondition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_subcondition) *subCondition) | Adds a sub-condition to a retrieval condition. |
