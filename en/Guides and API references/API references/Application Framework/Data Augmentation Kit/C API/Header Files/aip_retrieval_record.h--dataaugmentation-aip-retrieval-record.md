---
title: "aip_retrieval_record.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-aip-retrieval-record
fileName: dataaugmentation-aip-retrieval-record
lang: en
section: "Guides and API references > API references > Application Framework > Data Augmentation Kit > C API > Header Files"
updated: "2026-12-02 11:57:40"
---
# aip_retrieval_record.h

#### Overview

Provides APIs related to retrieval results.

The retrieval result (OH_Retrieval_Record) is the returned data of the knowledge retrieval operation, including the fields and their values retrieved from the knowledge base. The retrieval result consists of multiple database bucket arrays (OH_Retrieval_RecordItem). Each bucket array corresponds to a matched record, which contains the names and values of the fields in the record.

This function is applicable to application scenarios where related information needs to be obtained from the knowledge base and displayed, for example, obtaining retrieval results from the knowledge Q&A system and extracting matching records in intelligent recommendation.

**File to include**: #include "dataaugmentation/retrieval/aip_retrieval_record.h"

**Library**: libretrieval_ndk.so

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

**Related module**: [Retrieval](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval)

#### Summary

#### Types

| Name | Description |
| --- | --- |
| typedef struct [OH_Retrieval_Record](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_record) [OH_Retrieval_Record](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_record) | Defines the retrieval result, including the fields returned from the knowledge base and their values. |
| typedef struct [OH_Retrieval_RecordItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_recorditem) [OH_Retrieval_RecordItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_recorditem) | Defines the database bucket array in the retrieval result. |

#### Functions

| Name | Description |
| --- | --- |
| int [OH_Retrieval_DestroyRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_destroyrecord) ([OH_Retrieval_Record](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_record) *record) | Destroys the retrieval result obtained through the retrieval API [OH_Retrieval_Retrieve](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_retrieve). |
| int [OH_Retrieval_GetRecordLength](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_getrecordlength) (const [OH_Retrieval_Record](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_record) *record, uint32_t *length) | Obtains the length of the database bucket array in the retrieval result [OH_Retrieval_Record](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_record). |
| int [OH_Retrieval_GetRecordItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_getrecorditem) (const [OH_Retrieval_Record](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_record) *record, uint32_t index, const [OH_Retrieval_RecordItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_recorditem) **item) | Obtains the database bucket array in the retrieval result [OH_Retrieval_Record](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_record). |
| int [OH_Retrieval_GetItemSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_getitemsize) (const [OH_Retrieval_RecordItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_recorditem) *items, const char *fieldName, size_t *size) | Obtains the size of the value of a specified field in the database bucket array [OH_Retrieval_RecordItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_recorditem). The **size** value contains the null terminator. |
| int [OH_Retrieval_GetItemText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_getitemtext) (const [OH_Retrieval_RecordItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_recorditem) *items, const char *fieldName, char *value, size_t size) | Obtains the value of a specified field in the database bucket array [OH_Retrieval_RecordItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-capi-retrieval#oh_retrieval_recorditem). |
