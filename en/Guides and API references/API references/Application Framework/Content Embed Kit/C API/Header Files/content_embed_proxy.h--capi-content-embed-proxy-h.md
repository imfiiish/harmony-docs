---
title: "content_embed_proxy.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-proxy-h
fileName: capi-content-embed-proxy-h
lang: en
section: "Guides and API references > API references > Application Framework > Content Embed Kit > C API > Header Files"
updated: "2026-12-02 11:57:09"
---
# content_embed_proxy.h

#### Overview

Provides the client application with the API for querying the OE Extension information registered by the server application, the data structures for interacting with the server OE Extension object, and the related operation APIs.

**File to include:** <ContentEmbedKit/content_embed/content_embed_proxy.h>

**Library**: libcontent_embed_ndk.so

**System capability**: SystemCapability.ContentEmbed.ObjectEditor

**Since**: 24

**Related module**: [ContentEmbed](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [ContentEmbed_Info](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-info) | ContentEmbed_Info | Declares the ContentEmbed_Info struct type, which contains the [ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) collection information that can be obtained by the client. |
| [ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) | ContentEmbed_Format | Declares the ContentEmbed_Format struct type, which contains the OEID, display name, description, icon, and file extension name registered by the OE Extension of the server application. |
| [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) | ContentEmbed_ExtensionProxy | Declares the ContentEmbed_ExtensionProxy struct type, which points to the program object that encapsulates document embedding and editing of an OE document on the client (referred to as the client OE object). |
| [ContentEmbed_Document](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-document) | ContentEmbed_Document | Defines the structure type of an OE document. Encapsulates the metadata, content, and storage structure of an embedded document. |
| [ContentEmbed_Capability](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-capability) | ContentEmbed_Capability | Declares the ContentEmbed_Capability struct type. |

#### Macros

| Name | Description |
| --- | --- |
| MAX_NAME_LENGTH (1 * 1024) | Defines the maximum character limit of the name field in [ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format). **Since:** 24 |
| MAX_DESCRIPTION_LENGTH (1 * 1024) | Defines the maximum character limit of the description field in [ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format). **Since:** 24 |

#### Functions

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [ContentEmbed_ErrorCode OH_ContentEmbed_CreateContentEmbedInfo(ContentEmbed_Info **info)](#oh_contentembed_createcontentembedinfo) | - | Creates a [ContentEmbed_Info](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-info) instance. You can destroy the instance using [OH_ContentEmbed_DestroyContentEmbedInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-proxy-h#oh_contentembed_destroycontentembedinfo) to avoid memory leak. |
| [ContentEmbed_ErrorCode OH_ContentEmbed_DestroyContentEmbedInfo(ContentEmbed_Info *info)](#oh_contentembed_destroycontentembedinfo) | - | Destroys a [ContentEmbed_Info](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-info) instance. |
| [ContentEmbed_ErrorCode OH_ContentEmbed_GetContentEmbedInfo(const char *locale, ContentEmbed_Info *info)](#oh_contentembed_getcontentembedinfo) | - | Obtains a [ContentEmbed_Info](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-info) instance based on the locale. |
| [ContentEmbed_ErrorCode OH_ContentEmbed_GetFormatCountFromInfo(const ContentEmbed_Info *info, uint32_t *count)](#oh_contentembed_getformatcountfrominfo) | - | Obtains the number of [ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) instances in a [ContentEmbed_Info](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-info) instance. |
| [ContentEmbed_ErrorCode OH_ContentEmbed_GetFormatFromInfo(const ContentEmbed_Info *info, uint32_t index, ContentEmbed_Format **format)](#oh_contentembed_getformatfrominfo) | - | Obtains the [ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) instance at the index position from a [ContentEmbed_Info](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-info) instance. |
| [ContentEmbed_ErrorCode OH_ContentEmbed_CreateContentEmbedFormat(ContentEmbed_Format **format)](#oh_contentembed_createcontentembedformat) | - | Creates a [ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) instance. You can destroy the instance using [OH_ContentEmbed_DestroyContentEmbedFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-proxy-h#oh_contentembed_destroycontentembedformat) to avoid memory leak. |
| [ContentEmbed_ErrorCode OH_ContentEmbed_DestroyContentEmbedFormat(ContentEmbed_Format *format)](#oh_contentembed_destroycontentembedformat) | - | Destroys a [ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) instance. |
| [ContentEmbed_ErrorCode OH_ContentEmbed_GetContentEmbedFormatByOEidAndLocale(const char *oeid, const char *locale, ContentEmbed_Format *format)](#oh_contentembed_getcontentembedformatbyoeidandlocale) | - | Obtains a [ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) instance based on the OEID and locale. |
| [ContentEmbed_ErrorCode OH_ContentEmbed_GetOEidFromFormat(const ContentEmbed_Format *format, char *oeid)](#oh_contentembed_getoeidfromformat) | - | Obtains the OEID of a [ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) instance. |
| [ContentEmbed_ErrorCode OH_ContentEmbed_GetNameAndDescriptionFromFormat(const ContentEmbed_Format *format, char *name, char *description)](#oh_contentembed_getnameanddescriptionfromformat) | - | Obtains the localized display name and description from a [ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) instance. |
| [ContentEmbed_ErrorCode OH_ContentEmbed_GetIconFromFormat(const ContentEmbed_Format *format, OH_PixelmapNative **icon)](#oh_contentembed_geticonfromformat) | - | Obtains the icon of a [ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) instance. |
| [char** OH_ContentEmbed_GetFileNameExtensionsFromFormat(const ContentEmbed_Format *format, unsigned int *count)](#oh_contentembed_getfilenameextensionsfromformat) | - | Obtains the file name extensions of a [ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) instance. |
| [ContentEmbed_ErrorCode OH_ContentEmbed_CreateExtensionProxy(ContentEmbed_Document *document, ContentEmbed_ExtensionProxy **proxy, void *contextPtr)](#oh_contentembed_createextensionproxy) | - | Creates a [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) instance. You can destroy the instance using [OH_ContentEmbed_DestroyExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-proxy-h#oh_contentembed_destroyextensionproxy) to avoid memory leak. |
| [ContentEmbed_ErrorCode OH_ContentEmbed_DestroyExtensionProxy(ContentEmbed_ExtensionProxy *proxy)](#oh_contentembed_destroyextensionproxy) | - | Destroys a [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) instance. |
| [typedef void (*OH_ContentEmbed_ClientCallbackOnUpdateFunc)(ContentEmbed_ExtensionProxy *proxy)](#oh_contentembed_clientcallbackonupdatefunc) | OH_ContentEmbed_ClientCallbackOnUpdateFunc | This callback function is triggered to notify the client when the OE document is updated. You need to implement this function and register it with the client OE object through [OH_ContentEmbed_Proxy_RegisterOnUpdateFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-proxy-h#oh_contentembed_proxy_registeronupdatefunc). |
| [typedef void (*OH_ContentEmbed_ClientCallbackOnErrorFunc)(ContentEmbed_ExtensionProxy *proxy, ContentEmbed_ErrorCode error)](#oh_contentembed_clientcallbackonerrorfunc) | OH_ContentEmbed_ClientCallbackOnErrorFunc | This callback function is triggered to notify the client when an error occurs in the OE document. You need to implement this function and register it with the client OE object through [OH_ContentEmbed_Proxy_RegisterOnErrorFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-proxy-h#oh_contentembed_proxy_registeronerrorfunc). |
| [typedef void (*OH_ContentEmbed_ClientCallbackOnEditingFinishedFunc)(ContentEmbed_ExtensionProxy *proxy, bool dataModified)](#oh_contentembed_clientcallbackoneditingfinishedfunc) | OH_ContentEmbed_ClientCallbackOnEditingFinishedFunc | This callback function is triggered to notify the client when editing of the OE document is finished. You need to implement this function and register it with the client OE object through [OH_ContentEmbed_Proxy_RegisterOnEditingFinishedFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-proxy-h#oh_contentembed_proxy_registeroneditingfinishedfunc). |
| [typedef void (*OH_ContentEmbed_ClientCallbackOnExtensionStoppedFunc)(ContentEmbed_ExtensionProxy *proxy)](#oh_contentembed_clientcallbackonextensionstoppedfunc) | OH_ContentEmbed_ClientCallbackOnExtensionStoppedFunc | This callback function is triggered when the OE Extension stops. You need to implement this function and register it with the client OE object through [OH_ContentEmbed_Proxy_RegisterOnExtensionStoppedFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-proxy-h#oh_contentembed_proxy_registeronextensionstoppedfunc). |
| [ContentEmbed_ErrorCode OH_ContentEmbed_Proxy_RegisterOnUpdateFunc(ContentEmbed_ExtensionProxy *proxy, OH_ContentEmbed_ClientCallbackOnUpdateFunc onUpdateFunc)](#oh_contentembed_proxy_registeronupdatefunc) | - | Registers a callback function for OE document updates with the client OE object. |
| [ContentEmbed_ErrorCode OH_ContentEmbed_Proxy_RegisterOnErrorFunc(ContentEmbed_ExtensionProxy *proxy, OH_ContentEmbed_ClientCallbackOnErrorFunc onErrorFunc)](#oh_contentembed_proxy_registeronerrorfunc) | - | Registers a callback function for OE document errors with the client OE object. |
| [ContentEmbed_ErrorCode OH_ContentEmbed_Proxy_RegisterOnEditingFinishedFunc(ContentEmbed_ExtensionProxy *proxy, OH_ContentEmbed_ClientCallbackOnEditingFinishedFunc onEditingFinishedFunc)](#oh_contentembed_proxy_registeroneditingfinishedfunc) | - | Registers a callback function for OE document editing completion with the client OE object. |
| [ContentEmbed_ErrorCode OH_ContentEmbed_Proxy_RegisterOnExtensionStoppedFunc(ContentEmbed_ExtensionProxy *proxy, OH_ContentEmbed_ClientCallbackOnExtensionStoppedFunc onExtensionStoppedFunc)](#oh_contentembed_proxy_registeronextensionstoppedfunc) | - | Registers a callback function to be triggered when the OE Extension stops with the client OE object. |
| [ContentEmbed_ErrorCode OH_ContentEmbed_Proxy_StartWork(ContentEmbed_ExtensionProxy *proxy)](#oh_contentembed_proxy_startwork) | - | Connects to the server OE Extension and establishes a communication channel with it. |
| [ContentEmbed_ErrorCode OH_ContentEmbed_Proxy_StopWork(ContentEmbed_ExtensionProxy *proxy)](#oh_contentembed_proxy_stopwork) | - | Disconnects from the communication channel with the OE Extension. |
| [ContentEmbed_ErrorCode OH_ContentEmbed_Proxy_GetSnapshot(ContentEmbed_ExtensionProxy *proxy, OH_PixelmapNative **snapshot)](#oh_contentembed_proxy_getsnapshot) | - | Obtains the current OE document snapshot from the client OE object for preview or thumbnail display. |
| [ContentEmbed_ErrorCode OH_ContentEmbed_Proxy_DoEdit(ContentEmbed_ExtensionProxy *proxy)](#oh_contentembed_proxy_doedit) | - | Requests the OE Extension instance to enter editing mode by the client OE object. |
| [ContentEmbed_ErrorCode OH_ContentEmbed_Proxy_GetEditStatus(ContentEmbed_ExtensionProxy *proxy, bool *isEditing, bool *isModified)](#oh_contentembed_proxy_geteditstatus) | - | Queries the current editing status and modification status of the OE document from the server OE Extension instance. |
| [ContentEmbed_ErrorCode OH_ContentEmbed_Proxy_GetCapability(ContentEmbed_ExtensionProxy *proxy, uint32_t *bitmask)](#oh_contentembed_proxy_getcapability) | - | Obtains the capabilities of the server OE Extension instance, returned as a bitmask. For details, see [ContentEmbed_CapabilityCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-common-h#contentembed_capabilitycode). |
| [ContentEmbed_ErrorCode OH_ContentEmbed_Proxy_GetDocument(ContentEmbed_ExtensionProxy *proxy, ContentEmbed_Document **ceDocument)](#oh_contentembed_proxy_getdocument) | - | Obtains the OE document object associated with the client OE object from the client OE object. The OE document object is created through [OH_ContentEmbed_CreateDocumentByOEid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-document-h#oh_contentembed_createdocumentbyoeid), [OH_ContentEmbed_CreateDocumentByFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-document-h#oh_contentembed_createdocumentbyfile), or [OH_ContentEmbed_LoadDocumentFromFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-document-h#oh_contentembed_loaddocumentfromfile). When the OE document is no longer needed, call [OH_ContentEmbed_DestroyDocument](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-document-h#oh_contentembed_destroydocument) to destroy it. |

#### Function Description

#### OH_ContentEmbed_CreateContentEmbedInfo()

```
ContentEmbed_ErrorCode OH_ContentEmbed_CreateContentEmbedInfo(ContentEmbed_Info **info)
```

**Description**

Creates a [ContentEmbed_Info](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-info) instance.

You can destroy the instance using [OH_ContentEmbed_DestroyContentEmbedInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-proxy-h#oh_contentembed_destroycontentembedinfo) to avoid memory leak.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [ContentEmbed_Info](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-info) **info | Output parameter. Pointer to the newly created [ContentEmbed_Info](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-info) object. |

**Return**

| Type | Description |
| --- | --- |
| [ContentEmbed_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-common-h#contentembed_errorcode) | Result code: CE_ERR_OK: the operation is successful. CE_ERR_PARAM_INVALID: the parameter check failed. CE_ERR_NULL_POINTER: a null pointer is returned. CE_ERR_DEVICE_NOT_SUPPORTED: the device is not supported. |

#### OH_ContentEmbed_DestroyContentEmbedInfo()

```
ContentEmbed_ErrorCode OH_ContentEmbed_DestroyContentEmbedInfo(ContentEmbed_Info *info)
```

**Description**

Destroys a [ContentEmbed_Info](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-info) instance.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [ContentEmbed_Info](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-info) *info | Pointer to the [ContentEmbed_Info](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-info) object. |

**Return**

| Type | Description |
| --- | --- |
| [ContentEmbed_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-common-h#contentembed_errorcode) | Result code. CE_ERR_OK: success. CE_ERR_PARAM_INVALID: parameter check failed. CE_ERR_DEVICE_NOT_SUPPORTED: the device is not supported. |

#### OH_ContentEmbed_GetContentEmbedInfo()

```
ContentEmbed_ErrorCode OH_ContentEmbed_GetContentEmbedInfo(const char *locale, ContentEmbed_Info *info)
```

**Description**

Obtains a [ContentEmbed_Info](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-info) instance based on the locale.

**Required permissions:** ohos.permission.CONNECT_OBJECTEDITOR_EXTENSION

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const char *locale | [Locale information](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/i18n-locale-culture#how-it-works), which consists of the language, script, and country/region, for example, "zh-Hans-CN". When **locale** is null, the system locale setting is used by default. |
| [ContentEmbed_Info](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-info) *info | Output parameter. Pointer to the **ContentEmbed_Info** object. |

**Return**

| Type | Description |
| --- | --- |
| [ContentEmbed_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-common-h#contentembed_errorcode) | Result code. **CE_ERR_OK**: The operation is successful. **CE_PERMISSION_DENIED**: The permission verification fails. **CE_ERR_PARAM_INVALID**: The parameter check fails. **CE_ERR_SYSTEM_ABNORMAL**: The system service works abnormally. **CE_ERR_DEVICE_NOT_SUPPORTED**: This operation is not supported on the device. |

#### OH_ContentEmbed_GetFormatCountFromInfo()

```
ContentEmbed_ErrorCode OH_ContentEmbed_GetFormatCountFromInfo(const ContentEmbed_Info *info, uint32_t *count)
```

**Description**

Obtains the number of [ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) instances in a [ContentEmbed_Info](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-info) instance.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [const ContentEmbed_Info](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-info) *info | Pointer to the [ContentEmbed_Info](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-info) object. |
| uint32_t *count | Output parameter. Stores the number of [ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) instances. |

**Return**

| Type | Description |
| --- | --- |
| [ContentEmbed_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-common-h#contentembed_errorcode) | Result code. CE_ERR_OK: the operation is successful. CE_ERR_PARAM_INVALID: the parameter check failed. CE_ERR_DEVICE_NOT_SUPPORTED: the device is not supported. |

#### OH_ContentEmbed_GetFormatFromInfo()

```
ContentEmbed_ErrorCode OH_ContentEmbed_GetFormatFromInfo(const ContentEmbed_Info *info, uint32_t index, ContentEmbed_Format **format)
```

**Description**

Obtains the [ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) instance at the index position from a [ContentEmbed_Info](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-info) instance.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [const ContentEmbed_Info](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-info) *info | Pointer to the [ContentEmbed_Info](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-info) object. |
| uint32_t index | Index of the format to obtain, starting from 0. |
| [ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) **format | Output parameter. Pointer to the [ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) object. |

**Return**

| Type | Description |
| --- | --- |
| [ContentEmbed_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-common-h#contentembed_errorcode) | Result code. CE_ERR_OK: the operation is successful. CE_ERR_PARAM_INVALID: the parameter check failed. CE_ERR_DEVICE_NOT_SUPPORTED: the device is not supported. |

#### OH_ContentEmbed_CreateContentEmbedFormat()

```
ContentEmbed_ErrorCode OH_ContentEmbed_CreateContentEmbedFormat(ContentEmbed_Format **format)
```

**Description**

Creates a [ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) instance.

You can destroy the instance using [OH_ContentEmbed_DestroyContentEmbedFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-proxy-h#oh_contentembed_destroycontentembedformat) to avoid memory leak.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) **format | Output parameter. Pointer to the newly created [ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) object. |

**Return**

| Type | Description |
| --- | --- |
| [ContentEmbed_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-common-h#contentembed_errorcode) | Result code. CE_ERR_OK: The operation is successful. CE_ERR_PARAM_INVALID: Parameter check failed. CE_ERR_NULL_POINTER: A null pointer is returned. CE_ERR_DEVICE_NOT_SUPPORTED: The device is not supported. |

#### OH_ContentEmbed_DestroyContentEmbedFormat()

```
ContentEmbed_ErrorCode OH_ContentEmbed_DestroyContentEmbedFormat(ContentEmbed_Format *format)
```

**Description**

Destroys a [ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) instance.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) *format | Pointer to the [ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) object. |

**Return**

| Type | Description |
| --- | --- |
| [ContentEmbed_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-common-h#contentembed_errorcode) | Result code. CE_ERR_OK: the operation is successful. CE_ERR_PARAM_INVALID: the parameter check failed. CE_ERR_DEVICE_NOT_SUPPORTED: the device does not support the operation. |

#### OH_ContentEmbed_GetContentEmbedFormatByOEidAndLocale()

```
ContentEmbed_ErrorCode OH_ContentEmbed_GetContentEmbedFormatByOEidAndLocale(const char *oeid, const char *locale, ContentEmbed_Format *format)
```

**Description**

Obtains a [ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) instance based on the OEID and locale.

**Required permissions:** ohos.permission.CONNECT_OBJECTEDITOR_EXTENSION

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| const char *oeid | Unique identifier string of the document format. |
| const char *locale | [Locale information](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/i18n-locale-culture#how-it-works), which consists of the language, script, and country/region, for example, **zh-Hans-CN**. When **locale** is null, the system locale setting is used by default. |
| [ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) *format | Output parameter. Pointer to the [ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) object. |

**Return**

| Type | Description |
| --- | --- |
| [ContentEmbed_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-common-h#contentembed_errorcode) | Result code. **CE_ERR_OK**: The operation is successful. **CE_PERMISSION_DENIED**: The permission verification fails. **CE_ERR_PARAM_INVALID**: The parameter check fails. **CE_ERR_SYSTEM_ABNORMAL**: The system service works abnormally. **CE_ERR_DEVICE_NOT_SUPPORTED**: This operation is not supported on the device. |

#### OH_ContentEmbed_GetOEidFromFormat()

```
ContentEmbed_ErrorCode OH_ContentEmbed_GetOEidFromFormat(const ContentEmbed_Format *format, char *oeid)
```

**Description**

Obtains the OEID of a [ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) instance.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [const ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) *format | Pointer to the [ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) object. |
| char *oeid | Output parameter, which is a character array used to store the OEID string. The recommended array length is [MAX_OEID_LENGTH](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-common-h#macros). |

**Return**

| Type | Description |
| --- | --- |
| [ContentEmbed_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-common-h#contentembed_errorcode) | Result code. CE_ERR_OK: the operation is successful. CE_ERR_PARAM_INVALID: parameter check failed. CE_ERR_DEVICE_NOT_SUPPORTED: the device does not support the operation. |

#### OH_ContentEmbed_GetNameAndDescriptionFromFormat()

```
ContentEmbed_ErrorCode OH_ContentEmbed_GetNameAndDescriptionFromFormat(const ContentEmbed_Format *format, char *name, char *description)
```

**Description**

Obtains the localized display name and description from a [ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) instance.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [const ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) *format | Pointer to a [ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) object. |
| char *name | Output parameter, which is a character array used to store the name. The recommended array length is [MAX_NAME_LENGTH](#macros). |
| char *description | Output parameter, which is a character array used to store the description. The recommended array length is [MAX_DESCRIPTION_LENGTH](#macros). |

**Return**

| Type | Description |
| --- | --- |
| [ContentEmbed_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-common-h#contentembed_errorcode) | Result code. Returns CE_ERR_OK if the operation is successful. Returns CE_ERR_PARAM_INVALID if the parameter check failed. Returns CE_ERR_DEVICE_NOT_SUPPORTED if the device is not supported. |

#### OH_ContentEmbed_GetIconFromFormat()

```
ContentEmbed_ErrorCode OH_ContentEmbed_GetIconFromFormat(const ContentEmbed_Format *format, OH_PixelmapNative **icon)
```

**Description**

Obtains the icon of a [ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) instance.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [const ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) *format | Pointer to the [ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) object. |
| [OH_PixelmapNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-pixelmapnative) **icon | Output parameter. Pointer to the [OH_PixelmapNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-pixelmapnative) instance used to store the icon. The developer needs to call [OH_PixelmapNative_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapnative_destroy) to destroy it, so as to avoid memory leaks. |

**Return**

| Type | Description |
| --- | --- |
| [ContentEmbed_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-common-h#contentembed_errorcode) | Result code. CE_ERR_OK: success. CE_ERR_PARAM_INVALID: parameter check failed. CE_ERR_NULL_POINTER: null pointer returned. CE_ERR_DEVICE_NOT_SUPPORTED: device not supported. |

#### OH_ContentEmbed_GetFileNameExtensionsFromFormat()

```
char** OH_ContentEmbed_GetFileNameExtensionsFromFormat(const ContentEmbed_Format *format, unsigned int *count)
```

**Description**

Obtains the file name extensions of a [ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) instance.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [const ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) *format | Pointer to the [ContentEmbed_Format](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-format) object. |
| unsigned int *count | Output parameter. Stores the number of file name extensions returned. |

**Return**

| Type | Description |
| --- | --- |
| char** | Pointer to the array of file name extension strings. |

#### OH_ContentEmbed_CreateExtensionProxy()

```
ContentEmbed_ErrorCode OH_ContentEmbed_CreateExtensionProxy(ContentEmbed_Document *document, ContentEmbed_ExtensionProxy **proxy, void *contextPtr)
```

**Description**

Creates a [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) instance.

You can destroy the instance using [OH_ContentEmbed_DestroyExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-proxy-h#oh_contentembed_destroyextensionproxy) to avoid memory leak.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [ContentEmbed_Document](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-document) *document | Pointer to the OE document instance. |
| [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) **proxy | Output parameter. Pointer to the newly created [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) object. |
| void *contextPtr | Pointer to the context instance, used to pass application context information. |

**Return**

| Type | Description |
| --- | --- |
| [ContentEmbed_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-common-h#contentembed_errorcode) | Result code. CE_ERR_OK: The operation is successful. CE_ERR_PARAM_INVALID: Parameter check failed. CE_ERR_NULL_POINTER: A null pointer is returned. CE_ERR_DEVICE_NOT_SUPPORTED: The device is not supported. CE_ERR_IN_DLP_SANDBOX: The application is in a DLP sandbox, and this operation is not supported. |

#### OH_ContentEmbed_DestroyExtensionProxy()

```
ContentEmbed_ErrorCode OH_ContentEmbed_DestroyExtensionProxy(ContentEmbed_ExtensionProxy *proxy)
```

**Description**

Destroys a [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) instance.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) *proxy | Pointer to the [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) object. |

**Return**

| Type | Description |
| --- | --- |
| [ContentEmbed_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-common-h#contentembed_errorcode) | Result code. Returns CE_ERR_OK if the operation is successful. Returns CE_ERR_PARAM_INVALID if the parameter check fails. Returns CE_ERR_DEVICE_NOT_SUPPORTED if the device does not support the operation. Returns CE_ERR_IN_DLP_SANDBOX if the application is in a DLP sandbox and this operation is not supported. |

#### OH_ContentEmbed_ClientCallbackOnUpdateFunc()

```
typedef void (*OH_ContentEmbed_ClientCallbackOnUpdateFunc)(ContentEmbed_ExtensionProxy *proxy)
```

**Description**

This callback function is triggered to notify the client when the OE document is updated.

You need to implement this function and register it with the client OE object through [OH_ContentEmbed_Proxy_RegisterOnUpdateFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-proxy-h#oh_contentembed_proxy_registeronupdatefunc).

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) *proxy | Pointer to the [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) object. |

#### OH_ContentEmbed_ClientCallbackOnErrorFunc()

```
typedef void (*OH_ContentEmbed_ClientCallbackOnErrorFunc)(ContentEmbed_ExtensionProxy *proxy, ContentEmbed_ErrorCode error)
```

**Description**

This callback function is triggered to notify the client when an error occurs in the OE document.

You need to implement this function and register it with the client OE object through [OH_ContentEmbed_Proxy_RegisterOnErrorFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-proxy-h#oh_contentembed_proxy_registeronerrorfunc).

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) *proxy | Pointer to the [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) object. |
| [ContentEmbed_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-common-h#contentembed_errorcode) error | Error code that occurred. For details, see [ContentEmbed_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-common-h#contentembed_errorcode). |

#### OH_ContentEmbed_ClientCallbackOnEditingFinishedFunc()

```
typedef void (*OH_ContentEmbed_ClientCallbackOnEditingFinishedFunc)(ContentEmbed_ExtensionProxy *proxy, bool dataModified)
```

**Description**

This callback function is triggered to notify the client when editing of the OE document is finished.

You need to implement this function and register it with the client OE object through [OH_ContentEmbed_Proxy_RegisterOnEditingFinishedFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-proxy-h#oh_contentembed_proxy_registeroneditingfinishedfunc).

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) *proxy | Pointer to the [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) object. |
| bool dataModified | Whether the OE document data is modified. The value true indicates that the OE document is modified, and false indicates the opposite. |

#### OH_ContentEmbed_ClientCallbackOnExtensionStoppedFunc()

```
typedef void (*OH_ContentEmbed_ClientCallbackOnExtensionStoppedFunc)(ContentEmbed_ExtensionProxy *proxy)
```

**Description**

This callback function is triggered when the OE Extension stops.

You need to implement this function and register it with the client OE object through [OH_ContentEmbed_Proxy_RegisterOnExtensionStoppedFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-proxy-h#oh_contentembed_proxy_registeronextensionstoppedfunc).

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) *proxy | Pointer to the [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) object. |

#### OH_ContentEmbed_Proxy_RegisterOnUpdateFunc()

```
ContentEmbed_ErrorCode OH_ContentEmbed_Proxy_RegisterOnUpdateFunc(ContentEmbed_ExtensionProxy *proxy, OH_ContentEmbed_ClientCallbackOnUpdateFunc onUpdateFunc)
```

**Description**

Registers a callback function for OE document updates with the client OE object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) *proxy | Pointer to the [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) object. |
| [OH_ContentEmbed_ClientCallbackOnUpdateFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-proxy-h#oh_contentembed_clientcallbackonupdatefunc) onUpdateFunc | [OH_ContentEmbed_ClientCallbackOnUpdateFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-proxy-h#oh_contentembed_clientcallbackonupdatefunc) callback function to register. |

**Return**

| Type | Description |
| --- | --- |
| [ContentEmbed_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-common-h#contentembed_errorcode) | Result code. CE_ERR_OK: success. CE_ERR_PARAM_INVALID: parameter check failed. CE_ERR_DEVICE_NOT_SUPPORTED: the device does not support this operation. CE_ERR_IN_DLP_SANDBOX: the application is in a DLP sandbox, and this operation is not supported. |

#### OH_ContentEmbed_Proxy_RegisterOnErrorFunc()

```
ContentEmbed_ErrorCode OH_ContentEmbed_Proxy_RegisterOnErrorFunc(ContentEmbed_ExtensionProxy *proxy, OH_ContentEmbed_ClientCallbackOnErrorFunc onErrorFunc)
```

**Description**

Registers a callback function for OE document errors with the client OE object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) *proxy | Pointer to the [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) object. |
| [OH_ContentEmbed_ClientCallbackOnErrorFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-proxy-h#oh_contentembed_clientcallbackonerrorfunc) onErrorFunc | [OH_ContentEmbed_ClientCallbackOnErrorFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-proxy-h#oh_contentembed_clientcallbackonerrorfunc) callback function to register. |

**Return**

| Type | Description |
| --- | --- |
| [ContentEmbed_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-common-h#contentembed_errorcode) | Result code. Returns CE_ERR_OK if the operation is successful. Returns CE_ERR_PARAM_INVALID if the parameter check fails. Returns CE_ERR_DEVICE_NOT_SUPPORTED if the device does not support this operation. Returns CE_ERR_IN_DLP_SANDBOX if the application is in a DLP sandbox and this operation is not supported. |

#### OH_ContentEmbed_Proxy_RegisterOnEditingFinishedFunc()

```
ContentEmbed_ErrorCode OH_ContentEmbed_Proxy_RegisterOnEditingFinishedFunc(ContentEmbed_ExtensionProxy *proxy, OH_ContentEmbed_ClientCallbackOnEditingFinishedFunc onEditingFinishedFunc)
```

**Description**

Registers a callback function for OE document editing completion with the client OE object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) *proxy | Pointer to the [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) object. |
| [OH_ContentEmbed_ClientCallbackOnEditingFinishedFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-proxy-h#oh_contentembed_clientcallbackoneditingfinishedfunc) onEditingFinishedFunc | Callback function to register, invoked when editing is finished. |

**Return**

| Type | Description |
| --- | --- |
| [ContentEmbed_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-common-h#contentembed_errorcode) | Result code. CE_ERR_OK: success. CE_ERR_PARAM_INVALID: parameter check failed. CE_ERR_DEVICE_NOT_SUPPORTED: device not supported. CE_ERR_IN_DLP_SANDBOX: the application is in a DLP sandbox and this operation is not supported. |

#### OH_ContentEmbed_Proxy_RegisterOnExtensionStoppedFunc()

```
ContentEmbed_ErrorCode OH_ContentEmbed_Proxy_RegisterOnExtensionStoppedFunc(ContentEmbed_ExtensionProxy *proxy, OH_ContentEmbed_ClientCallbackOnExtensionStoppedFunc onExtensionStoppedFunc)
```

**Description**

Registers a callback function to be triggered when the OE Extension stops with the client OE object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) *proxy | Pointer to the [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) object. |
| [OH_ContentEmbed_ClientCallbackOnExtensionStoppedFunc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-proxy-h#oh_contentembed_clientcallbackonextensionstoppedfunc) onExtensionStoppedFunc | Callback function to register. |

**Return**

| Type | Description |
| --- | --- |
| [ContentEmbed_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-common-h#contentembed_errorcode) | Result code. CE_ERR_OK: success. CE_ERR_PARAM_INVALID: parameter check failed. CE_ERR_DEVICE_NOT_SUPPORTED: device not supported. CE_ERR_IN_DLP_SANDBOX: the application is in a DLP sandbox, and this operation is not supported. |

#### OH_ContentEmbed_Proxy_StartWork()

```
ContentEmbed_ErrorCode OH_ContentEmbed_Proxy_StartWork(ContentEmbed_ExtensionProxy *proxy)
```

**Description**

Connects to the server OE Extension and establishes a communication channel with it.

**Required permissions:** ohos.permission.CONNECT_OBJECTEDITOR_EXTENSION

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) *proxy | Pointer to the [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) object. |

**Return**

| Type | Description |
| --- | --- |
| [ContentEmbed_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-common-h#contentembed_errorcode) | Result code. **CE_ERR_OK**: The operation is successful. **CE_PERMISSION_DENIED**: The permission verification fails. **CE_ERR_PARAM_INVALID**: The parameter check fails. **CE_ERR_CLIENT_CALLBACK_NOT_REGISTERED**: The required client callback is not registered. **CE_ERR_SYSTEM_ABNORMAL**: The system service is abnormal. **CE_ERR_DEVICE_NOT_SUPPORTED**: This operation is not supported on the device. **CE_ERR_IN_DLP_SANDBOX**: This operation is not supported for DLP sandbox applications. **CE_ERR_CONNECT_LIMIT_EXCEED**: The number of OE Extension connections exceeds the limit. **CE_ERR_FILE_NOT_GRANT**: The file is unauthorized. **CE_ERR_DISK_FULL**: The disk is full. |

#### OH_ContentEmbed_Proxy_StopWork()

```
ContentEmbed_ErrorCode OH_ContentEmbed_Proxy_StopWork(ContentEmbed_ExtensionProxy *proxy)
```

**Description**

Disconnects from the communication channel with the OE Extension.

**Required permissions:** ohos.permission.CONNECT_OBJECTEDITOR_EXTENSION

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) *proxy | Pointer to the [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) object. |

**Return**

| Type | Description |
| --- | --- |
| [ContentEmbed_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-common-h#contentembed_errorcode) | Result code. **CE_ERR_OK**: The operation is successful. **CE_PERMISSION_DENIED**: The permission verification fails. **CE_ERR_PARAM_INVALID**: The parameter check fails. **CE_ERR_SYSTEM_ABNORMAL**: The system service is abnormal. **CE_ERR_DEVICE_NOT_SUPPORTED**: This operation is not supported on the device. **CE_ERR_IN_DLP_SANDBOX**: This operation is not supported for DLP sandbox applications. |

#### OH_ContentEmbed_Proxy_GetSnapshot()

```
ContentEmbed_ErrorCode OH_ContentEmbed_Proxy_GetSnapshot(ContentEmbed_ExtensionProxy *proxy, OH_PixelmapNative **snapshot)
```

**Description**

Obtains the current OE document snapshot from the client OE object for preview or thumbnail display.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) *proxy | Pointer to the [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) object. |
| [OH_PixelmapNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-pixelmapnative) **snapshot | Output parameter. Pointer to the [OH_PixelmapNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-oh-pixelmapnative) instance used to store the document snapshot. The developer needs to call [OH_PixelmapNative_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapnative_destroy) to destroy it to avoid memory leaks. |

**Return**

| Type | Description |
| --- | --- |
| [ContentEmbed_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-common-h#contentembed_errorcode) | Result code. CE_ERR_OK: The operation is successful. CE_ERR_PARAM_INVALID: The parameter check fails. CE_ERR_NULL_POINTER: A null pointer is returned. CE_ERR_EXTENSION_ERROR: An error occurs in the OE Extension. CE_ERR_DEVICE_NOT_SUPPORTED: This operation is not supported on the device. CE_ERR_IN_DLP_SANDBOX: This operation is not supported for DLP sandbox applications. CE_ERR_EXTENSION_NOT_SUPPORT: This capability is not supported by the OE Extension. |

#### OH_ContentEmbed_Proxy_DoEdit()

```
ContentEmbed_ErrorCode OH_ContentEmbed_Proxy_DoEdit(ContentEmbed_ExtensionProxy *proxy)
```

**Description**

Requests the OE Extension instance to enter editing mode by the client OE object.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) *proxy | Pointer to the [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) object. |

**Return**

| Type | Description |
| --- | --- |
| [ContentEmbed_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-common-h#contentembed_errorcode) | Result code. CE_ERR_OK: the operation is successful. CE_ERR_PARAM_INVALID: the parameter check failed. CE_ERR_EXTENSION_ERROR: an error occurred in the OE Extension. CE_ERR_DEVICE_NOT_SUPPORTED: the device does not support this operation. CE_ERR_IN_DLP_SANDBOX: the application is in a DLP sandbox, and this operation is not supported. CE_ERR_EXTENSION_NOT_SUPPORT: the OE Extension does not support this capability. |

#### OH_ContentEmbed_Proxy_GetEditStatus()

```
ContentEmbed_ErrorCode OH_ContentEmbed_Proxy_GetEditStatus(ContentEmbed_ExtensionProxy *proxy, bool *isEditing, bool *isModified)
```

**Description**

Queries the current editing status and modification status of the OE document from the server OE Extension instance.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) *proxy | Pointer to the [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) object. |
| bool *isEditing | Output parameter. Indicates whether the content-embedded document is being edited. The value **true** means it is being edited, and **false** means it is not. |
| bool *isModified | Output parameter. Indicates whether the content-embedded document has been modified. The value **true** means it has been modified, and **false** means it has not. |

**Return**

| Type | Description |
| --- | --- |
| [ContentEmbed_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-common-h#contentembed_errorcode) | Result code. CE_ERR_OK: the operation is successful. CE_ERR_PARAM_INVALID: the parameter check failed. CE_ERR_EXTENSION_ERROR: an error occurred in the OE Extension. CE_ERR_DEVICE_NOT_SUPPORTED: the device does not support this operation. CE_ERR_IN_DLP_SANDBOX: the application is in a DLP sandbox, and this operation is not supported. |

#### OH_ContentEmbed_Proxy_GetCapability()

```
ContentEmbed_ErrorCode OH_ContentEmbed_Proxy_GetCapability(ContentEmbed_ExtensionProxy *proxy, uint32_t *bitmask)
```

**Description**

Obtains the capabilities of the server OE Extension instance, returned as a bitmask. For details, see [ContentEmbed_CapabilityCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-common-h#contentembed_capabilitycode).

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) *proxy | Pointer to the [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) object. |
| uint32_t *bitmask | Output parameter, which indicates the capabilities of the server OE Extension instance. This parameter includes the values in [ContentEmbed_CapabilityCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-common-h#contentembed_capabilitycode). |

**Return**

| Type | Description |
| --- | --- |
| [ContentEmbed_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-common-h#contentembed_errorcode) | Result code. CE_ERR_OK: operation succeeded. CE_ERR_PARAM_INVALID: parameter check failed. CE_ERR_EXTENSION_ERROR: an error occurred in the OE Extension. CE_ERR_DEVICE_NOT_SUPPORTED: the device does not support this operation. CE_ERR_IN_DLP_SANDBOX: the application is in a DLP sandbox and does not support this operation. |

#### OH_ContentEmbed_Proxy_GetDocument()

```
ContentEmbed_ErrorCode OH_ContentEmbed_Proxy_GetDocument(ContentEmbed_ExtensionProxy *proxy, ContentEmbed_Document **ceDocument)
```

**Description**

Obtains the OE document object associated with the client OE object from the client OE object.

The OE document object is created through [OH_ContentEmbed_CreateDocumentByOEid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-document-h#oh_contentembed_createdocumentbyoeid), [OH_ContentEmbed_CreateDocumentByFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-document-h#oh_contentembed_createdocumentbyfile), or [OH_ContentEmbed_LoadDocumentFromFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-document-h#oh_contentembed_loaddocumentfromfile).

When the OE document is no longer needed, call [OH_ContentEmbed_DestroyDocument](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-document-h#oh_contentembed_destroydocument) to destroy it.

**Since**: 24

**Parameters**

| Name | Description |
| --- | --- |
| [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) *proxy | Pointer to the [ContentEmbed_ExtensionProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-extensionproxy) object. |
| [ContentEmbed_Document](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed-contentembed-document) **ceDocument | Output parameter. Pointer used to store the OE document instance. |

**Return**

| Type | Description |
| --- | --- |
| [ContentEmbed_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-common-h#contentembed_errorcode) | Result code. Returns CE_ERR_OK if the operation is successful. Returns CE_ERR_PARAM_INVALID if the parameter check failed. Returns CE_ERR_DEVICE_NOT_SUPPORTED if the device does not support this operation. Returns CE_ERR_IN_DLP_SANDBOX if the application is in a DLP sandbox and this operation is not supported. |
