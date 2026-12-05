---
title: "aip_retrieval_query.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-aip-retrieval-query
fileName: dataaugmentation-aip-retrieval-query
lang: en
section: "Guides and API references > API references > Application Framework > Data Augmentation Kit > C API > Header Files"
updated: "2026-12-02 11:57:19"
---
# aip_retrieval_query.h

#### Overview

Provides APIs related to retrieval queries.

**File to include**: #include "dataaugmentation/retrieval/aip_retrieval_query.h"

**Library**: libretrieval_ndk.so

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

**Related module**: [Retrieval](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval)

#### Summary

#### Types

| Name | Description |
| --- | --- |
| typedef struct [OH_Retrieval_Query](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_query) [OH_Retrieval_Query](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_query) | Defines a retrieval keyword. Currently, only plaintext retrieval is supported. |

#### Functions

| Name | Description |
| --- | --- |
| [OH_Retrieval_Query](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_query) * [OH_Retrieval_CreateQuery](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_createquery) () | Creates a retrieval keyword as the input parameter of the retrieval API. |
| int [OH_Retrieval_DestroyQuery](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_destroyquery) ([OH_Retrieval_Query](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_query) *query) | Destroys the retrieval keyword obtained through [OH_Retrieval_CreateQuery](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_createquery). |
| int [OH_Retrieval_SetOriginalQuestion](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_setoriginalquestion) ([OH_Retrieval_Query](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_query) *query, const char *question) | Sets the retrieval keyword in [OH_Retrieval_Query](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_query). The **question** parameter is the plaintext string to be retrieved and is used to specify retrieval content. This parameter cannot be empty and can contain a maximum of 512 characters. |
