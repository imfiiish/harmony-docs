---
title: "Retrieval"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval
fileName: dataaugmentation-capi-retrieval
lang: en
section: "Guides and API references > API references > Application Framework > Data Augmentation Kit > C API > Modules"
updated: "2026-12-02 11:56:39"
---
# Retrieval

#### Overview

The ArkData Intelligence Platform (AIP) provides apps with the capabilities of vectorization, knowledge retrieval, and knowledge Q&A, and helps build on-device intelligent solutions.

**Since:** 6.0.0(20)

#### Summary

#### File

| Name | Description |
| --- | --- |
| [aip_retrieval.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-aip-retrieval) | Provides APIs related to knowledge retrieval. |
| [aip_retrieval_condition.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-aip-retrieval-condition) | Provides APIs related to retrieval conditions. |
| [aip_retrieval_condition_vector.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-aip-retrieval-condition-vector) | Provides APIs related to vector conditions. |
| [aip_retrieval_query.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-aip-retrieval-query) | Provides APIs related to retrieval queries. |
| [aip_retrieval_record.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-aip-retrieval-record) | Provides APIs related to retrieval results. |

#### Types

| Name | Description |
| --- | --- |
| typedef struct [OH_Retrieval_Retriever](#oh_retrieval_retriever) [OH_Retrieval_Retriever](#oh_retrieval_retriever) | Defines a retriever type. The retriever serves as the handle for performing retrieval operations. |
| typedef struct [OH_Retrieval_Config](#oh_retrieval_config) [OH_Retrieval_Config](#oh_retrieval_config) | Defines a retriever configuration. |
| typedef struct [OH_Retrieval_DbConfig](#oh_retrieval_dbconfig) [OH_Retrieval_DbConfig](#oh_retrieval_dbconfig) | Defines a database configuration. |
| typedef enum [Retrieval_Channel_Type](#retrieval_channel_type) [Retrieval_Channel_Type](#retrieval_channel_type) | Defines an enum of data index types. Currently, only the vector index type is supported. |
| typedef void(* [OH_Retrieval_Callback](#oh_retrieval_callback)) (void *context, [OH_Retrieval_Record](#oh_retrieval_record) *record, int errCode) | Defines the callback function for returning a retrieval result. |
| typedef struct [OH_Retrieval_Condition](#oh_retrieval_condition) [OH_Retrieval_Condition](#oh_retrieval_condition) | Defines the retrieval condition, which can contain multiple sub-conditions. |
| typedef struct [OH_Retrieval_SubCondition](#oh_retrieval_subcondition) [OH_Retrieval_SubCondition](#oh_retrieval_subcondition) | Defines a retrieval sub-condition, which can be used for vector retrieval. |
| typedef struct [OH_Retrieval_SubCondition](#oh_retrieval_subcondition) [OH_Retrieval_VectorCondition](#oh_retrieval_vectorcondition) | Defines a vector retrieval condition, including the retrieval parameters and filter conditions. |
| typedef struct [OH_Retrieval_Query](#oh_retrieval_query) [OH_Retrieval_Query](#oh_retrieval_query) | Defines a retrieval keyword. Currently, only plaintext retrieval is supported. |
| typedef struct [OH_Retrieval_Record](#oh_retrieval_record) [OH_Retrieval_Record](#oh_retrieval_record) | Defines the retrieval result, including the fields returned from the knowledge base and their values. |
| typedef struct [OH_Retrieval_RecordItem](#oh_retrieval_recorditem) [OH_Retrieval_RecordItem](#oh_retrieval_recorditem) | Defines the database bucket array in the retrieval result. |

#### Enums

| Name | Description |
| --- | --- |
| [Retrieval_Channel_Type](#retrieval_channel_type) { RETRIEVAL_TYPE_VECTOR = 1 } | Defines an enum of data index types. Currently, only the vector index type is supported. |

#### Functions

| Name | Description |
| --- | --- |
| int [OH_Retrieval_CreateRetriever](#oh_retrieval_createretriever) (const [OH_Retrieval_Config](#oh_retrieval_config) *config, [OH_Retrieval_Retriever](#oh_retrieval_retriever) **retriever) | Obtains a retriever. |
| int [OH_Retrieval_DestroyRetriever](#oh_retrieval_destroyretriever) ([OH_Retrieval_Retriever](#oh_retrieval_retriever) *retriever) | Destroys the retriever obtained through [OH_Retrieval_CreateRetriever](#oh_retrieval_createretriever). |
| [OH_Retrieval_Config](#oh_retrieval_config) * [OH_Retrieval_CreateConfig](#oh_retrieval_createconfig) () | Obtains the retriever configuration |
| int [OH_Retrieval_DestroyConfig](#oh_retrieval_destroyconfig) ([OH_Retrieval_Config](#oh_retrieval_config) *config) | Destroys the retrieval configuration obtained through [OH_Retrieval_CreateConfig](#oh_retrieval_createconfig). |
| [OH_Retrieval_DbConfig](#oh_retrieval_dbconfig) * [OH_Retrieval_CreateDbConfig](#oh_retrieval_createdbconfig) () | Creates a configuration to open the database. |
| int [OH_Retrieval_DestroyDbConfig](#oh_retrieval_destroydbconfig) ([OH_Retrieval_DbConfig](#oh_retrieval_dbconfig) *dbConfig) | Destroys the [OH_Retrieval_DbConfig](#oh_retrieval_dbconfig) created by [OH_Retrieval_CreateDbConfig](#oh_retrieval_createdbconfig). |
| int [OH_Retrieval_SetDbConfig](#oh_retrieval_setdbconfig) ([OH_Retrieval_DbConfig](#oh_retrieval_dbconfig) *dbConfig, [OH_Rdb_ConfigV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-configv2)*rdbConfig) | Sets the database configuration in [OH_Retrieval_DbConfig](#oh_retrieval_dbconfig). |
| int [OH_Retrieval_AddConfig](#oh_retrieval_addconfig) ([OH_Retrieval_Config](#oh_retrieval_config) *config, [Retrieval_Channel_Type](#retrieval_channel_type) channelType, [OH_Retrieval_DbConfig](#oh_retrieval_dbconfig) *dbConfig) | Sets the database configuration in [OH_Retrieval_Config](#oh_retrieval_config). |
| int [OH_Retrieval_Retrieve](#oh_retrieval_retrieve) (const [OH_Retrieval_Retriever](#oh_retrieval_retriever) *retriever, const [OH_Retrieval_Query](#oh_retrieval_query) *query, const [OH_Retrieval_Condition](#oh_retrieval_condition) *condition, void *context, const [OH_Retrieval_Callback](#oh_retrieval_callback) *callback) | Performs retrieval. After obtaining the retriever handle, input the retrieval keyword and perform retrieval based on the retrieval condition to obtain the retrieval result. |
| [OH_Retrieval_Condition](#oh_retrieval_condition) * [OH_Retrieval_CreateCondition](#oh_retrieval_createcondition) () | Creates a retrieval condition as the input parameter of the retrieval API. |
| int [OH_Retrieval_DestroyCondition](#oh_retrieval_destroycondition) ([OH_Retrieval_Condition](#oh_retrieval_condition) *condition) | Destroys the retrieval condition obtained through [OH_Retrieval_CreateCondition](#oh_retrieval_createcondition). |
| int [OH_Retrieval_DestroySubCondition](#oh_retrieval_destroysubcondition) ([OH_Retrieval_SubCondition](#oh_retrieval_subcondition) *condition) | Destroys the [OH_Retrieval_SubCondition](#oh_retrieval_subcondition) object. |
| int [OH_Retrieval_AddSubCondition](#oh_retrieval_addsubcondition) ([OH_Retrieval_Condition](#oh_retrieval_condition) *condition, [OH_Retrieval_SubCondition](#oh_retrieval_subcondition) *subCondition) | Adds a sub-condition to a retrieval condition. |
| [OH_Retrieval_VectorCondition](#oh_retrieval_vectorcondition) * [OH_Retrieval_CreateVectorCondition](#oh_retrieval_createvectorcondition) () | Creates a vector retrieval condition. |
| int [OH_Retrieval_DestroyVectorCondition](#oh_retrieval_destroyvectorcondition) ([OH_Retrieval_VectorCondition](#oh_retrieval_vectorcondition) *condition) | Destroys the retrieval condition obtained through [OH_Retrieval_CreateVectorCondition](#oh_retrieval_createvectorcondition). |
| int [OH_Retrieval_SetVectorRecallLimit](#oh_retrieval_setvectorrecalllimit) ([OH_Retrieval_VectorCondition](#oh_retrieval_vectorcondition) *condition, uint32_t limit) | Sets a maximum of 1000 results for vector retrieval within a retrieval condition. |
| int [OH_Retrieval_SetSimilarityThreshold](#oh_retrieval_setsimilaritythreshold) ([OH_Retrieval_VectorCondition](#oh_retrieval_vectorcondition) *condition, double threshold) | Sets the similarity threshold of vector retrieval in a retrieval condition. |
| [OH_Retrieval_Query](#oh_retrieval_query) * [OH_Retrieval_CreateQuery](#oh_retrieval_createquery) () | Creates a retrieval keyword as the input parameter of the retrieval API. |
| int [OH_Retrieval_DestroyQuery](#oh_retrieval_destroyquery) ([OH_Retrieval_Query](#oh_retrieval_query) *query) | Destroys the retrieval keyword obtained through [OH_Retrieval_CreateQuery](#oh_retrieval_createquery). |
| int [OH_Retrieval_SetOriginalQuestion](#oh_retrieval_setoriginalquestion) ([OH_Retrieval_Query](#oh_retrieval_query) *query, const char *question) | Sets retrieval keywords in [OH_Retrieval_Query](#oh_retrieval_query). |
| int [OH_Retrieval_DestroyRecord](#oh_retrieval_destroyrecord) ([OH_Retrieval_Record](#oh_retrieval_record) *record) | Destroys the retrieval result obtained through the retrieval API [OH_Retrieval_Retrieve](#oh_retrieval_retrieve). |
| int [OH_Retrieval_GetRecordLength](#oh_retrieval_getrecordlength) (const [OH_Retrieval_Record](#oh_retrieval_record) *record, uint32_t *length) | Obtains the length of the database bucket array in the retrieval result [OH_Retrieval_Record](#oh_retrieval_record). |
| int [OH_Retrieval_GetRecordItem](#oh_retrieval_getrecorditem) (const [OH_Retrieval_Record](#oh_retrieval_record) *record, uint32_t index, const [OH_Retrieval_RecordItem](#oh_retrieval_recorditem) **item) | Obtains the database bucket array in the retrieval result [OH_Retrieval_Record](#oh_retrieval_record). |
| int [OH_Retrieval_GetItemSize](#oh_retrieval_getitemsize) (const [OH_Retrieval_RecordItem](#oh_retrieval_recorditem) *items, const char *fieldName, size_t *size) | Obtains the size of the value of a specified field in the database bucket array [OH_Retrieval_RecordItem](#oh_retrieval_recorditem). The **size** value contains the null terminator. |
| int [OH_Retrieval_GetItemText](#oh_retrieval_getitemtext) (const [OH_Retrieval_RecordItem](#oh_retrieval_recorditem) *items, const char *fieldName, char *value, size_t size) | Obtains the value of a specified field in the database bucket array [OH_Retrieval_RecordItem](#oh_retrieval_recorditem). |

#### Type Description

#### OH_Retrieval_Callback

```
typedef void (*OH_Retrieval_Callback)(void *context, OH_Retrieval_Record *record, int errCode)
```

**Description**

Defines the callback function for returning a retrieval result.

**Since:** 6.0.0(20)

**Parameters:**

| Name | Description |
| --- | --- |
| context | Context data provided by a user. |
| record | Pointer to the [OH_Retrieval_Record](#oh_retrieval_record) instance. |
| errCode | Returned error code. |

#### OH_Retrieval_Condition

```
typedef struct OH_Retrieval_Condition OH_Retrieval_Condition
```

**Description**

Defines the retrieval condition, which can contain multiple sub-conditions.

**Since:** 6.0.0(20)

#### OH_Retrieval_Config

```
typedef struct OH_Retrieval_Config OH_Retrieval_Config
```

**Description**

Defines retrieval configurations, including the database path, database name, and package name.

**Since:** 6.0.0(20)

#### OH_Retrieval_DbConfig

```
typedef struct OH_Retrieval_DbConfig OH_Retrieval_DbConfig
```

**Description**

Defines a database configuration.

**Since:** 6.0.0(20)

#### OH_Retrieval_Query

```
typedef struct OH_Retrieval_Query OH_Retrieval_Query
```

**Description**

Defines a retrieval keyword. Currently, only plaintext retrieval is supported. Images, videos, and other formats are not supported.

**Since:** 6.0.0(20)

#### OH_Retrieval_Record

```
typedef struct OH_Retrieval_Record OH_Retrieval_Record
```

**Description**

Defines the retrieval result, including the fields returned from the knowledge base and their values.

**Since:** 6.0.0(20)

#### OH_Retrieval_RecordItem

```
typedef struct OH_Retrieval_RecordItem OH_Retrieval_RecordItem
```

**Description**

Defines the database bucket array in the retrieval result.

**Since:** 6.0.0(20)

#### OH_Retrieval_Retriever

```
typedef struct OH_Retrieval_Retriever OH_Retrieval_Retriever
```

**Description**

Defines a retriever type. The retriever serves as the handle for performing retrieval operations.

**Since:** 6.0.0(20)

#### OH_Retrieval_SubCondition

```
typedef struct OH_Retrieval_SubCondition OH_Retrieval_SubCondition
```

**Description**

Defines sub-conditions for retrieval. Currently, only vector retrieval is supported.

**Since:** 6.0.0(20)

#### OH_Retrieval_VectorCondition

```
typedef struct OH_Retrieval_SubCondition OH_Retrieval_VectorCondition
```

**Description**

Defines a vector retrieval condition, including the retrieval parameters and filter conditions.

**Since:** 6.0.0(20)

#### Retrieval_Channel_Type

```
typedef enum Retrieval_Channel_Type Retrieval_Channel_Type
```

**Description**

Defines an enum of data index types. Currently, only the vector index type is supported.

**Since:** 6.0.0(20)

#### Enumeration Description

#### Retrieval_Channel_Type

```
enum Retrieval_Channel_Type
```

**Description**

Defines an enum of data index types. Currently, only the vector index type is supported.

**Since:** 6.0.0(20)

| Value | Description |
| --- | --- |
| RETRIEVAL_TYPE_VECTOR | Vector index. The corresponding value is 1. |

#### Function Description

#### OH_Retrieval_AddConfig()

```
int OH_Retrieval_AddConfig(OH_Retrieval_Config *config, Retrieval_Channel_Type channelType, OH_Retrieval_DbConfig *dbConfig)
```

**Description**

Sets the database configuration in [OH_Retrieval_Config](#oh_retrieval_config).

**Since:** 6.0.0(20)

**Parameters:**

| Name | Description |
| --- | --- |
| config | Pointer to the [OH_Retrieval_Config](#oh_retrieval_config) instance. |
| channelType | Data index type. Currently, only vector retrieval is supported. |
| dbConfig | Pointer to the database configuration instance. |

**Returns:**

Execution status of the function. **AIP_OK** will be returned if the function is successfully executed.

| ID | Error Message |
| --- | --- |
| 0 | Operation successful. |
| 1021200010 | Invalid parameter. |

**For details, see:**

[OH_Retrieval_Config](#oh_retrieval_config), [Retrieval_Channel_Type](#retrieval_channel_type), [OH_Retrieval_DbConfig](#oh_retrieval_dbconfig), and [OH_Aip_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-aip#oh_aip_errcode-1)

#### OH_Retrieval_AddSubCondition()

```
int OH_Retrieval_AddSubCondition(OH_Retrieval_Condition *condition, OH_Retrieval_SubCondition *subCondition)
```

**Description**

Adds a sub-condition to a retrieval condition. Currently, only one sub-condition can be added.

**Since:** 6.0.0(20)

**Parameters:**

| Name | Description |
| --- | --- |
| condition | Pointer to the [OH_Retrieval_Condition](#oh_retrieval_condition) instance. |
| subCondition | Pointer to the instance of a sub-condition, which can be a vector retrieval condition [OH_Retrieval_VectorCondition](#oh_retrieval_vectorcondition). |

**Returns:**

Execution status of the function. **AIP_OK** will be returned if the function is successfully executed.

| ID | Error Message |
| --- | --- |
| 0 | Operation successful. |
| 1021200009 | The number of conditions exceeds the maximum (**1**). |
| 1021200010 | Invalid parameter. |

**For details, see:**

[OH_Retrieval_Condition](#oh_retrieval_condition), [OH_Retrieval_SubCondition](#oh_retrieval_subcondition), [OH_Retrieval_VectorCondition](#oh_retrieval_vectorcondition), and [OH_Aip_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-aip#oh_aip_errcode-1)

#### OH_Retrieval_CreateCondition()

```
OH_Retrieval_Condition *OH_Retrieval_CreateCondition()
```

**Description**

Creates a retrieval condition as the input parameter of the retrieval API.

**Since:** 6.0.0(20)

**Returns:**

If the function is successfully executed, a pointer to the [OH_Retrieval_Condition](#oh_retrieval_condition) instance is returned. If the function fails to be executed, the pointer is null.

**For details, see:**

[OH_Retrieval_Condition](#oh_retrieval_condition)

#### OH_Retrieval_CreateConfig()

```
OH_Retrieval_Config *OH_Retrieval_CreateConfig()
```

**Description**

Obtains the retriever configuration to initialize the retriever.

**Since:** 6.0.0(20)

**Returns:**

If the function is successfully executed, a pointer to the [OH_Retrieval_Config](#oh_retrieval_config) instance is returned. If the function fails to be executed, the pointer is null.

**For details, see:**

[OH_Retrieval_Config](#oh_retrieval_config), and [OH_Aip_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-aip#oh_aip_errcode-1)

#### OH_Retrieval_CreateDbConfig()

```
OH_Retrieval_DbConfig *OH_Retrieval_CreateDbConfig()
```

**Description**

Creates a database configuration.

**Since:** 6.0.0(20)

**Returns:**

Pointer to the [OH_Retrieval_DbConfig](#oh_retrieval_dbconfig) instance. If the function fails to be executed, the pointer is null.

**For details, see:**

[OH_Retrieval_DbConfig](#oh_retrieval_dbconfig) and [OH_Aip_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-aip#oh_aip_errcode-1)

#### OH_Retrieval_CreateQuery()

```
OH_Retrieval_Query *OH_Retrieval_CreateQuery()
```

**Description**

Creates a retrieval keyword as the input parameter of the retrieval API.

**Since:** 6.0.0(20)

**Returns:**

If the function is successfully executed, a pointer to the [OH_Retrieval_Query](#oh_retrieval_query) instance is returned. If the function fails to be executed, the pointer is null.

**For details, see:**

[OH_Retrieval_Query](#oh_retrieval_query)

#### OH_Retrieval_CreateRetriever()

```
int OH_Retrieval_CreateRetriever(const OH_Retrieval_Config *config, OH_Retrieval_Retriever **retriever)
```

**Description**

Reads the retrieval configuration to initialize the retriever.

**Since:** 6.0.0(20)

**Parameters:**

| Name | Description |
| --- | --- |
| config | Retriever configuration item [OH_Retrieval_Config](#oh_retrieval_config), which needs to be input to the retriever during its creation. |
| retriever | Pointer to the [OH_Retrieval_Retriever](#oh_retrieval_retriever) instance. |

**Returns:**

Execution status of the function. **AIP_OK** will be returned if the function is successfully executed.

| ID | Error Message |
| --- | --- |
| 0 | Operation successful. |
| 1021200010 | Invalid parameter. |

**For details, see:**

[OH_Retrieval_Retriever](#oh_retrieval_retriever), [OH_Retrieval_Config](#oh_retrieval_config), and [OH_Aip_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-aip#oh_aip_errcode-1)

#### OH_Retrieval_CreateVectorCondition()

```
OH_Retrieval_VectorCondition *OH_Retrieval_CreateVectorCondition()
```

**Description**

Creates a vector retrieval condition.

**Since:** 6.0.0(20)

**Returns:**

If the function is successfully executed, a pointer to the [OH_Retrieval_VectorCondition](#oh_retrieval_vectorcondition) instance is returned. If the function fails to be executed, the pointer is null.

**For details, see:**

[OH_Retrieval_VectorCondition](#oh_retrieval_vectorcondition)

#### OH_Retrieval_DestroyCondition()

```
int OH_Retrieval_DestroyCondition(OH_Retrieval_Condition *condition)
```

**Description**

Destroys the retrieval condition obtained through [OH_Retrieval_CreateCondition](#oh_retrieval_createcondition).

**Since:** 6.0.0(20)

**Parameters:**

| Name | Description |
| --- | --- |
| condition | Pointer to the [OH_Retrieval_Condition](#oh_retrieval_condition) instance. |

**Returns:**

Execution status of the function. **AIP_OK** will be returned if the function is successfully executed.

| ID | Error Message |
| --- | --- |
| 0 | Operation successful. |
| 1021200010 | Invalid parameter. |

**For details, see:**

[OH_Retrieval_Condition](#oh_retrieval_condition), [OH_Aip_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-aip#oh_aip_errcode-1), and [OH_Retrieval_CreateCondition](#oh_retrieval_createcondition)

#### OH_Retrieval_DestroyConfig()

```
int OH_Retrieval_DestroyConfig(OH_Retrieval_Config *config)
```

**Description**

Destroys the retrieval configuration obtained through OH_Retriever_CreateConfig.

**Since:** 6.0.0(20)

**Parameters:**

| Name | Description |
| --- | --- |
| config | Pointer to the [OH_Retrieval_Config](#oh_retrieval_config) instance. |

**Returns:**

Execution status of the function. **AIP_OK** will be returned if the function is successfully executed.

| ID | Error Message |
| --- | --- |
| 0 | Operation successful. |
| 1021200010 | Invalid parameter. |

**For details, see:**

[OH_Retrieval_Config](#oh_retrieval_config), [OH_Aip_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-aip#oh_aip_errcode-1), and [OH_Retrieval_CreateConfig](#oh_retrieval_createconfig)

#### OH_Retrieval_DestroyDbConfig()

```
int OH_Retrieval_DestroyDbConfig(OH_Retrieval_DbConfig *dbConfig)
```

**Description**

Destroys the [OH_Retrieval_DbConfig](#oh_retrieval_dbconfig) created by [OH_Retrieval_CreateDbConfig](#oh_retrieval_createdbconfig).

**Since:** 6.0.0(20)

**Parameters:**

| Name | Description |
| --- | --- |
| dbConfig | Pointer to the [OH_Retrieval_DbConfig](#oh_retrieval_dbconfig) instance. |

**Returns:**

Execution status of the function. **AIP_OK** will be returned if the function is successfully executed.

| ID | Error Message |
| --- | --- |
| 0 | Operation successful. |
| 1021200010 | Invalid parameter. |

**For details, see:**

[OH_Retrieval_DbConfig](#oh_retrieval_dbconfig), [OH_Aip_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-aip#oh_aip_errcode-1), and [OH_Retrieval_CreateDbConfig](#oh_retrieval_createdbconfig)

#### OH_Retrieval_DestroyQuery()

```
int OH_Retrieval_DestroyQuery(OH_Retrieval_Query *query)
```

**Description**

Destroys the retrieval keyword obtained through [OH_Retrieval_CreateQuery](#oh_retrieval_createquery).

**Since:** 6.0.0(20)

**Parameters:**

| Name | Description |
| --- | --- |
| query | Pointer to the [OH_Retrieval_Query](#oh_retrieval_query) instance. |

**Returns:**

Execution status of the function. **AIP_OK** will be returned if the function is successfully executed.

| ID | Error Message |
| --- | --- |
| 0 | Operation successful. |
| 1021200010 | Invalid parameter. |

**For details, see:**

[OH_Retrieval_Query](#oh_retrieval_query), [OH_Aip_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-aip#oh_aip_errcode-1), and [OH_Retrieval_CreateQuery](#oh_retrieval_createquery)

#### OH_Retrieval_DestroyRecord()

```
int OH_Retrieval_DestroyRecord(OH_Retrieval_Record *record)
```

**Description**

Destroys the retrieval result obtained through the retrieval API [OH_Retrieval_Retrieve](#oh_retrieval_retrieve).

**Since:** 6.0.0(20)

**Parameters:**

| Name | Description |
| --- | --- |
| record | Pointer to the [OH_Retrieval_Record](#oh_retrieval_record) instance. |

**Returns:**

Execution status of the function. **AIP_OK** will be returned if the function is successfully executed.

| ID | Error Message |
| --- | --- |
| 0 | Operation successful. |
| 1021200010 | Invalid parameter. |

**For details, see:**

[OH_Retrieval_Record](#oh_retrieval_record), [OH_Aip_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-aip#oh_aip_errcode-1), and [OH_Retrieval_Retrieve](#oh_retrieval_retrieve)

#### OH_Retrieval_DestroyRetriever()

```
int OH_Retrieval_DestroyRetriever(OH_Retrieval_Retriever *retriever)
```

**Description**

Destroys the retriever obtained through [OH_Retrieval_CreateRetriever](#oh_retrieval_createretriever).

**Since:** 6.0.0(20)

**Parameters:**

| Name | Description |
| --- | --- |
| retriever | Pointer to the [OH_Retrieval_Retriever](#oh_retrieval_retriever) instance. |

**Returns:**

Execution status of the function. **AIP_OK** will be returned if the function is successfully executed.

| ID | Error Message |
| --- | --- |
| 0 | Operation successful. |
| 1021200010 | Invalid parameter. |

**For details, see:**

[OH_Retrieval_Retriever](#oh_retrieval_retriever), [OH_Aip_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-aip#oh_aip_errcode-1), and [OH_Retrieval_CreateRetriever](#oh_retrieval_createretriever)

#### OH_Retrieval_DestroySubCondition()

```
int OH_Retrieval_DestroySubCondition(OH_Retrieval_SubCondition *condition)
```

**Description**

Destroy the [OH_Retrieval_SubCondition](#oh_retrieval_subcondition) object.

**Since:** 6.0.0(20)

**Parameters:**

| Name | Description |
| --- | --- |
| condition | Pointer to the [OH_Retrieval_SubCondition](#oh_retrieval_subcondition) instance. |

**Returns:**

Execution status of the function. **AIP_OK** will be returned if the function is successfully executed.

| ID | Error Message |
| --- | --- |
| 0 | Operation successful. |
| 1021200010 | Invalid parameter. |

**For details, see:**

[OH_Retrieval_SubCondition](#oh_retrieval_subcondition), and [OH_Aip_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-aip#oh_aip_errcode-1)

#### OH_Retrieval_DestroyVectorCondition()

```
int OH_Retrieval_DestroyVectorCondition(OH_Retrieval_VectorCondition *condition)
```

**Description**

Destroys the retrieval condition obtained through [OH_Retrieval_CreateVectorCondition](#oh_retrieval_createvectorcondition).

**Since:** 6.0.0(20)

**Parameters:**

| Name | Description |
| --- | --- |
| condition | Pointer to the vector retrieval condition [OH_Retrieval_VectorCondition](#oh_retrieval_vectorcondition). |

**Returns:**

Execution status of the function. **AIP_OK** will be returned if the function is successfully executed.

| ID | Error Message |
| --- | --- |
| 0 | Operation successful. |
| 1021200010 | Invalid parameter. |

**For details, see:**

[OH_Retrieval_VectorCondition](#oh_retrieval_vectorcondition), [OH_Aip_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-aip#oh_aip_errcode-1), and [OH_Retrieval_CreateVectorCondition](#oh_retrieval_createvectorcondition)

#### OH_Retrieval_GetItemSize()

```
int OH_Retrieval_GetItemSize(const OH_Retrieval_RecordItem *items, const char *fieldName, size_t *size)
```

**Description**

Obtains the size of the value of a specified field in the database bucket array [OH_Retrieval_RecordItem](#oh_retrieval_recorditem). The **size** value contains the null terminator.

**Since:** 6.0.0(20)

**Parameters:**

| Name | Description |
| --- | --- |
| items | Pointer to the database bucket array [OH_Retrieval_RecordItem](#oh_retrieval_recorditem) instance. |
| fieldName | Name of the database bucket field. |
| size | Size of the value of a database bucket field. |

**Returns:**

Execution status of the function. **AIP_OK** will be returned if the function is successfully executed.

| ID | Error Message |
| --- | --- |
| 0 | Operation successful. |
| 1021200007 | The field does not exist. |
| 1021200010 | Invalid parameter. |

**For details, see:**

[OH_Retrieval_RecordItem](#oh_retrieval_recorditem), and [OH_Aip_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-aip#oh_aip_errcode-1)

#### OH_Retrieval_GetItemText()

```
int OH_Retrieval_GetItemText(const OH_Retrieval_RecordItem *items, const char *fieldName, char *value, size_t size)
```

**Description**

Obtains the value of a specified field in the database bucket array [OH_Retrieval_RecordItem](#oh_retrieval_recorditem).

**Since:** 6.0.0(20)

**Parameters:**

| Name | Description |
| --- | --- |
| items | Pointer to the database bucket array [OH_Retrieval_RecordItem](#oh_retrieval_recorditem) instance. |
| fieldName | Name of the database bucket field. |
| value | Value of the database bucket field. |
| size | Size of the value of a database bucket field. |

**Returns:**

Execution status of the function. **AIP_OK** will be returned if the function is successfully executed.

| ID | Error Message |
| --- | --- |
| 0 | Operation successful. |
| 1021200007 | The field does not exist. |
| 1021200010 | Invalid parameter. |

**For details, see:**

[OH_Retrieval_RecordItem](#oh_retrieval_recorditem), and [OH_Aip_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-aip#oh_aip_errcode-1)

#### OH_Retrieval_GetRecordItem()

```
int OH_Retrieval_GetRecordItem(const OH_Retrieval_Record *record, uint32_t index, const OH_Retrieval_RecordItem **item)
```

**Description**

Obtains the database bucket array in the retrieval result [OH_Retrieval_Record](#oh_retrieval_record).

**Since:** 6.0.0(20)

**Parameters:**

| Name | Description |
| --- | --- |
| record | Pointer to the [OH_Retrieval_Record](#oh_retrieval_record) instance. |
| index | Index value of the **record** array. The maximum value is **999**. |
| item | Pointer to a single element [OH_Retrieval_RecordItem](#oh_retrieval_recorditem) in the **record** array. |

**Returns:**

Execution status of the function. **AIP_OK** will be returned if the function is successfully executed.

| ID | Error Message |
| --- | --- |
| 0 | Operation successful. |
| 1021200006 | The index number exceeds the allowed range. |
| 1021200010 | Invalid parameter. |

**For details, see:**

[OH_Retrieval_Record](#oh_retrieval_record), [OH_Retrieval_RecordItem](#oh_retrieval_recorditem), and [OH_Aip_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-aip#oh_aip_errcode-1)

#### OH_Retrieval_GetRecordLength()

```
int OH_Retrieval_GetRecordLength(const OH_Retrieval_Record *record, uint32_t *length)
```

**Description**

Obtains the database bucket array in the retrieval result [OH_Retrieval_Record](#oh_retrieval_record).

**Since:** 6.0.0(20)

**Parameters:**

| Name | Description |
| --- | --- |
| record | Pointer to the [OH_Retrieval_Record](#oh_retrieval_record) instance. |
| length | Length of the database bucket array. |

**Returns:**

Execution status of the function. **AIP_OK** will be returned if the function is successfully executed.

| ID | Error Message |
| --- | --- |
| 0 | Operation successful. |
| 1021200010 | Invalid parameter. |

**For details, see:**

[OH_Retrieval_Record](#oh_retrieval_record) and [OH_Aip_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-aip#oh_aip_errcode-1)

#### OH_Retrieval_Retrieve()

```
int OH_Retrieval_Retrieve(const OH_Retrieval_Retriever *retriever, const OH_Retrieval_Query *query, const OH_Retrieval_Condition *condition, void *context, const OH_Retrieval_Callback *callback)
```

**Description**

Performs retrieval. After obtaining the retriever handle, input the retrieval keyword and perform retrieval based on the retrieval condition to obtain the retrieval result. During the API call, temporary cache files are generated under the path **/data/storage/el2/base/cache**. For phones or tablets, this API supports inverted indexing only and does not support vector retrieval. Before the callback is triggered, do not destroy the memory of the input parameter pointer. Otherwise, the program may be abnormal.

**Since:** 6.0.0(20)

**Parameters:**

| Name | Description |
| --- | --- |
| retriever | Retriever handle, which is a pointer to the [OH_Retrieval_Retriever](#oh_retrieval_retriever) instance. |
| query | Query word for retrieval, which is a pointer to the [OH_Retrieval_Query](#oh_retrieval_query) instance. |
| condition | Retrieval condition, which is a pointer to the [OH_Retrieval_Condition](#oh_retrieval_condition) instance. |
| context | Context data provided by a user. The data will be passed back to the function during subsequent calls. |
| callback | Pointer to the [OH_Retrieval_Callback](#oh_retrieval_callback) instance. |

**Returns:**

Execution status of the function. **AIP_OK** will be returned if the function is successfully executed.

| ID | Error Message |
| --- | --- |
| 0 | Operation successful. |
| 1021200005 | An execution error occurred. |
| 1021200010 | Invalid parameter. |
| 1021200012 | Failed to generate an embedding vector. |

**For details, see:**

[OH_Retrieval_Retriever](#oh_retrieval_retriever), [OH_Retrieval_Query](#oh_retrieval_query), [OH_Retrieval_Condition](#oh_retrieval_condition), [OH_Retrieval_Callback](#oh_retrieval_callback), and [OH_Aip_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-aip#oh_aip_errcode-1)

#### OH_Retrieval_SetDbConfig()

```
int OH_Retrieval_SetDbConfig(OH_Retrieval_DbConfig *dbConfig, OH_Rdb_ConfigV2 *rdbConfig)
```

**Description**

Sets the database configuration in [OH_Retrieval_DbConfig](#oh_retrieval_dbconfig).

**Since:** 6.0.0(20)

**Parameters:**

| Name | Description |
| --- | --- |
| dbConfig | Pointer to the [OH_Retrieval_DbConfig](#oh_retrieval_dbconfig) instance. |
| rdbConfig | Pointer to the database configuration instance, which may be the [OH_Rdb_ConfigV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-configv2) instance. |

**Returns:**

Execution status of the function. **AIP_OK** will be returned if the function is successfully executed.

| ID | Error Message |
| --- | --- |
| 0 | Operation successful. |
| 1021200010 | Invalid parameter. |

**For details, see:**

[OH_Retrieval_DbConfig](#oh_retrieval_dbconfig), [OH_Rdb_ConfigV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-configv2), [OH_Aip_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-aip#oh_aip_errcode-1)

#### OH_Retrieval_SetOriginalQuestion()

```
int OH_Retrieval_SetOriginalQuestion(OH_Retrieval_Query *query, const char *question)
```

**Description**

Sets retrieval keywords in [OH_Retrieval_Query](#oh_retrieval_query).

**Since:** 6.0.0(20)

**Parameters:**

| Name | Description |
| --- | --- |
| query | Pointer to the [OH_Retrieval_Query](#oh_retrieval_query) instance. |
| question | Query in plaintext. |

**Returns:**

Execution status of the function. **AIP_OK** will be returned if the function is successfully executed.

| ID | Error Message |
| --- | --- |
| 0 | Operation successful. |
| 1021200008 | The array length exceeds 512 bytes. |
| 1021200010 | Invalid parameter. |

**For details, see:**

[OH_Retrieval_Query](#oh_retrieval_query) and [OH_Aip_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-aip#oh_aip_errcode-1)

#### OH_Retrieval_SetSimilarityThreshold()

```
int OH_Retrieval_SetSimilarityThreshold(OH_Retrieval_VectorCondition *condition, double threshold)
```

**Description**

Sets the similarity threshold of vector retrieval in a retrieval condition.

**Since:** 6.0.0(20)

**Parameters:**

| Name | Description |
| --- | --- |
| condition | Pointer to the [OH_Retrieval_VectorCondition](#oh_retrieval_vectorcondition) instance. |
| threshold | Cosine similarity threshold of vector retrieval. The value range is [0, 1]. |

**Returns:**

Execution status of the function. **AIP_OK** will be returned if the function is successfully executed.

| ID | Error Message |
| --- | --- |
| 0 | Operation successful. |
| 1021200010 | Invalid parameter. |

**For details, see:**

[OH_Retrieval_VectorCondition](#oh_retrieval_vectorcondition) and [OH_Aip_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-aip#oh_aip_errcode-1)

#### OH_Retrieval_SetVectorRecallLimit()

```
int OH_Retrieval_SetVectorRecallLimit(OH_Retrieval_VectorCondition *condition, uint32_t limit)
```

**Description**

Sets the maximum number of vector retrieval results in the retrieval conditions.

**Since:** 6.0.0(20)

**Parameters:**

| Name | Description |
| --- | --- |
| condition | Pointer to the [OH_Retrieval_VectorCondition](#oh_retrieval_vectorcondition) instance. |
| limit | Maximum number of vector retrieval results. The value range is [1, 1000]. |

**Returns:**

Execution status of the function. **AIP_OK** will be returned if the function is successfully executed.

| ID | Error Message |
| --- | --- |
| 0 | Operation successful. |
| 1021200010 | Invalid parameter. |

**For details, see:**

[OH_Retrieval_VectorCondition](#oh_retrieval_vectorcondition) and [OH_Aip_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-aip#oh_aip_errcode-1)
