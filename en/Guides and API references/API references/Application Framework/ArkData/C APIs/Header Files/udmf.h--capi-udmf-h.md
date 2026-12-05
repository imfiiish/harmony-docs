---
title: "udmf.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h
fileName: capi-udmf-h
lang: en
section: "Guides and API references > API references > Application Framework > ArkData > C APIs > Header Files"
updated: "2026-12-02 11:58:36"
---
# udmf.h

#### Overview

Defines the APIs, data structs, and enums for accessing the UDMF. If the parameter type is char*, the string must end with a null character ('\0').

**File to include**: <database/udmf/udmf.h>

**Library**: libudmf.so

**System capability**: SystemCapability.DistributedDataManager.UDMF.Core

**Since**: 12

**Related module**: [UDMF](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) | OH_UdmfData | Defines a struct for a unified data object. |
| [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) | OH_UdmfRecord | Defines a struct for a data record in a unified data object. |
| [OH_UdmfRecordProvider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecordprovider) | OH_UdmfRecordProvider | Defines a struct for the data record provider in a unified data object. |
| [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) | OH_UdmfProperty | Defines a struct for a data record property in a uniform data object. |
| [OH_Udmf_ProgressInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmf-progressinfo) | OH_Udmf_ProgressInfo | Defines a struct for progress information. |
| [OH_UdmfGetDataParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfgetdataparams) | OH_UdmfGetDataParams | Defines a struct for parameters used to obtain UDMF data asynchronously. |
| [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions) | OH_UdmfOptions | Defines the optional parameters for data operations. |
| [OH_UdmfDataLoadParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadparams) | OH_UdmfDataLoadParams | Defines a struct for data loading parameters. |
| [OH_UdmfDataLoadInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadinfo) | OH_UdmfDataLoadInfo | Defines a struct for the data loading information. |

