---
title: "aip_retrieval.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-aip-retrieval
fileName: dataaugmentation-aip-retrieval
lang: en
section: "Guides and API references > API references > Application Framework > Data Augmentation Kit > C API > Header Files"
updated: "2026-12-02 11:56:39"
---
# aip_retrieval.h

#### Overview

Provides APIs related to knowledge retrieval.

**File to include**: #include "dataaugmentation/retrieval/aip_retrieval.h"

**Library**: libretrieval_ndk.so

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

**Related module**: [Retrieval](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval)

#### Summary

#### Types

| Name | Description |
| --- | --- |
| typedef struct [OH_Retrieval_Retriever](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_retriever) [OH_Retrieval_Retriever](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_retriever) | Defines a retriever type. The retriever serves as the handle for performing retrieval operations. |
| typedef struct [OH_Retrieval_Config](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_config) [OH_Retrieval_Config](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_config) | Defines a retriever configuration. |
| typedef struct [OH_Retrieval_DbConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_dbconfig) [OH_Retrieval_DbConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_dbconfig) | Defines a database configuration. |
| typedef enum [Retrieval_Channel_Type](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#retrieval_channel_type) [Retrieval_Channel_Type](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#retrieval_channel_type) | Defines an enum of data index types. Currently, only the vector index type is supported. |
| typedef void(* [OH_Retrieval_Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_callback)) (void *context, [OH_Retrieval_Record](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_record) *record, int errCode) | Defines the callback function for returning a retrieval result. |

#### Enums

| Name | Description |
| --- | --- |
| [Retrieval_Channel_Type](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#retrieval_channel_type) { RETRIEVAL_TYPE_VECTOR = 1 } | Defines an enum of data index types. Currently, only the vector index type is supported. |

#### Functions

| Name | Description |
| --- | --- |
| int [OH_Retrieval_CreateRetriever](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_createretriever) (const [OH_Retrieval_Config](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_config) *config, [OH_Retrieval_Retriever](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_retriever) **retriever) | Reads the retrieval configuration to initialize the retriever. |
| int [OH_Retrieval_DestroyRetriever](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_destroyretriever) ([OH_Retrieval_Retriever](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_retriever) *retriever) | Destroys the retriever obtained through [OH_Retrieval_CreateRetriever](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_createretriever). |
| [OH_Retrieval_Config](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_config) * [OH_Retrieval_CreateConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_createconfig) () | Obtains the retriever configuration to initialize the retriever. |
| int [OH_Retrieval_DestroyConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_destroyconfig) ([OH_Retrieval_Config](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_config) *config) | Destroys the retriever configuration obtained through [OH_Retrieval_CreateConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_createconfig). |
| [OH_Retrieval_DbConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_dbconfig) * [OH_Retrieval_CreateDbConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_createdbconfig) () | Creates a configuration to open the database. |
| int [OH_Retrieval_DestroyDbConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_destroydbconfig) ([OH_Retrieval_DbConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_dbconfig) *dbConfig) | Destroys the [OH_Retrieval_DbConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_dbconfig) created by [OH_Retrieval_CreateDbConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_createdbconfig). |
| int [OH_Retrieval_SetDbConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_setdbconfig) ([OH_Retrieval_DbConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_dbconfig) *dbConfig, [OH_Rdb_ConfigV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-configv2) *rdbConfig) | Sets the database configuration in [OH_Retrieval_DbConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_dbconfig). |
| int [OH_Retrieval_AddConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_addconfig) ([OH_Retrieval_Config](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_config) *config, [Retrieval_Channel_Type](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#retrieval_channel_type) channelType, [OH_Retrieval_DbConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_dbconfig) *dbConfig) | Sets the database configuration in [OH_Retrieval_Config](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_config). |
| int [OH_Retrieval_Retrieve](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_retrieve) (const [OH_Retrieval_Retriever](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_retriever) *retriever, const [OH_Retrieval_Query](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_query) *query, const [OH_Retrieval_Condition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_condition) *condition, void *context, const [OH_Retrieval_Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_callback) *callback) | Performs retrieval. After obtaining the retriever handle, input the retrieval keyword and perform retrieval based on the retrieval condition to obtain the retrieval result. |