#### Enums

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [Udmf_Intention](#udmf_intention) | Udmf_Intention | Enumerates the UDMF data channel types. |
| [Udmf_ShareOption](#udmf_shareoption) | Udmf_ShareOption | Enumerates the options for using the unified data in a device. |
| [Udmf_FileConflictOptions](#udmf_fileconflictoptions) | Udmf_FileConflictOptions | Enumerates the options used to resolve file copy conflicts. |
| [Udmf_ProgressIndicator](#udmf_progressindicator) | Udmf_ProgressIndicator | Enumerates the progress indicator options. You can use the default progress indicator as required. |
| [Udmf_Visibility](#udmf_visibility) | Udmf_Visibility | Enumerates data visibility level. |

#### Macros

| Name | Description |
| --- | --- |
| UDMF_KEY_BUFFER_LEN (512) | Minimum space length of the unique identifier of a unified data object. **Since:** 12 |

#### Functions

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [typedef void (*OH_Udmf_DataProgressListener)(OH_Udmf_ProgressInfo* progressInfo, OH_UdmfData* data)](#oh_udmf_dataprogresslistener) | OH_Udmf_DataProgressListener | Defines the callback used to return the data retrieval progress information and data obtained. A null pointer is returned if the progress is less than 100%. The data obtained is returned only when the progress reaches 100%. |
| [OH_UdmfData* OH_UdmfData_Create()](#oh_udmfdata_create) | - | Creates an [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance and a pointer to it. If this pointer is no longer required, use [OH_UdmfData_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#oh_udmfdata_destroy) to destroy it. Otherwise, memory leaks may occur. |
| [void OH_UdmfData_Destroy(OH_UdmfData* pThis)](#oh_udmfdata_destroy) | - | Destroys an [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance. |
| [int OH_UdmfData_AddRecord(OH_UdmfData* pThis, OH_UdmfRecord* record)](#oh_udmfdata_addrecord) | - | Adds an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) to an [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance. |
| [bool OH_UdmfData_HasType(OH_UdmfData* pThis, const char* type)](#oh_udmfdata_hastype) | - | Checks whether the specified type exists in an [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance. |
| [char** OH_UdmfData_GetTypes(OH_UdmfData* pThis, unsigned int* count)](#oh_udmfdata_gettypes) | - | Obtains all data types in an [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance. |
| [OH_UdmfRecord** OH_UdmfData_GetRecords(OH_UdmfData* pThis, unsigned int* count)](#oh_udmfdata_getrecords) | - | Obtains all records contained in an [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance. |
| [typedef void (*UdmfData_Finalize)(void* context)](#udmfdata_finalize) | UdmfData_Finalize | Defines a callback function used to release the context. This callback is invoked when the **OH_UdmfRecordProvider** instance is destroyed. |
| [OH_UdmfRecordProvider* OH_UdmfRecordProvider_Create()](#oh_udmfrecordprovider_create) | - | Creates an [OH_UdmfRecordProvider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecordprovider) instance and a pointer to it. If this pointer is no longer required, use [OH_UdmfRecordProvider_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#oh_udmfrecordprovider_destroy) to destroy it. Otherwise, memory leaks may occur. |
| [int OH_UdmfRecordProvider_Destroy(OH_UdmfRecordProvider* provider)](#oh_udmfrecordprovider_destroy) | - | Destroys an [OH_UdmfRecordProvider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecordprovider) instance. |
| [typedef void* (*OH_UdmfRecordProvider_GetData)(void* context, const char* type)](#oh_udmfrecordprovider_getdata) | OH_UdmfRecordProvider_GetData | Defines a callback function used to obtain data by type. This callback will be invoked to return the data obtained from **OH_UdmfRecord**. |
| [int OH_UdmfRecordProvider_SetData(OH_UdmfRecordProvider* provider, void* context, const OH_UdmfRecordProvider_GetData callback, const UdmfData_Finalize finalize)](#oh_udmfrecordprovider_setdata) | - | Sets a callback for an **OH_UdmfRecordProvider** instance to provide data. |
| [OH_UdmfRecord* OH_UdmfRecord_Create()](#oh_udmfrecord_create) | - | Creates an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance and a pointer to it. If this pointer is no longer required, use [OH_UdmfRecord_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#oh_udmfrecord_destroy) to destroy it. Otherwise, memory leaks may occur. |
| [void OH_UdmfRecord_Destroy(OH_UdmfRecord* pThis)](#oh_udmfrecord_destroy) | - | Destroys an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| [int OH_UdmfRecord_AddGeneralEntry(OH_UdmfRecord* pThis, const char* typeId, unsigned char* entry, unsigned int count)](#oh_udmfrecord_addgeneralentry) | - | Adds customized general data to an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. This API cannot be used to add data of UDS types (such as PlainText, Link, and Pixelmap). |
| [int OH_UdmfRecord_AddPlainText(OH_UdmfRecord* pThis, OH_UdsPlainText* plainText)](#oh_udmfrecord_addplaintext) | - | Adds data of the [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) type to an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| [int OH_UdmfRecord_AddHyperlink(OH_UdmfRecord* pThis, OH_UdsHyperlink* hyperlink)](#oh_udmfrecord_addhyperlink) | - | Adds data of the [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink) type to an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| [int OH_UdmfRecord_AddHtml(OH_UdmfRecord* pThis, OH_UdsHtml* html)](#oh_udmfrecord_addhtml) | - | Adds data of the [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) type to an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| [int OH_UdmfRecord_AddAppItem(OH_UdmfRecord* pThis, OH_UdsAppItem* appItem)](#oh_udmfrecord_addappitem) | - | Adds data of the [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) type to an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| [int OH_UdmfRecord_AddFileUri(OH_UdmfRecord* pThis, OH_UdsFileUri* fileUri)](#oh_udmfrecord_addfileuri) | - | Adds data of the [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) type to an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| [int OH_UdmfRecord_AddPixelMap(OH_UdmfRecord* pThis, OH_UdsPixelMap* pixelMap)](#oh_udmfrecord_addpixelmap) | - | Adds data of the [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap) type to an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| [int OH_UdmfRecord_AddArrayBuffer(OH_UdmfRecord* record, const char* type, OH_UdsArrayBuffer* buffer)](#oh_udmfrecord_addarraybuffer) | - | Adds data of the [OH_UdsArrayBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsarraybuffer) type to an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| [int OH_UdmfRecord_AddContentForm(OH_UdmfRecord* pThis, OH_UdsContentForm* contentForm)](#oh_udmfrecord_addcontentform) | - | Adds data of the [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) type to an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| [char** OH_UdmfRecord_GetTypes(OH_UdmfRecord* pThis, unsigned int* count)](#oh_udmfrecord_gettypes) | - | Obtains all data types in an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| [int OH_UdmfRecord_GetGeneralEntry(OH_UdmfRecord* pThis, const char* typeId, unsigned char** entry, unsigned int* count)](#oh_udmfrecord_getgeneralentry) | - | Obtains the data of the specified type in an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| [int OH_UdmfRecord_GetPlainText(OH_UdmfRecord* pThis, OH_UdsPlainText* plainText)](#oh_udmfrecord_getplaintext) | - | Obtains [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) data from an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| [int OH_UdmfRecord_GetHyperlink(OH_UdmfRecord* pThis, OH_UdsHyperlink* hyperlink)](#oh_udmfrecord_gethyperlink) | - | Obtains [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink) data from an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| [int OH_UdmfRecord_GetHtml(OH_UdmfRecord* pThis, OH_UdsHtml* html)](#oh_udmfrecord_gethtml) | - | Obtains [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) data from an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| [int OH_UdmfRecord_GetAppItem(OH_UdmfRecord* pThis, OH_UdsAppItem* appItem)](#oh_udmfrecord_getappitem) | - | Obtains [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) data from an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| [int OH_UdmfRecord_SetProvider(OH_UdmfRecord* pThis, const char* const* types, unsigned int count, OH_UdmfRecordProvider* provider)](#oh_udmfrecord_setprovider) | - | Sets the [OH_UdmfRecordProvider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecordprovider) in an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| [int OH_UdmfRecord_GetFileUri(OH_UdmfRecord* pThis, OH_UdsFileUri* fileUri)](#oh_udmfrecord_getfileuri) | - | Obtains [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) data from an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| [int OH_UdmfRecord_GetPixelMap(OH_UdmfRecord* pThis, OH_UdsPixelMap* pixelMap)](#oh_udmfrecord_getpixelmap) | - | Obtains [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap) data from an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| [int OH_UdmfRecord_GetArrayBuffer(OH_UdmfRecord* record, const char* type, OH_UdsArrayBuffer* buffer)](#oh_udmfrecord_getarraybuffer) | - | Obtains [OH_UdsArrayBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsarraybuffer) data from an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| [int OH_UdmfRecord_GetContentForm(OH_UdmfRecord* pThis, OH_UdsContentForm* contentForm)](#oh_udmfrecord_getcontentform) | - | Obtains [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) data from an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| [int OH_UdmfData_GetPrimaryPlainText(OH_UdmfData* data, OH_UdsPlainText* plainText)](#oh_udmfdata_getprimaryplaintext) | - | Obtains the first [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) data from an [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance. |
| [int OH_UdmfData_GetPrimaryHtml(OH_UdmfData* data, OH_UdsHtml* html)](#oh_udmfdata_getprimaryhtml) | - | Obtains the first [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) data from an [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance. |
| [int OH_UdmfData_GetRecordCount(OH_UdmfData* data)](#oh_udmfdata_getrecordcount) | - | Obtains the number of data records contained in an [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance. |
| [OH_UdmfRecord* OH_UdmfData_GetRecord(OH_UdmfData* data, unsigned int index)](#oh_udmfdata_getrecord) | - | Obtains the specified data record from an [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance. |
| [bool OH_UdmfData_IsLocal(OH_UdmfData* data)](#oh_udmfdata_islocal) | - | Checks whether an [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance is from the local device. |
| [OH_UdmfProperty* OH_UdmfProperty_Create(OH_UdmfData* unifiedData)](#oh_udmfproperty_create) | - | Creates an [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) instance and a pointer to it. If this pointer is no longer required, use [OH_UdmfProperty_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#oh_udmfproperty_destroy) to destroy it. Otherwise, memory leaks may occur. |
| [void OH_UdmfProperty_Destroy(OH_UdmfProperty* pThis)](#oh_udmfproperty_destroy) | - | Destroys an [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) instance. |
| [const char* OH_UdmfProperty_GetTag(OH_UdmfProperty* pThis)](#oh_udmfproperty_gettag) | - | Obtains the custom tag value from an [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) instance. |
| [int64_t OH_UdmfProperty_GetTimestamp(OH_UdmfProperty* pThis)](#oh_udmfproperty_gettimestamp) | - | Obtains the timestamp from an [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) instance. |
| [Udmf_ShareOption OH_UdmfProperty_GetShareOption(OH_UdmfProperty* pThis)](#oh_udmfproperty_getshareoption) | - | Obtains the share option from an [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) instance. |
| [int OH_UdmfProperty_GetExtrasIntParam(OH_UdmfProperty* pThis, const char* key, int defaultValue)](#oh_udmfproperty_getextrasintparam) | - | Obtains the customized extra integer parameter from an [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) instance. |
| [const char* OH_UdmfProperty_GetExtrasStringParam(OH_UdmfProperty* pThis, const char* key)](#oh_udmfproperty_getextrasstringparam) | - | Obtains the customized extra string parameter from an [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) instance. |
| [int OH_UdmfProperty_SetTag(OH_UdmfProperty* pThis, const char* tag)](#oh_udmfproperty_settag) | - | Sets the tag value for an [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) instance. |
| [int OH_UdmfProperty_SetShareOption(OH_UdmfProperty* pThis, Udmf_ShareOption option)](#oh_udmfproperty_setshareoption) | - | Sets the [Udmf_ShareOption](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#udmf_shareoption) for an [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) instance. |
| [int OH_UdmfProperty_SetExtrasIntParam(OH_UdmfProperty* pThis, const char* key, int param)](#oh_udmfproperty_setextrasintparam) | - | Sets the extra integer parameter for an [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) instance. |
| [int OH_UdmfProperty_SetExtrasStringParam(OH_UdmfProperty* pThis, const char* key, const char* param)](#oh_udmfproperty_setextrasstringparam) | - | Sets the extra string parameter for an [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) instance. |
| [OH_UdmfOptions* OH_UdmfOptions_Create()](#oh_udmfoptions_create) | - | Creates an [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions) instance. If this pointer is no longer required, use [OH_UdmfOptions_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#oh_udmfoptions_destroy) to destroy it. Otherwise, memory leaks may occur. |
| [void OH_UdmfOptions_Destroy(OH_UdmfOptions* pThis)](#oh_udmfoptions_destroy) | - | Destroys an [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions) instance. |
| [const char* OH_UdmfOptions_GetKey(OH_UdmfOptions* pThis)](#oh_udmfoptions_getkey) | - | Obtains the key (unique identifier) from an [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions) instance. |
| [int OH_UdmfOptions_SetKey(OH_UdmfOptions* pThis, const char* key)](#oh_udmfoptions_setkey) | - | Sets the key (unique identifier) in an [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions) instance. |
| [Udmf_Intention OH_UdmfOptions_GetIntention(OH_UdmfOptions* pThis)](#oh_udmfoptions_getintention) | - | Obtains the data channel information from an [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions) instance. |
| [int OH_UdmfOptions_SetIntention(OH_UdmfOptions* pThis, Udmf_Intention intention)](#oh_udmfoptions_setintention) | - | Sets the data channel content parameter in an [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions) instance. |
| [int OH_UdmfOptions_Reset(OH_UdmfOptions* pThis)](#oh_udmfoptions_reset) | - | Resets an [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions) instance to empty. |
| [int OH_Udmf_GetUnifiedData(const char* key, Udmf_Intention intention, OH_UdmfData* unifiedData)](#oh_udmf_getunifieddata) | - | Obtains an [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance from the UDMF database. |
| [int OH_Udmf_GetUnifiedDataByOptions(OH_UdmfOptions* options, OH_UdmfData** dataArray, unsigned int* dataSize)](#oh_udmf_getunifieddatabyoptions) | - | Obtains an [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance from the UDMF database by data channel type. |
| [int OH_Udmf_SetUnifiedData(Udmf_Intention intention, OH_UdmfData* unifiedData, char* key, unsigned int keyLen)](#oh_udmf_setunifieddata) | - | Writes a unified data object [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) to the UDMF database by specifying the data channel type. |
| [int OH_Udmf_SetUnifiedDataByOptions(OH_UdmfOptions* options, OH_UdmfData *unifiedData, char *key, unsigned int keyLen)](#oh_udmf_setunifieddatabyoptions) | - | Writes a unified data object [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) to the UDMF database by specifying the data operation options. |
| [int OH_Udmf_UpdateUnifiedData(OH_UdmfOptions* options, OH_UdmfData* unifiedData)](#oh_udmf_updateunifieddata) | - | Updates an [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance in the UDMF database. |
| [int OH_Udmf_DeleteUnifiedData(OH_UdmfOptions* options, OH_UdmfData** dataArray, unsigned int* dataSize)](#oh_udmf_deleteunifieddata) | - | Deletes an [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance from the UDMF database. |
| [void OH_Udmf_DestroyDataArray(OH_UdmfData** dataArray, unsigned int dataSize)](#oh_udmf_destroydataarray) | - | Destroys the memory of the data array. |
| [int OH_UdmfProgressInfo_GetProgress(OH_Udmf_ProgressInfo* progressInfo)](#oh_udmfprogressinfo_getprogress) | - | Obtains the progress (in percentage) from an [OH_Udmf_ProgressInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmf-progressinfo) instance. |
| [int OH_UdmfProgressInfo_GetStatus(OH_Udmf_ProgressInfo* progressInfo)](#oh_udmfprogressinfo_getstatus) | - | Obtains the status information from an [OH_Udmf_ProgressInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmf-progressinfo) instance. |
| [OH_UdmfGetDataParams* OH_UdmfGetDataParams_Create()](#oh_udmfgetdataparams_create) | - | Creates an [OH_UdmfGetDataParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfgetdataparams) instance and a pointer to it. If this pointer is no longer required, use [OH_UdmfGetDataParams_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#oh_udmfgetdataparams_destroy) to destroy it. Otherwise, memory leaks may occur. |
| [void OH_UdmfGetDataParams_Destroy(OH_UdmfGetDataParams* pThis)](#oh_udmfgetdataparams_destroy) | - | Destroys an [OH_UdmfGetDataParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfgetdataparams) instance. |
| [void OH_UdmfGetDataParams_SetDestUri(OH_UdmfGetDataParams* params, const char* destUri)](#oh_udmfgetdataparams_setdesturi) | - | Sets the destination directory in an [OH_UdmfGetDataParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfgetdataparams) instance. If the destination directory is set, data of the file type will be copied to the specified directory. The file type data obtained in the callback will be replaced with the URI of the destination directory. If the destination directory is not specified, the file will not be copied. The file type data obtained in the callback is the URI of the source directory. If the application involves complex file processing or files need to be copied to multiple directories, you are advised to leave this parameter unspecified and let the application handle the file copy. |
| [void OH_UdmfGetDataParams_SetFileConflictOptions(OH_UdmfGetDataParams* params, const Udmf_FileConflictOptions options)](#oh_udmfgetdataparams_setfileconflictoptions) | - | Sets the policy for resolving file conflicts in an [OH_UdmfGetDataParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfgetdataparams) instance. |
| [void OH_UdmfGetDataParams_SetProgressIndicator(OH_UdmfGetDataParams* params, const Udmf_ProgressIndicator progressIndicator)](#oh_udmfgetdataparams_setprogressindicator) | - | Sets the progress indicator in an [OH_UdmfGetDataParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfgetdataparams) instance. |
| [void OH_UdmfGetDataParams_SetDataProgressListener(OH_UdmfGetDataParams* params, const OH_Udmf_DataProgressListener dataProgressListener)](#oh_udmfgetdataparams_setdataprogresslistener) | - | Sets the callback used to return the progress obtained in an [OH_UdmfGetDataParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfgetdataparams) instance. |
| [Udmf_Visibility OH_UdmfOptions_GetVisibility(OH_UdmfOptions* pThis)](#oh_udmfoptions_getvisibility) | - | Obtains the data visibility level from an [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions) instance. |
| [int OH_UdmfOptions_SetVisibility(OH_UdmfOptions* pThis, Udmf_Visibility visibility)](#oh_udmfoptions_setvisibility) | - | Sets the data visibility level in an [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions) instance. |
| [typedef OH_UdmfData* (*OH_Udmf_DataLoadHandler)(OH_UdmfDataLoadInfo* acceptableInfo)](#oh_udmf_dataloadhandler) | OH_Udmf_DataLoadHandler | Defines the callback used to load data. |
| [OH_UdmfDataLoadParams* OH_UdmfDataLoadParams_Create()](#oh_udmfdataloadparams_create) | - | Creates a pointer to a data load parameter [OH_UdmfDataLoadParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadparams) instance. When the pointer is no longer needed, use [OH_UdmfDataLoadParams_Destroy](#oh_udmfdataloadparams_destroy) to destroy the instance; otherwise, memory leaks may occur. |
| [void OH_UdmfDataLoadParams_Destroy(OH_UdmfDataLoadParams* pThis)](#oh_udmfdataloadparams_destroy) | - | Destroys an [OH_UdmfDataLoadParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadparams) instance. |
| [void OH_UdmfDataLoadParams_SetLoadHandler(OH_UdmfDataLoadParams* params, const OH_Udmf_DataLoadHandler dataLoadHandler)](#oh_udmfdataloadparams_setloadhandler) | - | Sets the processing function for data loading in an [OH_UdmfDataLoadParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadparams) instance. |
| [void OH_UdmfDataLoadParams_SetDataLoadInfo(OH_UdmfDataLoadParams* params, OH_UdmfDataLoadInfo* dataLoadInfo)](#oh_udmfdataloadparams_setdataloadinfo) | - | Sets data loading information in an [OH_UdmfDataLoadParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadparams) instance. |
| [OH_UdmfDataLoadInfo* OH_UdmfDataLoadInfo_Create()](#oh_udmfdataloadinfo_create) | - | Creates a pointer to a data load information [OH_UdmfDataLoadInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadinfo) instance. When the pointer is no longer needed, use [OH_UdmfDataLoadInfo_Destroy](#oh_udmfdataloadinfo_destroy) to destroy the instance; otherwise, memory leaks may occur. |
| [void OH_UdmfDataLoadInfo_Destroy(OH_UdmfDataLoadInfo* dataLoadInfo)](#oh_udmfdataloadinfo_destroy) | - | Destroys an [OH_UdmfDataLoadInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadinfo) instance. |
| [char** OH_UdmfDataLoadInfo_GetTypes(OH_UdmfDataLoadInfo* dataLoadInfo, unsigned int* count)](#oh_udmfdataloadinfo_gettypes) | - | Obtains the data types from an [OH_UdmfDataLoadInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadinfo) instance. |
| [void OH_UdmfDataLoadInfo_SetType(OH_UdmfDataLoadInfo* dataLoadInfo, const char* type)](#oh_udmfdataloadinfo_settype) | - | Sets the data type in an [OH_UdmfDataLoadInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadinfo) instance. |
| [int OH_UdmfDataLoadInfo_GetRecordCount(OH_UdmfDataLoadInfo* dataLoadInfo)](#oh_udmfdataloadinfo_getrecordcount) | - | Obtains the number of records in an [OH_UdmfDataLoadInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadinfo) instance. |
| [void OH_UdmfDataLoadInfo_SetRecordCount(OH_UdmfDataLoadInfo* dataLoadInfo, unsigned int recordCount)](#oh_udmfdataloadinfo_setrecordcount) | - | Sets the number of records in an [OH_UdmfDataLoadInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadinfo) instance. |
| [OH_UdmfData* OH_UDMF_GetDataElementAt(OH_UdmfData** dataArray, unsigned int index)](#oh_udmf_getdataelementat) | - | Obtains the unified data object with the specified index from an [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) array. |
| [int OH_UdmfProperty_SetAuthPermission(OH_UdmfProperty* pThis, uint32_t authPolicy)](#oh_udmfproperty_setauthpermission) | - | Sets permissions in [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty), which take effect on [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata). |

#### Enum Description

#### Udmf_Intention

```
enum Udmf_Intention
```

**Description**

Enumerates the UDMF data channel types.

**Since**: 12

| Name | Description |
| --- | --- |
| UDMF_INTENTION_DRAG | Channel for dragging data. |
| UDMF_INTENTION_PASTEBOARD | Channel for pasteboard data. |
| UDMF_INTENTION_DATA_HUB | Public data channel. **Since**: 20 |
| UDMF_INTENTION_SYSTEM_SHARE | Channel for sharing data by the system. **Since**: 20 |
| UDMF_INTENTION_PICKER | Channel for picker data. **Since**: 20 |
| UDMF_INTENTION_MENU | Channel for menu data. **Since**: 20 |

#### Udmf_ShareOption

```
enum Udmf_ShareOption
```

**Description**

Enumerates the options for using the unified data in a device.

**Since**: 12

| Name | Description |
| --- | --- |
| SHARE_OPTIONS_INVALID | Invalid use. |
| SHARE_OPTIONS_IN_APP | **UnifiedData** can be used only in the same application of a device. |
| SHARE_OPTIONS_CROSS_APP | **UnifiedData** can be used across applications of a device. |

#### Udmf_FileConflictOptions

```
enum Udmf_FileConflictOptions
```

**Description**

Enumerates the options used to resolve file copy conflicts.

**Since**: 15

| Name | Description |
| --- | --- |
| UDMF_OVERWRITE = 0 | Overwrites the file with the same name in the destination directory. This is the default value. |
| UDMF_SKIP = 1 | Skips the file if there is a file with the same name in the destination directory. |

#### Udmf_ProgressIndicator

```
enum Udmf_ProgressIndicator
```

**Description**

Enumerates the progress indicator options. You can use the default progress indicator as required.

**Since**: 15

| Name | Description |
| --- | --- |
| UDMF_NONE = 0 | The default progress indicator is not used. |
| UDMF_DEFAULT = 1 | The default progress indicator is used. If data is obtained within 500 ms, the default progress bar is not started. |

#### Udmf_Visibility

```
enum Udmf_Visibility
```

**Description**

Enumerates data visibility level.

**Since**: 20

| Name | Description |
| --- | --- |
| UDMF_ALL | Visible to all applications. |
| UDMF_OWN_PROCESS | Visible only to the data provider. |

#### Function Description

#### OH_UdmfGetDataParams_SetAcceptableInfo()

```
void OH_UdmfGetDataParams_SetAcceptableInfo(OH_UdmfGetDataParams* params, OH_UdmfDataLoadInfo* acceptableInfo)
```

**Description**

Sets the acceptable data description in an [OH_UdmfGetDataParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfgetdataparams) instance.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfGetDataParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfgetdataparams)* params | Pointer to the [OH_UdmfGetDataParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfgetdataparams) instance. |
| [OH_UdmfDataLoadInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadinfo)* acceptableInfo | Pointer to the [OH_UdmfDataLoadInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadinfo) instance. |

#### OH_UdmfDataLoadParams_Create()

```
OH_UdmfDataLoadParams* OH_UdmfDataLoadParams_Create()
```

**Description**

Creates an [OH_UdmfDataLoadParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadparams) instance and a pointer to it.

If this pointer is no longer required, use [OH_UdmfDataLoadParams_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#oh_udmfdataloadparams_destroy) to destroy it. Otherwise, memory leaks may occur.

**Since**: 20

**Returns**

| Type | Description |
| --- | --- |
| [OH_UdmfDataLoadParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadparams)* | Returns a pointer to the [OH_UdmfDataLoadParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadparams) instance created if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdmfDataLoadParams_Destroy()

```
void OH_UdmfDataLoadParams_Destroy(OH_UdmfDataLoadParams* pThis)
```

**Description**

Destroys an [OH_UdmfDataLoadParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadparams) instance.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfDataLoadParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadparams)* pThis | Pointer to the [OH_UdmfDataLoadParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadparams) instance. |

#### OH_UdmfDataLoadParams_SetLoadHandler()

```
void OH_UdmfDataLoadParams_SetLoadHandler(OH_UdmfDataLoadParams* params, const OH_Udmf_DataLoadHandler dataLoadHandler)
```

**Description**

Sets the processing function for data loading in an [OH_UdmfDataLoadParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadparams) instance.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfDataLoadParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadparams)* params | Pointer to the [OH_UdmfDataLoadParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadparams) instance. |
| [const OH_Udmf_DataLoadHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#oh_udmf_dataloadhandler) dataLoadHandler | User-defined processing function for data loading. |

#### OH_UdmfDataLoadParams_SetDataLoadInfo()

```
void OH_UdmfDataLoadParams_SetDataLoadInfo(OH_UdmfDataLoadParams* params, OH_UdmfDataLoadInfo* dataLoadInfo)
```

**Description**

Sets data loading information in an [OH_UdmfDataLoadParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadparams) instance.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfDataLoadParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadparams)* params | Pointer to the [OH_UdmfDataLoadParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadparams) instance. |
| [OH_UdmfDataLoadInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadinfo)* dataLoadInfo | Pointer to the [OH_UdmfDataLoadInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadinfo) instance. |

#### OH_UdmfDataLoadInfo_Create()

```
OH_UdmfDataLoadInfo* OH_UdmfDataLoadInfo_Create()
```

**Description**

Creates an [OH_UdmfDataLoadInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadinfo) instance.

If this pointer is no longer required, use [OH_UdmfDataLoadInfo_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#oh_udmfdataloadinfo_destroy) to destroy it. Otherwise, memory leaks may occur.

**Since**: 20

**Returns**

| Type | Description |
| --- | --- |
| [OH_UdmfDataLoadInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadinfo)* | Returns a pointer to the [OH_UdmfDataLoadInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadinfo) instance created if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdmfDataLoadInfo_Destroy()

```
void OH_UdmfDataLoadInfo_Destroy(OH_UdmfDataLoadInfo* dataLoadInfo)
```

**Description**

Destroys an [OH_UdmfDataLoadInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadinfo) instance.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfDataLoadInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadinfo)* dataLoadInfo | Pointer to the [OH_UdmfDataLoadInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadinfo) instance. |

#### OH_UdmfDataLoadInfo_GetTypes()

```
char** OH_UdmfDataLoadInfo_GetTypes(OH_UdmfDataLoadInfo* dataLoadInfo, unsigned int* count)
```

**Description**

Obtains the data types from an [OH_UdmfDataLoadInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadinfo) instance.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfDataLoadInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadinfo)* dataLoadInfo | Pointer to the [OH_UdmfDataLoadInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadinfo) instance. |
| unsigned int* count | Number of data types returned. |

**Returns**

| Type | Description |
| --- | --- |
| char** | String array of the returned data types. |

#### OH_UdmfDataLoadInfo_SetType()

```
void OH_UdmfDataLoadInfo_SetType(OH_UdmfDataLoadInfo* dataLoadInfo, const char* type)
```

**Description**

Sets the data type in an [OH_UdmfDataLoadInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadinfo) instance.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfDataLoadInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadinfo)* dataLoadInfo | Pointer to the [OH_UdmfDataLoadInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadinfo) instance. |
| const char* type | A sting indicating the data type. |

#### OH_UdmfDataLoadInfo_GetRecordCount()

```
int OH_UdmfDataLoadInfo_GetRecordCount(OH_UdmfDataLoadInfo* dataLoadInfo)
```

**Description**

Obtains the number of records in an [OH_UdmfDataLoadInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadinfo) instance.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfDataLoadInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadinfo)* dataLoadInfo | Pointer to the [OH_UdmfDataLoadInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadinfo) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Number of records. |

#### OH_UdmfDataLoadInfo_SetRecordCount()

```
void OH_UdmfDataLoadInfo_SetRecordCount(OH_UdmfDataLoadInfo* dataLoadInfo, unsigned int recordCount)
```

**Description**

Sets the number of records in an [OH_UdmfDataLoadInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadinfo) instance.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfDataLoadInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadinfo)* dataLoadInfo | Pointer to the [OH_UdmfDataLoadInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadinfo) instance. |
| unsigned int recordCount | Number of records. |

#### OH_Udmf_DataLoadHandler()

```
typedef OH_UdmfData* (*OH_Udmf_DataLoadHandler)(OH_UdmfDataLoadInfo* acceptableInfo)
```

**Description**

Defines the callback used to load data.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfDataLoadInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdataloadinfo)* acceptableInfo | Data type and data size that can be received. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata)* | Pointer to the data to be loaded. |

#### OH_UdmfOptions_GetVisibility()

```
Udmf_Visibility OH_UdmfOptions_GetVisibility(OH_UdmfOptions* pThis)
```

**Description**

Obtains the data visibility level from an [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions) instance.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions)* pThis | Pointer to the [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions) instance. |

**Returns**

| Type | Description |
| --- | --- |
| [Udmf_Visibility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#udmf_visibility) | Value of the [Udmf_Visibility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#udmf_visibility) instance obtained. |

#### OH_UdmfOptions_SetVisibility()

```
int OH_UdmfOptions_SetVisibility(OH_UdmfOptions* pThis, Udmf_Visibility visibility)
```

**Description**

Sets the data visibility level in an [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions) instance.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions)* pThis | Pointer to the [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions) instance. |
| [Udmf_Visibility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#udmf_visibility) visibility | Data visibility level [Udmf_Visibility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#udmf_visibility). |

**Returns**

| Type | Description |
| --- | --- |
| int | Execution result. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. |

#### OH_Udmf_DataProgressListener()

```
typedef void (*OH_Udmf_DataProgressListener)(OH_Udmf_ProgressInfo* progressInfo, OH_UdmfData* data)
```

**Description**

Defines the callback used to return the data retrieval progress information and data obtained.

A null pointer is returned if the progress is less than 100%. The data obtained is returned only when the progress reaches 100%.

**Since**: 15

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Udmf_ProgressInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmf-progressinfo)* progressInfo | Progress information obtained. |
| [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata)* data | Data obtained. |

#### OH_UdmfData_Create()

```
OH_UdmfData* OH_UdmfData_Create()
```

**Description**

Creates an [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance and a pointer to it. If this pointer is no longer required, use [OH_UdmfData_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#oh_udmfdata_destroy) to destroy it. Otherwise, memory leaks may occur.

**Since**: 12

**Returns**

| Type | Description |
| --- | --- |
| [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata)* | Returns a pointer to the [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance created if the operation is successful; returns **nullptr** otherwise. |

**See**

OH_UdmfData

#### OH_UdmfData_Destroy()

```
void OH_UdmfData_Destroy(OH_UdmfData* pThis)
```

**Description**

Destroys an [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata)* pThis | Pointer to the [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance. |

**See**

OH_UdmfData

#### OH_UdmfData_AddRecord()

```
int OH_UdmfData_AddRecord(OH_UdmfData* pThis, OH_UdmfRecord* record)
```

**Description**

Adds an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) to an [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata)* pThis | Pointer to the [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance. |
| [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord)* record | Pointer to the [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdmfData_HasType()

```
bool OH_UdmfData_HasType(OH_UdmfData* pThis, const char* type)
```

**Description**

Checks whether the specified type exists in an [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata)* pThis | Pointer to the [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance. |
| const char* type | Pointer to the type to check. |

**Returns**

| Type | Description |
| --- | --- |
| bool | Check result. The value **true** means the **OH_UdmfData** instance contains the specified type; the value **false** means the opposite. |

#### OH_UdmfData_GetTypes()

```
char** OH_UdmfData_GetTypes(OH_UdmfData* pThis, unsigned int* count)
```

**Description**

Obtains all data types in an [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata)* pThis | Pointer to the [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance. |
| unsigned int* count | Pointer to the number of data types obtained. |

**Returns**

| Type | Description |
| --- | --- |
| char** | Returns the data types obtained if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdmfData_GetRecords()

```
OH_UdmfRecord** OH_UdmfData_GetRecords(OH_UdmfData* pThis, unsigned int* count)
```

**Description**

Obtains all records contained in an [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata)* pThis | Pointer to the [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance. |
| unsigned int* count | Pointer to the number of records obtained. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord)** | Returns a pointer to the [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance created if the operation is successful; returns **nullptr** otherwise. |

#### UdmfData_Finalize()

```
typedef void (*UdmfData_Finalize)(void* context)
```

**Description**

Defines a callback function used to release the context. This callback is invoked when the **OH_UdmfRecordProvider** instance is destroyed.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| void* context | Pointer to the context to release. |

#### OH_UdmfRecordProvider_Create()

```
OH_UdmfRecordProvider* OH_UdmfRecordProvider_Create()
```

**Description**

Creates an [OH_UdmfRecordProvider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecordprovider) instance and a pointer to it. If this pointer is no longer required, use [OH_UdmfRecordProvider_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#oh_udmfrecordprovider_destroy) to destroy it. Otherwise, memory leaks may occur.

**Since**: 13

**Returns**

| Type | Description |
| --- | --- |
| [OH_UdmfRecordProvider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecordprovider)* | Returns a pointer to the [OH_UdmfRecordProvider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecordprovider) instance created if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdmfRecordProvider_Destroy()

```
int OH_UdmfRecordProvider_Destroy(OH_UdmfRecordProvider* provider)
```

**Description**

Destroys an [OH_UdmfRecordProvider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecordprovider) instance.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfRecordProvider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecordprovider)* provider | Pointer to the [OH_UdmfRecordProvider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecordprovider) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdmfRecordProvider_GetData()

```
typedef void* (*OH_UdmfRecordProvider_GetData)(void* context, const char* type)
```

**Description**

Defines a callback function used to obtain data by type. This callback will be invoked to return the data obtained from **OH_UdmfRecord**.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| void* context | Pointer to the context set by [OH_UdmfRecordProvider_SetData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#oh_udmfrecordprovider_setdata). |
| const char* type | Pointer to the type of the data to obtain. For details, see [udmf_meta.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-meta-h). |

**Returns**

| Type | Description |
| --- | --- |
| void* | Pointer to the data of the specified type obtained from the context. |

#### OH_UdmfRecordProvider_SetData()

```
int OH_UdmfRecordProvider_SetData(OH_UdmfRecordProvider* provider, void* context, const OH_UdmfRecordProvider_GetData callback, const UdmfData_Finalize finalize)
```

**Description**

Sets a callback for an **OH_UdmfRecordProvider** instance to provide data.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfRecordProvider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecordprovider)* provider | Pointer to the [OH_UdmfRecordProvider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecordprovider) instance. |
| void* context | Pointer to the context, which is passed as the first parameter to [OH_UdmfRecordProvider_GetData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#oh_udmfrecordprovider_getdata). |
| const [OH_UdmfRecordProvider_GetData](#oh_udmfrecordprovider_getdata) callback | Callback used to obtain data. For details, see [OH_UdmfRecordProvider_GetData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#oh_udmfrecordprovider_getdata). |
| const [UdmfData_Finalize](#udmfdata_finalize) finalize | Optional callback used to release the context data when the **OH_UdmfRecordProvider** instance is destroyed. If **nullptr** is passed, the release operation is not performed. You need to manage the lifecycle of the context data. For details, see [UdmfData_Finalize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#udmfdata_finalize). |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdmfRecord_Create()

```
OH_UdmfRecord* OH_UdmfRecord_Create()
```

**Description**

Creates an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance and a pointer to it. If this pointer is no longer required, use [OH_UdmfRecord_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#oh_udmfrecord_destroy) to destroy it. Otherwise, memory leaks may occur.

**Since**: 12

**Returns**

| Type | Description |
| --- | --- |
| [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord)* | Returns a pointer to the [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance created if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdmfRecord_Destroy()

```
void OH_UdmfRecord_Destroy(OH_UdmfRecord* pThis)
```

**Description**

Destroys an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord)* pThis | Pointer to the [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |

#### OH_UdmfRecord_AddGeneralEntry()

```
int OH_UdmfRecord_AddGeneralEntry(OH_UdmfRecord* pThis, const char* typeId, unsigned char* entry, unsigned int count)
```

**Description**

Adds customized general data to an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. This API cannot be used to add data of UDS types (such as PlainText, Link, and Pixelmap).

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord)* pThis | Pointer to the [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| const char* typeId | Pointer to the data type identifier, which is used to distinguish custom data types from system-defined types. It is recommended that the value start with 'ApplicationDefined'. |
| unsigned char* entry | Pointer to the customized data to add. |
| unsigned int count | Size of customized data to add. The data size cannot exceed 4 KB. Otherwise, the error code **UDMF_E_INVALID_PARAM** is returned. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdmfRecord_AddPlainText()

```
int OH_UdmfRecord_AddPlainText(OH_UdmfRecord* pThis, OH_UdsPlainText* plainText)
```

**Description**

Adds data of the [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) type to an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord)* pThis | Pointer to the [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext)* plainText | Pointer to the [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdmfRecord_AddHyperlink()

```
int OH_UdmfRecord_AddHyperlink(OH_UdmfRecord* pThis, OH_UdsHyperlink* hyperlink)
```

**Description**

Adds data of the [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink) type to an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord)* pThis | Pointer to the [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink)* hyperlink | Pointer to the [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdmfRecord_AddHtml()

```
int OH_UdmfRecord_AddHtml(OH_UdmfRecord* pThis, OH_UdsHtml* html)
```

**Description**

Adds data of the [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) type to an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord)* pThis | Pointer to the [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml)* html | Pointer to the [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdmfRecord_AddAppItem()

```
int OH_UdmfRecord_AddAppItem(OH_UdmfRecord* pThis, OH_UdsAppItem* appItem)
```

**Description**

Adds data of the [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) type to an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord)* pThis | Pointer to the [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem)* appItem | Pointer to the [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdmfRecord_AddFileUri()

```
int OH_UdmfRecord_AddFileUri(OH_UdmfRecord* pThis, OH_UdsFileUri* fileUri)
```

**Description**

Adds data of the [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) type to an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord)* pThis | Pointer to the [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri)* fileUri | Pointer to the [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdmfRecord_AddPixelMap()

```
int OH_UdmfRecord_AddPixelMap(OH_UdmfRecord* pThis, OH_UdsPixelMap* pixelMap)
```

**Description**

Adds data of the [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap) type to an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord)* pThis | Pointer to the [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap)* pixelMap | Pointer to the [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdmfRecord_AddArrayBuffer()

```
int OH_UdmfRecord_AddArrayBuffer(OH_UdmfRecord* record, const char* type, OH_UdsArrayBuffer* buffer)
```

**Description**

Adds data of the [OH_UdsArrayBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsarraybuffer) type to an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord)* record | Pointer to the [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| const char* type | Pointer to the ArrayBuffer type ID, which must be unique. |
| [OH_UdsArrayBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsarraybuffer)* buffer | Pointer to the [OH_UdsArrayBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsarraybuffer) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdmfRecord_AddContentForm()

```
int OH_UdmfRecord_AddContentForm(OH_UdmfRecord* pThis, OH_UdsContentForm* contentForm)
```

**Description**

Adds data of the [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) type to an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance.

**Since**: 14

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord)* pThis | Pointer to the [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform)* contentForm | Pointer to the [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdmfRecord_GetTypes()

```
char** OH_UdmfRecord_GetTypes(OH_UdmfRecord* pThis, unsigned int* count)
```

**Description**

Obtains all data types in an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord)* pThis | Pointer to the [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| unsigned int* count | Pointer to the number of data types obtained. |

**Returns**

| Type | Description |
| --- | --- |
| char** | Returns a list of data types obtained if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdmfRecord_GetGeneralEntry()

```
int OH_UdmfRecord_GetGeneralEntry(OH_UdmfRecord* pThis, const char* typeId, unsigned char** entry, unsigned int* count)
```

**Description**

Obtains the data of the specified type in an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord)* pThis | Pointer to the [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| const char* typeId | Pointer to the data type ID. |
| unsigned char** entry | Double pointer to the data obtained. |
| unsigned int* count | Pointer to the length of the data obtained. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. Returns **UDMF_ERR** if an internal data error occurs. The possible cause may be the service error or insufficient memory. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdmfRecord_GetPlainText()

```
int OH_UdmfRecord_GetPlainText(OH_UdmfRecord* pThis, OH_UdsPlainText* plainText)
```

**Description**

Obtains [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) data from an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord)* pThis | Pointer to the [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext)* plainText | Pointer to the [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. Returns **UDMF_ERR** if an internal data error occurs. The possible cause may be the service error or insufficient memory. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdmfRecord_GetHyperlink()

```
int OH_UdmfRecord_GetHyperlink(OH_UdmfRecord* pThis, OH_UdsHyperlink* hyperlink)
```

**Description**

Obtains [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink) data from an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord)* pThis | Pointer to the [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink)* hyperlink | Pointer to the [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. Returns **UDMF_ERR** if an internal data error occurs. The possible cause may be the service error or insufficient memory. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdmfRecord_GetHtml()

```
int OH_UdmfRecord_GetHtml(OH_UdmfRecord* pThis, OH_UdsHtml* html)
```

**Description**

Obtains [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) data from an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord)* pThis | Pointer to the [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml)* html | Pointer to the [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. Returns **UDMF_ERR** if an internal data error occurs. The possible cause may be the service error or insufficient memory. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdmfRecord_GetAppItem()

```
int OH_UdmfRecord_GetAppItem(OH_UdmfRecord* pThis, OH_UdsAppItem* appItem)
```

**Description**

Obtains [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) data from an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord)* pThis | Pointer to the [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem)* appItem | Pointer to the [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. Returns **UDMF_ERR** if an internal data error occurs. The possible cause may be the service error or insufficient memory. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdmfRecord_SetProvider()

```
int OH_UdmfRecord_SetProvider(OH_UdmfRecord* pThis, const char* const* types, unsigned int count, OH_UdmfRecordProvider* provider)
```

**Description**

Sets the [OH_UdmfRecordProvider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecordprovider) in an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord)* pThis | Pointer to the [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| const char* const* types | Pointer to the data types to be provided. |
| unsigned int count | Number of the data types. |
| [OH_UdmfRecordProvider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecordprovider)* provider | Pointer to the [OH_UdmfRecordProvider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecordprovider) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdmfRecord_GetFileUri()

```
int OH_UdmfRecord_GetFileUri(OH_UdmfRecord* pThis, OH_UdsFileUri* fileUri)
```

**Description**

Obtains [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) data from an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord)* pThis | Pointer to the [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri)* fileUri | Pointer to the [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdmfRecord_GetPixelMap()

```
int OH_UdmfRecord_GetPixelMap(OH_UdmfRecord* pThis, OH_UdsPixelMap* pixelMap)
```

**Description**

Obtains [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap) data from an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord)* pThis | Pointer to the [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap)* pixelMap | Pointer to the [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdmfRecord_GetArrayBuffer()

```
int OH_UdmfRecord_GetArrayBuffer(OH_UdmfRecord* record, const char* type, OH_UdsArrayBuffer* buffer)
```

**Description**

Obtains [OH_UdsArrayBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsarraybuffer) data from an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord)* record | Pointer to the [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| const char* type | Pointer to the data type ID of the ArrayBuffer data to obtain. |
| [OH_UdsArrayBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsarraybuffer)* buffer | Pointer to the [OH_UdsArrayBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsarraybuffer) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdmfRecord_GetContentForm()

```
int OH_UdmfRecord_GetContentForm(OH_UdmfRecord* pThis, OH_UdsContentForm* contentForm)
```

**Description**

Obtains [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) data from an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance.

**Since**: 14

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord)* pThis | Pointer to the [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance. |
| [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform)* contentForm | Pointer to the [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdmfData_GetPrimaryPlainText()

```
int OH_UdmfData_GetPrimaryPlainText(OH_UdmfData* data, OH_UdsPlainText* plainText)
```

**Description**

Obtains the first [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) data from an [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata)* data | Pointer to the [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance. |
| [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext)* plainText | Pointer to the [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdmfData_GetPrimaryHtml()

```
int OH_UdmfData_GetPrimaryHtml(OH_UdmfData* data, OH_UdsHtml* html)
```

**Description**

Obtains the first [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) data from an [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata)* data | Pointer to the [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance. |
| [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml)* html | Pointer to the [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdmfData_GetRecordCount()

```
int OH_UdmfData_GetRecordCount(OH_UdmfData* data)
```

**Description**

Obtains the number of data records contained in an [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata)* data | Pointer to the [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Number of the data records in an [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance obtained. |

#### OH_UdmfData_GetRecord()

```
OH_UdmfRecord* OH_UdmfData_GetRecord(OH_UdmfData* data, unsigned int index)
```

**Description**

Obtains the specified data record from an [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata)* data | Pointer to the [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance. |
| unsigned int index | Index of the [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance to be obtained in [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata). The value range is [0, **recordCount-1**], where **0** indicates the index of the first data record, and **recordCount-1** indicates the index of the last data record. The value of **recordCount** can be obtained by calling [OH_UdmfData_GetRecordCount](#oh_udmfdata_getrecordcount). If the index is out of the valid range, **nullptr** is returned. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord)* | Returns a pointer to the [OH_UdmfRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfrecord) instance created if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdmfData_IsLocal()

```
bool OH_UdmfData_IsLocal(OH_UdmfData* data)
```

**Description**

Checks whether an [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance is from the local device.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata)* data | Pointer to the [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance. |

**Returns**

| Type | Description |
| --- | --- |
| bool | Check result. The value **true** means the data is from the local device; the value **false** means the opposite. |

#### OH_UdmfProperty_Create()

```
OH_UdmfProperty* OH_UdmfProperty_Create(OH_UdmfData* unifiedData)
```

**Description**

Creates an [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) instance and a pointer to it. If this pointer is no longer required, use [OH_UdmfProperty_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#oh_udmfproperty_destroy) to destroy it. Otherwise, memory leaks may occur.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata)* unifiedData | Pointer to the [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty)* | Returns a pointer to the [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) instance created if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdmfProperty_Destroy()

```
void OH_UdmfProperty_Destroy(OH_UdmfProperty* pThis)
```

**Description**

Destroys an [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty)* pThis | Pointer to the [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) instance. |

#### OH_UdmfProperty_GetTag()

```
const char* OH_UdmfProperty_GetTag(OH_UdmfProperty* pThis)
```

**Description**

Obtains the custom tag value from an [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty)* pThis | Pointer to the [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) instance. |

**Returns**

| Type | Description |
| --- | --- |
| const char* | Returns a pointer to the custom tag value obtained if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdmfProperty_GetTimestamp()

```
int64_t OH_UdmfProperty_GetTimestamp(OH_UdmfProperty* pThis)
```

**Description**

Obtains the timestamp from an [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty)* pThis | Pointer to the [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int64_t | Timestamp obtained. |

#### OH_UdmfProperty_GetShareOption()

```
Udmf_ShareOption OH_UdmfProperty_GetShareOption(OH_UdmfProperty* pThis)
```

**Description**

Obtains the share option from an [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty)* pThis | Pointer to the [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) instance. |

**Returns**

| Type | Description |
| --- | --- |
| [Udmf_ShareOption](#udmf_shareoption) | Share option in the [Udmf_ShareOption](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#udmf_shareoption) instance obtained. |

#### OH_UdmfProperty_GetExtrasIntParam()

```
int OH_UdmfProperty_GetExtrasIntParam(OH_UdmfProperty* pThis, const char* key, int defaultValue)
```

**Description**

Obtains the customized extra integer parameter from an [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty)* pThis | Pointer to the [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) instance. |
| const char* key | Pointer to the key of the parameter to set. |
| int defaultValue | Default value to be returned if the parameter fails to be obtained. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns the integer value obtained if the operation is successful; returns **defaultValue** if the operation fails. |

#### OH_UdmfProperty_GetExtrasStringParam()

```
const char* OH_UdmfProperty_GetExtrasStringParam(OH_UdmfProperty* pThis, const char* key)
```

**Description**

Obtains the customized extra string parameter from an [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty)* pThis | Pointer to the [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) instance. |
| const char* key | Pointer to the key of the parameter to set. |

**Returns**

| Type | Description |
| --- | --- |
| const char* | Returns a pointer to the string value obtained if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdmfProperty_SetTag()

```
int OH_UdmfProperty_SetTag(OH_UdmfProperty* pThis, const char* tag)
```

**Description**

Sets the tag value for an [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty)* pThis | Pointer to the [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) instance. |
| const char* tag | Pointer to the tag value to set. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdmfProperty_SetShareOption()

```
int OH_UdmfProperty_SetShareOption(OH_UdmfProperty* pThis, Udmf_ShareOption option)
```

**Description**

Sets the [Udmf_ShareOption](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#udmf_shareoption) for an [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty)* pThis | Pointer to the [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) instance. |
| [Udmf_ShareOption](#udmf_shareoption) option | Pointer to the [Udmf_ShareOption](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#udmf_shareoption) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdmfProperty_SetExtrasIntParam()

```
int OH_UdmfProperty_SetExtrasIntParam(OH_UdmfProperty* pThis, const char* key, int param)
```

**Description**

Sets the extra integer parameter for an [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty)* pThis | Pointer to the [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) instance. |
| const char* key | Pointer to the key of the parameter to set. |
| int param | Parameter value to set. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdmfProperty_SetExtrasStringParam()

```
int OH_UdmfProperty_SetExtrasStringParam(OH_UdmfProperty* pThis, const char* key, const char* param)
```

**Description**

Sets the extra string parameter for an [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty)* pThis | Pointer to the [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) instance. |
| const char* key | Pointer to the key of the parameter to set. |
| const char* param | Parameter value to set. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdmfOptions_Create()

```
OH_UdmfOptions* OH_UdmfOptions_Create()
```

**Description**

Creates an [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions) instance. If this pointer is no longer required, use [OH_UdmfOptions_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#oh_udmfoptions_destroy) to destroy it. Otherwise, memory leaks may occur.

**Since**: 20

**Returns**

| Type | Description |
| --- | --- |
| [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions)* | Returns a pointer to the [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions) instance created if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdmfOptions_Destroy()

```
void OH_UdmfOptions_Destroy(OH_UdmfOptions* pThis)
```

**Description**

Destroys an [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions) instance.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions)* pThis | Pointer to the [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions) instance. |

#### OH_UdmfOptions_GetKey()

```
const char* OH_UdmfOptions_GetKey(OH_UdmfOptions* pThis)
```

**Description**

Obtains the key (unique identifier) from an [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions) instance.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions)* pThis | Pointer to the [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions) instance. |

**Returns**

| Type | Description |
| --- | --- |
| const char* | Returns a pointer to the unique identifier obtained if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdmfOptions_SetKey()

```
int OH_UdmfOptions_SetKey(OH_UdmfOptions* pThis, const char* key)
```

**Description**

Sets the key (unique identifier) in an [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions) instance.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions)* pThis | Pointer to the [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions) instance. |
| const char* key | Pointer to the value of the unique identifier of the data. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdmfOptions_GetIntention()

```
Udmf_Intention OH_UdmfOptions_GetIntention(OH_UdmfOptions* pThis)
```

**Description**

Obtains the data channel information from an [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions) instance.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions)* pThis | Pointer to the [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions) instance. |

**Returns**

| Type | Description |
| --- | --- |
| [Udmf_Intention](#udmf_intention) | Returns the value of [Udmf_Intent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#udmf_intention). |

#### OH_UdmfOptions_SetIntention()

```
int OH_UdmfOptions_SetIntention(OH_UdmfOptions* pThis, Udmf_Intention intention)
```

**Description**

Sets the data channel content parameter in an [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions) instance.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions)* pThis | Pointer to the [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions) instance. |
| [Udmf_Intention](#udmf_intention) intention | Data channel type. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdmfOptions_Reset()

```
int OH_UdmfOptions_Reset(OH_UdmfOptions* pThis)
```

**Description**

Resets an [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions) instance to empty.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions)* pThis | Pointer to the [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_Udmf_GetUnifiedData()

```
int OH_Udmf_GetUnifiedData(const char* key, Udmf_Intention intention, OH_UdmfData* unifiedData)
```

**Description**

Obtains an [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance from the UDMF database.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| const char* key | Pointer to the unique identifier of the data in the database. |
| [Udmf_Intention](#udmf_intention) intention | Data channel type [Udmf_Intent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#udmf_intention). |
| [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata)* unifiedData | Pointer to the [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance obtained. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. Returns **UDMF_ERR** if an internal data error occurs. The possible cause may be the service error or insufficient memory. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_Udmf_GetUnifiedDataByOptions()

```
int OH_Udmf_GetUnifiedDataByOptions(OH_UdmfOptions* options, OH_UdmfData** dataArray, unsigned int* dataSize)
```

**Description**

Obtains an [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance from the UDMF database by data channel type.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions)* options | Pointer to the [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions) instance. |
| [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata)** dataArray | Double pointer to the [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance. You should use the [OH_UDMF_GetDataElementAt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#oh_udmf_getdataelementat) function to access each element by subscript. This double pointer should be released by using the [OH_Udmf_DestroyDataArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#oh_udmf_destroydataarray) function. |
| unsigned int* dataSize | Pointer to the data size obtained. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. Returns **UDMF_ERR** if an internal data error occurs. The possible cause may be the service error or insufficient memory. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_Udmf_SetUnifiedData()

```
int OH_Udmf_SetUnifiedData(Udmf_Intention intention, OH_UdmfData* unifiedData, char* key, unsigned int keyLen)
```

**Description**

Writes a unified data object [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) to the UDMF database by specifying the data channel type.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [Udmf_Intention](#udmf_intention) intention | Data channel type [Udmf_Intent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#udmf_intention). |
| [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata)* unifiedData | Pointer to the [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance. |
| char* key | Pointer to the key that uniquely identifies the data in the database. |
| unsigned int keyLen | Length of the key. The memory size must be greater than or equal to 512 bytes. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. Returns **UDMF_ERR** if an internal data error occurs. The possible cause may be the service error or insufficient memory. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_Udmf_SetUnifiedDataByOptions()

```
int OH_Udmf_SetUnifiedDataByOptions(OH_UdmfOptions* options, OH_UdmfData *unifiedData, char *key, unsigned int keyLen)
```

**Description**

Writes a unified data object [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) to the UDMF database by specifying the data operation options.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions)* options | Pointer to the [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions) instance. |
| [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata)* unifiedData | Pointer to the [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance of the unified data object. |
| char* key | Pointer to the unique identifier of the data after the data is successfully set to the database. The memory size is not less than [UDMF_KEY_BUFFER_LEN](#macros). |
| unsigned int keyLen | Length of the key. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. Returns **UDMF_ERR** if an internal data error occurs. The possible cause may be the service error or insufficient memory. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_Udmf_UpdateUnifiedData()

```
int OH_Udmf_UpdateUnifiedData(OH_UdmfOptions* options, OH_UdmfData* unifiedData)
```

**Description**

Updates an [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance in the UDMF database.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions)* options | Pointer to the [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions) instance. |
| [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata)* unifiedData | Pointer to the [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. Returns **UDMF_ERR** if an internal data error occurs. The possible cause may be the service error or insufficient memory. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_Udmf_DeleteUnifiedData()

```
int OH_Udmf_DeleteUnifiedData(OH_UdmfOptions* options, OH_UdmfData** dataArray, unsigned int* dataSize)
```

**Description**

Deletes an [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance from the UDMF database.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions)* options | Pointer to the [OH_UdmfOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfoptions) instance. |
| [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata)** dataArray | Double pointer to the [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance. You should use the [OH_UDMF_GetDataElementAt](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#oh_udmf_getdataelementat) function to access each element by subscript. This double pointer should be released by using the [OH_Udmf_DestroyDataArray](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#oh_udmf_destroydataarray) function. |
| unsigned int* dataSize | Pointer to the data size obtained. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. Returns **UDMF_ERR** if an internal data error occurs. The possible cause may be the service error or insufficient memory. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_Udmf_DestroyDataArray()

```
void OH_Udmf_DestroyDataArray(OH_UdmfData** dataArray, unsigned int dataSize)
```

**Description**

Destroys the memory of the data array.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata)** dataArray | Double pointer to the [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance. |
| unsigned int dataSize | Data size. |

**See**

OH_UdmfData

#### OH_UdmfProgressInfo_GetProgress()

```
int OH_UdmfProgressInfo_GetProgress(OH_Udmf_ProgressInfo* progressInfo)
```

**Description**

Obtains the progress (in percentage) from an [OH_Udmf_ProgressInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmf-progressinfo) instance.

**Since**: 15

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Udmf_ProgressInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmf-progressinfo)* progressInfo | Pointer to the [OH_Udmf_ProgressInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmf-progressinfo) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Progress obtained, in percentage. |

#### OH_UdmfProgressInfo_GetStatus()

```
int OH_UdmfProgressInfo_GetStatus(OH_Udmf_ProgressInfo* progressInfo)
```

**Description**

Obtains the status information from an [OH_Udmf_ProgressInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmf-progressinfo) instance.

**Since**: 15

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Udmf_ProgressInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmf-progressinfo)* progressInfo | Pointer to the [OH_Udmf_ProgressInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmf-progressinfo) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Status information obtained. |

#### OH_UdmfGetDataParams_Create()

```
OH_UdmfGetDataParams* OH_UdmfGetDataParams_Create()
```

**Description**

Creates an [OH_UdmfGetDataParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfgetdataparams) instance and a pointer to it.

If this pointer is no longer required, use [OH_UdmfGetDataParams_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#oh_udmfgetdataparams_destroy) to destroy it. Otherwise, memory leaks may occur.

**Since**: 15

**Returns**

| Type | Description |
| --- | --- |
| [OH_UdmfGetDataParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfgetdataparams)* | Pointer to the [OH_UdmfGetDataParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfgetdataparams) instance object if the operation is successful; **nullptr** otherwise. |

#### OH_UdmfGetDataParams_Destroy()

```
void OH_UdmfGetDataParams_Destroy(OH_UdmfGetDataParams* pThis)
```

**Description**

Destroys an [OH_UdmfGetDataParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfgetdataparams) instance.

**Since**: 15

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfGetDataParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfgetdataparams)* pThis | Pointer to the [OH_UdmfGetDataParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfgetdataparams) instance. |

#### OH_UdmfGetDataParams_SetDestUri()

```
void OH_UdmfGetDataParams_SetDestUri(OH_UdmfGetDataParams* params, const char* destUri)
```

**Description**

Sets the destination directory in an [OH_UdmfGetDataParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfgetdataparams) instance.

If the destination directory is set, data of the file type will be copied to the specified directory. The file type data obtained in the callback will be replaced with the URI of the destination directory.

If the destination directory is not specified, the file will not be copied. The file type data obtained in the callback is the URI of the source directory.

If the application involves complex file processing or files need to be copied to multiple directories, you are advised to leave this parameter unspecified and let the application handle the file copy.

**Since**: 15

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfGetDataParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfgetdataparams)* params | Pointer to the [OH_UdmfGetDataParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfgetdataparams) instance. |
| const char* destUri | Destination directory to set. |

#### OH_UdmfGetDataParams_SetFileConflictOptions()

```
void OH_UdmfGetDataParams_SetFileConflictOptions(OH_UdmfGetDataParams* params, const Udmf_FileConflictOptions options)
```

**Description**

Sets the policy for resolving file conflicts in an [OH_UdmfGetDataParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfgetdataparams) instance.

**Since**: 15

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfGetDataParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfgetdataparams)* params | Pointer to the [OH_UdmfGetDataParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfgetdataparams) instance. |
| const [Udmf_FileConflictOptions](#udmf_fileconflictoptions) options | Policy to set. |

#### OH_UdmfGetDataParams_SetProgressIndicator()

```
void OH_UdmfGetDataParams_SetProgressIndicator(OH_UdmfGetDataParams* params, const Udmf_ProgressIndicator progressIndicator)
```

**Description**

Sets the progress indicator in an [OH_UdmfGetDataParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfgetdataparams) instance.

**Since**: 15

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfGetDataParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfgetdataparams)* params | Pointer to the [OH_UdmfGetDataParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfgetdataparams) instance. |
| const [Udmf_ProgressIndicator](#udmf_progressindicator) progressIndicator | Whether to use the default progress indicator. |

#### OH_UdmfGetDataParams_SetDataProgressListener()

```
void OH_UdmfGetDataParams_SetDataProgressListener(OH_UdmfGetDataParams* params, const OH_Udmf_DataProgressListener dataProgressListener)
```

**Description**

Sets the callback used to return the progress obtained in an [OH_UdmfGetDataParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfgetdataparams) instance.

**Since**: 15

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfGetDataParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfgetdataparams)* params | Pointer to the [OH_UdmfGetDataParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfgetdataparams) instance. |
| const [OH_Udmf_DataProgressListener](#oh_udmf_dataprogresslistener) dataProgressListener | Callback to set. |

#### OH_UDMF_GetDataElementAt()

```
OH_UdmfData* OH_UDMF_GetDataElementAt(OH_UdmfData** dataArray, unsigned int index)
```

**Description**

Obtains the unified data object with the specified index from an [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) array.

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata)** dataArray | Double pointer to the [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) array. Only the arrays obtained from the [OH_Udmf_GetUnifiedDataByOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#oh_udmf_getunifieddatabyoptions) and [OH_Udmf_DeleteUnifiedData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-h#oh_udmf_deleteunifieddata) APIs are accepted. |
| unsigned int index | Index of the unified data object to be obtained. Ensure that the value does not exceed the array range. Otherwise, out-of-bounds array occurs. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata)* | Returns a pointer to the [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) instance if the execution is successful; returns null if the input array is empty. |

#### OH_UdmfProperty_SetAuthPermission()

```
int OH_UdmfProperty_SetAuthPermission(OH_UdmfProperty* pThis, uint32_t authPolicy)
```

**Description**

Sets permissions in [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty), which take effect on [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata).

**Since:** 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty)* pThis | Pointer to the [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) instance. Note: This authorization policy takes effect only in drag scenarios. |
| uint32_t authPolicy | URI authorization policy in drag scenarios. The default value is **READ+WRITE+PERSIST**, which takes effect only for a single piece of data and has a low priority. For details about the policy, see [Udmf_AuthPermission](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-uds-h#udmf_authpermission). |

**Return**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |
