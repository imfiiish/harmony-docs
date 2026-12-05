---
title: "uds.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-uds-h
fileName: capi-uds-h
lang: en
section: "Guides and API references > API references > Application Framework > ArkData > C APIs > Header Files"
updated: "2026-12-02 11:58:42"
---
# uds.h

#### Overview

Defines the APIs and structs related to the uniform data structs. If the parameter type is char*, the string must end with a null character ('\0').

**File to include**: <database/udmf/uds.h>

**Library**: libudmf.so

**System capability**: SystemCapability.DistributedDataManager.UDMF.Core

**Since**: 12

**Related module**: [UDMF](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) | OH_UdsPlainText | Defines a struct for the unified data of the plaintext type. |
| [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink) | OH_UdsHyperlink | Defines a struct for the unified data of the hyperlink type. |
| [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) | OH_UdsHtml | Defines a struct for the unified data of the Hypertext Markup Language (HTML) type. |
| [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) | OH_UdsAppItem | Defines a struct for the unified data of the home screen icon type. |
| [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) | OH_UdsFileUri | Defines a struct for the unified data of the file URI type. |
| [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap) | OH_UdsPixelMap | Defines a struct for the unified data of the pixel map type. |
| [OH_UdsArrayBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsarraybuffer) | OH_UdsArrayBuffer | Defines a struct for the unified data of the ArrayBuffer type. |
| [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) | OH_UdsContentForm | Defines a struct for the unified data of the content card type. |
| [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) | OH_UdsDetails | Defines a struct for the unified data of the dictionary type. |

#### Enums

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [Udmf_AuthPermission](#udmf_authpermission) | Udmf_AuthPermission | Enumerates the URI authorization policies in the drag scenario. Note: This authorization policy takes effect only in drag scenarios. |

#### Functions

| Name | Description |
| --- | --- |
| [OH_UdsPlainText* OH_UdsPlainText_Create()](#oh_udsplaintext_create) | Creates an [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) instance and a pointer to it. If this pointer is no longer required, use [OH_UdsPlainText_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-uds-h#oh_udsplaintext_destroy) to destroy it. Otherwise, memory leaks may occur. |
| [void OH_UdsPlainText_Destroy(OH_UdsPlainText* pThis)](#oh_udsplaintext_destroy) | Destroys an [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) instance. |
| [const char* OH_UdsPlainText_GetType(OH_UdsPlainText* pThis)](#oh_udsplaintext_gettype) | Obtains the type ID from an [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) instance. |
| [const char* OH_UdsPlainText_GetContent(OH_UdsPlainText* pThis)](#oh_udsplaintext_getcontent) | Obtains the plaintext from an [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) instance. |
| [const char* OH_UdsPlainText_GetAbstract(OH_UdsPlainText* pThis)](#oh_udsplaintext_getabstract) | Obtains the abstract from an [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) instance. |
| [int OH_UdsPlainText_SetContent(OH_UdsPlainText* pThis, const char* content)](#oh_udsplaintext_setcontent) | Sets the plaintext content for an [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) instance. |
| [int OH_UdsPlainText_SetAbstract(OH_UdsPlainText* pThis, const char* abstract)](#oh_udsplaintext_setabstract) | Sets the abstract for an [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) instance. |
| [OH_UdsHyperlink* OH_UdsHyperlink_Create()](#oh_udshyperlink_create) | Creates an [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink) instance and a pointer to it. If this pointer is no longer required, use [OH_UdsHyperlink_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-uds-h#oh_udshyperlink_destroy) to destroy it. Otherwise, memory leaks may occur. |
| [void OH_UdsHyperlink_Destroy(OH_UdsHyperlink* pThis)](#oh_udshyperlink_destroy) | Destroys an [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink) instance. |
| [const char* OH_UdsHyperlink_GetType(OH_UdsHyperlink* pThis)](#oh_udshyperlink_gettype) | Obtains the type ID from an [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink) instance. |
| [const char* OH_UdsHyperlink_GetUrl(OH_UdsHyperlink* pThis)](#oh_udshyperlink_geturl) | Obtains the URL from an [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink) instance. |
| [const char* OH_UdsHyperlink_GetDescription(OH_UdsHyperlink* pThis)](#oh_udshyperlink_getdescription) | Obtains the description from an [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink) instance. |
| [int OH_UdsHyperlink_SetUrl(OH_UdsHyperlink* pThis, const char* url)](#oh_udshyperlink_seturl) | Sets the URL for an [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink) instance. |
| [int OH_UdsHyperlink_SetDescription(OH_UdsHyperlink* pThis, const char* description)](#oh_udshyperlink_setdescription) | Sets the description for an [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink) instance. |
| [OH_UdsHtml* OH_UdsHtml_Create()](#oh_udshtml_create) | Creates an [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) instance and a pointer to it. If this pointer is no longer required, use [OH_UdsHtml_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-uds-h#oh_udshtml_destroy) to destroy it. Otherwise, memory leaks may occur. |
| [void OH_UdsHtml_Destroy(OH_UdsHtml* pThis)](#oh_udshtml_destroy) | Destroys an [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) instance. |
| [const char* OH_UdsHtml_GetType(OH_UdsHtml* pThis)](#oh_udshtml_gettype) | Obtains the type ID from an [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) instance. |
| [const char* OH_UdsHtml_GetContent(OH_UdsHtml* pThis)](#oh_udshtml_getcontent) | Obtains the HTML content from an [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) instance. |
| [const char* OH_UdsHtml_GetPlainContent(OH_UdsHtml* pThis)](#oh_udshtml_getplaincontent) | Obtains the plaintext content from an [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) instance. |
| [int OH_UdsHtml_SetContent(OH_UdsHtml* pThis, const char* content)](#oh_udshtml_setcontent) | Sets the HTML content for an [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) instance. |
| [int OH_UdsHtml_SetPlainContent(OH_UdsHtml* pThis, const char* plainContent)](#oh_udshtml_setplaincontent) | Sets the plaintext content for an [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) instance. |
| [OH_UdsAppItem* OH_UdsAppItem_Create()](#oh_udsappitem_create) | Creates an [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance and a pointer to it. If this pointer is no longer required, use [OH_UdsAppItem_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-uds-h#oh_udsappitem_destroy) to destroy it. Otherwise, memory leaks may occur. |
| [void OH_UdsAppItem_Destroy(OH_UdsAppItem* pThis)](#oh_udsappitem_destroy) | Destroys an [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance. |
| [const char* OH_UdsAppItem_GetType(OH_UdsAppItem* pThis)](#oh_udsappitem_gettype) | Obtains the type ID from an [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance. |
| [const char* OH_UdsAppItem_GetId(OH_UdsAppItem* pThis)](#oh_udsappitem_getid) | Obtains the application ID from an [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance. |
| [const char* OH_UdsAppItem_GetName(OH_UdsAppItem* pThis)](#oh_udsappitem_getname) | Obtains the application name from an [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance. |
| [const char* OH_UdsAppItem_GetIconId(OH_UdsAppItem* pThis)](#oh_udsappitem_geticonid) | Obtains the image ID from an [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance. |
| [const char* OH_UdsAppItem_GetLabelId(OH_UdsAppItem* pThis)](#oh_udsappitem_getlabelid) | Obtains the label ID from an [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance. |
| [const char* OH_UdsAppItem_GetBundleName(OH_UdsAppItem* pThis)](#oh_udsappitem_getbundlename) | Obtains the bundle name from an [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance. |
| [const char* OH_UdsAppItem_GetAbilityName(OH_UdsAppItem* pThis)](#oh_udsappitem_getabilityname) | Obtains the ability name from an [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance. |
| [int OH_UdsAppItem_SetId(OH_UdsAppItem* pThis, const char* appId)](#oh_udsappitem_setid) | Sets the application ID for an [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance. |
| [int OH_UdsAppItem_SetName(OH_UdsAppItem* pThis, const char* appName)](#oh_udsappitem_setname) | Sets the application name for an [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance. |
| [int OH_UdsAppItem_SetIconId(OH_UdsAppItem* pThis, const char* appIconId)](#oh_udsappitem_seticonid) | Sets the image ID for an [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance. |
| [int OH_UdsAppItem_SetLabelId(OH_UdsAppItem* pThis, const char* appLabelId)](#oh_udsappitem_setlabelid) | Sets the label ID for an [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance. |
| [int OH_UdsAppItem_SetBundleName(OH_UdsAppItem* pThis, const char* bundleName)](#oh_udsappitem_setbundlename) | Sets the bundle name for an [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance. |
| [int OH_UdsAppItem_SetAbilityName(OH_UdsAppItem* pThis, const char* abilityName)](#oh_udsappitem_setabilityname) | Sets the ability name for an [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance. |
| [OH_UdsFileUri* OH_UdsFileUri_Create()](#oh_udsfileuri_create) | Creates an [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) instance and a pointer to it. If this pointer is no longer required, use [OH_UdsFileUri_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-uds-h#oh_udsfileuri_destroy) to destroy it. Otherwise, memory leaks may occur. |
| [void OH_UdsFileUri_Destroy(OH_UdsFileUri* pThis)](#oh_udsfileuri_destroy) | Destroys an [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) instance. |
| [const char* OH_UdsFileUri_GetType(OH_UdsFileUri* pThis)](#oh_udsfileuri_gettype) | Obtains the type ID from an [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) instance. |
| [const char* OH_UdsFileUri_GetFileUri(OH_UdsFileUri* pThis)](#oh_udsfileuri_getfileuri) | Obtains the file URI from an [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) instance. |
| [const char* OH_UdsFileUri_GetFileType(OH_UdsFileUri* pThis)](#oh_udsfileuri_getfiletype) | Obtains the file type from an [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) instance. |
| [int OH_UdsFileUri_SetFileUri(OH_UdsFileUri* pThis, const char* fileUri)](#oh_udsfileuri_setfileuri) | Sets the URI information for an [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) instance. |
| [int OH_UdsFileUri_SetFileType(OH_UdsFileUri* pThis, const char* fileType)](#oh_udsfileuri_setfiletype) | Sets the file type for an [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) instance. |
| [OH_UdsPixelMap* OH_UdsPixelMap_Create()](#oh_udspixelmap_create) | Creates an [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap) instance and a pointer to it. If this pointer is no longer required, use [OH_UdsPixelMap_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-uds-h#oh_udspixelmap_destroy) to destroy it. Otherwise, memory leaks may occur. |
| [void OH_UdsPixelMap_Destroy(OH_UdsPixelMap* pThis)](#oh_udspixelmap_destroy) | Destroys an [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap) instance. |
| [const char* OH_UdsPixelMap_GetType(OH_UdsPixelMap* pThis)](#oh_udspixelmap_gettype) | Obtains the type ID from an [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap) instance. |
| [void OH_UdsPixelMap_GetPixelMap(OH_UdsPixelMap* pThis, OH_PixelmapNative* pixelmapNative)](#oh_udspixelmap_getpixelmap) | Obtains the pointer to the [OH_PixelmapNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapnative_antialiasinglevel) instance from an [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap) instance. |
| [int OH_UdsPixelMap_SetPixelMap(OH_UdsPixelMap* pThis, OH_PixelmapNative* pixelmapNative)](#oh_udspixelmap_setpixelmap) | Sets the pixel image content for an [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap) instance. |
| [OH_UdsArrayBuffer* OH_UdsArrayBuffer_Create()](#oh_udsarraybuffer_create) | Creates an [OH_UdsArrayBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsarraybuffer) instance and a pointer to it. If this pointer is no longer required, use [OH_UdsArrayBuffer_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-uds-h#oh_udsarraybuffer_destroy) to destroy it. Otherwise, memory leaks may occur. |
| [int OH_UdsArrayBuffer_Destroy(OH_UdsArrayBuffer* buffer)](#oh_udsarraybuffer_destroy) | Destroys an [OH_UdsArrayBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsarraybuffer) instance. |
| [int OH_UdsArrayBuffer_SetData(OH_UdsArrayBuffer* buffer, unsigned char* data, unsigned int len)](#oh_udsarraybuffer_setdata) | Sets the data content for an [OH_UdsArrayBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsarraybuffer) instance. |
| [int OH_UdsArrayBuffer_GetData(OH_UdsArrayBuffer* buffer, unsigned char** data, unsigned int* len)](#oh_udsarraybuffer_getdata) | Obtains the custom ArrayBuffer data from an [OH_UdsArrayBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsarraybuffer) instance. |
| [OH_UdsContentForm* OH_UdsContentForm_Create()](#oh_udscontentform_create) | Creates an [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance and a pointer to it. If this pointer is no longer required, use [OH_UdsContentForm_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-uds-h#oh_udscontentform_destroy) to destroy it. Otherwise, memory leaks may occur. |
| [void OH_UdsContentForm_Destroy(OH_UdsContentForm* pThis)](#oh_udscontentform_destroy) | Destroys an [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance. |
| [const char* OH_UdsContentForm_GetType(OH_UdsContentForm* pThis)](#oh_udscontentform_gettype) | Obtains the type ID from an [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance. |
| [int OH_UdsContentForm_GetThumbData(OH_UdsContentForm* pThis, unsigned char** thumbData, unsigned int* len)](#oh_udscontentform_getthumbdata) | Obtains the image data from an [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance. |
| [const char* OH_UdsContentForm_GetDescription(OH_UdsContentForm* pThis)](#oh_udscontentform_getdescription) | Obtains the description from an [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance. |
| [const char* OH_UdsContentForm_GetTitle(OH_UdsContentForm* pThis)](#oh_udscontentform_gettitle) | Obtains the title from an [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance. |
| [int OH_UdsContentForm_GetAppIcon(OH_UdsContentForm* pThis, unsigned char** appIcon, unsigned int* len)](#oh_udscontentform_getappicon) | Obtains the application icon data from an [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance. |
| [const char* OH_UdsContentForm_GetAppName(OH_UdsContentForm* pThis)](#oh_udscontentform_getappname) | Obtains the application name from an [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance. |
| [const char* OH_UdsContentForm_GetLinkUri(OH_UdsContentForm* pThis)](#oh_udscontentform_getlinkuri) | Obtains the hyperlink from an [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance. |
| [int OH_UdsContentForm_SetThumbData(OH_UdsContentForm* pThis, const unsigned char* thumbData, unsigned int len)](#oh_udscontentform_setthumbdata) | Sets the image data for an [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance. |
| [int OH_UdsContentForm_SetDescription(OH_UdsContentForm* pThis, const char* description)](#oh_udscontentform_setdescription) | Sets the description for an [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance. |
| [int OH_UdsContentForm_SetTitle(OH_UdsContentForm* pThis, const char* title)](#oh_udscontentform_settitle) | Sets the title for an [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance. |
| [int OH_UdsContentForm_SetAppIcon(OH_UdsContentForm* pThis, const unsigned char* appIcon, unsigned int len)](#oh_udscontentform_setappicon) | Sets the application icon data for an [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance. |
| [int OH_UdsContentForm_SetAppName(OH_UdsContentForm* pThis, const char* appName)](#oh_udscontentform_setappname) | Sets the application name for an [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance. |
| [int OH_UdsContentForm_SetLinkUri(OH_UdsContentForm* pThis, const char* linkUri)](#oh_udscontentform_setlinkuri) | Sets the hyperlink for an [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance. |
| [int OH_UdsPlainText_GetDetails(OH_UdsPlainText* pThis, OH_UdsDetails* details)](#oh_udsplaintext_getdetails) | Obtains the pointer to the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance from an [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) instance. |
| [int OH_UdsPlainText_SetDetails(OH_UdsPlainText* pThis, const OH_UdsDetails* details)](#oh_udsplaintext_setdetails) | Sets the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) parameter for an [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) instance. |
| [int OH_UdsHyperlink_GetDetails(OH_UdsHyperlink* pThis, OH_UdsDetails* details)](#oh_udshyperlink_getdetails) | Obtains the pointer to the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance from an [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink) instance. |
| [int OH_UdsHyperlink_SetDetails(OH_UdsHyperlink* pThis, const OH_UdsDetails* details)](#oh_udshyperlink_setdetails) | Sets the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) parameter for an [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink) instance. |
| [int OH_UdsHtml_GetDetails(OH_UdsHtml* pThis, OH_UdsDetails* details)](#oh_udshtml_getdetails) | Obtains the pointer to the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance from an [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) instance. |
| [int OH_UdsHtml_SetDetails(OH_UdsHtml* pThis, const OH_UdsDetails* details)](#oh_udshtml_setdetails) | Sets the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) parameter for an [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) instance. |
| [int OH_UdsAppItem_GetDetails(OH_UdsAppItem* pThis, OH_UdsDetails* details)](#oh_udsappitem_getdetails) | Obtains the pointer to the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance from an [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) object. |
| [int OH_UdsAppItem_SetDetails(OH_UdsAppItem* pThis, const OH_UdsDetails* details)](#oh_udsappitem_setdetails) | Sets the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) parameter for an [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance. |
| [int OH_UdsFileUri_GetDetails(OH_UdsFileUri* pThis, OH_UdsDetails* details)](#oh_udsfileuri_getdetails) | Obtains the pointer to the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance from an [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) instance. |
| [int OH_UdsFileUri_SetDetails(OH_UdsFileUri* pThis, const OH_UdsDetails* details)](#oh_udsfileuri_setdetails) | Sets the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) parameter for an [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) instance. |
| [int OH_UdsPixelMap_GetDetails(OH_UdsPixelMap* pThis, OH_UdsDetails* details)](#oh_udspixelmap_getdetails) | Obtains the pointer to the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance from an [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap) instance. |
| [int OH_UdsPixelMap_SetDetails(OH_UdsPixelMap* pThis, const OH_UdsDetails* details)](#oh_udspixelmap_setdetails) | Sets the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) parameter for an [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap) instance. |
| [OH_UdsDetails* OH_UdsDetails_Create()](#oh_udsdetails_create) | Creates an [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance and a pointer to it. If this pointer is no longer required, use [OH_UdsDetails_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-uds-h#oh_udsdetails_destroy) to destroy it. Otherwise, memory leaks may occur. |
| [void OH_UdsDetails_Destroy(OH_UdsDetails* pThis)](#oh_udsdetails_destroy) | Destroys an [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance. |
| [bool OH_UdsDetails_HasKey(const OH_UdsDetails* pThis, const char* key)](#oh_udsdetails_haskey) | Checks whether the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance contains the specified key. |
| [int OH_UdsDetails_Remove(OH_UdsDetails* pThis, const char* key)](#oh_udsdetails_remove) | Deletes the specified KV pair from the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance. |
| [int OH_UdsDetails_Clear(OH_UdsDetails* pThis)](#oh_udsdetails_clear) | Clears all data from the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance. |
| [int OH_UdsDetails_SetValue(OH_UdsDetails* pThis, const char* key, const char* value)](#oh_udsdetails_setvalue) | Adds a KV pair to an [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance. |
| [const char* OH_UdsDetails_GetValue(const OH_UdsDetails* pThis, const char* key)](#oh_udsdetails_getvalue) | Obtains the value of a specified key from an [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance. |
| [char** OH_UdsDetails_GetAllKeys(OH_UdsDetails* pThis, unsigned int* count)](#oh_udsdetails_getallkeys) | Obtains the result set of all keys from an [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance. |
| [int OH_UdsHtml_SetAuthPolicy(OH_UdsHtml* pThis, uint32_t authPolicy)](#oh_udshtml_setauthpolicy) | Sets an authorization policy for an [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) instance. Note: This authorization policy takes effect only in drag scenarios. |
| [int OH_UdsFileUri_SetAuthPolicy(OH_UdsFileUri* pThis, uint32_t authPolicy)](#oh_udsfileuri_setauthpolicy) | Sets an authorization policy for an [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) instance. Note: This authorization policy takes effect only in drag scenarios. |

#### Enum Description

#### Udmf_AuthPermission

```
enum Udmf_AuthPermission
```

**Description**

URI authorization policy in drag-and-drop scenarios.

This authorization policy takes effect only in drag-and-drop scenarios and does not take effect in other scenarios.

Four permission policies are supported: no authorization, read, write, and persist. They can be used in combination, and only the following combinations take effect:

- NONE only: no file authorization is granted.
- READ only: only one-time read-only authorization is granted.
- WRITE only: one-time read and write authorization is granted (write authorization includes read authorization).
- **READ+WRITE**: One-time read and write authorization is performed, which is equivalent to **WRITE** authorization.
- READ+PERSIST: persistent read authorization is granted.
- WRITE+PERSIST: grants persistent read and write authorization.
- READ+WRITE+PERSIST: grants persistent read and write authorization.

Rules for applying the drag-and-drop authorization policy (in descending order of priority):

- Single data level: The **FileUri** and **HTML** (UDSs) support the configuration of authorization policy parameters, which take effect only once for a single record and have the highest priority.
- [OH_UdmfData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfdata) level: The authorization parameters provided in [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty) are valid for a single drag operation. If an authorization policy is configured for a piece of data, the configuration of the data is preferentially used. This level has the second highest priority.
- Default level: If no authorization policy is configured for a single piece of data or [OH_UdmfProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udmfproperty), proxy authorization is performed based on the default drag logic. The default logic is as follows:
- FileUri data: By default, the **READ**, **WRITE**, and **PERSIST** permissions are granted in drag scenarios.
- HTML data: Grants read permission only to the URIs in the img tags of the HTML text.

**Since:** 26.0.0

| Value | Description |
| --- | --- |
| UDMF_PERM_NONE = 0 | No permission is granted. |
| UDMF_PERM_READ = 1u << 0 | Permission to read or view data. |
| UDMF_PERM_WRITE = 1u << 1 | Permission to modify data (including READ). |
| UDMF_PERM_PERSIST = 1u << 2 | Permission to persist files. |

#### Function Description

#### OH_UdsPlainText_Create()

```
OH_UdsPlainText* OH_UdsPlainText_Create()
```

**Description**

Creates an [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) instance and a pointer to it. If this pointer is no longer required, use [OH_UdsPlainText_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-uds-h#oh_udsplaintext_destroy) to destroy it. Otherwise, memory leaks may occur.

**Since**: 12

**Returns**

| Type | Description |
| --- | --- |
| [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext)* | Returns a pointer to the [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) instance created if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdsPlainText_Destroy()

```
void OH_UdsPlainText_Destroy(OH_UdsPlainText* pThis)
```

**Description**

Destroys an [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext)* pThis | Pointer to the [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) instance. |

#### OH_UdsPlainText_GetType()

```
const char* OH_UdsPlainText_GetType(OH_UdsPlainText* pThis)
```

**Description**

Obtains the type ID from an [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext)* pThis | Pointer to the [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) instance. |

**Returns**

| Type | Description |
| --- | --- |
| const char* | Returns a pointer to the type ID obtained if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdsPlainText_GetContent()

```
const char* OH_UdsPlainText_GetContent(OH_UdsPlainText* pThis)
```

**Description**

Obtains the plaintext from an [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext)* pThis | Pointer to the [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) instance. |

**Returns**

| Type | Description |
| --- | --- |
| const char* | Returns a pointer to the plaintext obtained if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdsPlainText_GetAbstract()

```
const char* OH_UdsPlainText_GetAbstract(OH_UdsPlainText* pThis)
```

**Description**

Obtains the abstract from an [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext)* pThis | Pointer to the [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) instance. |

**Returns**

| Type | Description |
| --- | --- |
| const char* | Returns a pointer to the abstract obtained if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdsPlainText_SetContent()

```
int OH_UdsPlainText_SetContent(OH_UdsPlainText* pThis, const char* content)
```

**Description**

Sets the plaintext content for an [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext)* pThis | Pointer to the [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) instance. |
| const char* content | Pointer to the plain text content to set. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsPlainText_SetAbstract()

```
int OH_UdsPlainText_SetAbstract(OH_UdsPlainText* pThis, const char* abstract)
```

**Description**

Sets the abstract for an [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext)* pThis | Pointer to the [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) instance. |
| const char* abstract | Pointer to the abstract to set. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsHyperlink_Create()

```
OH_UdsHyperlink* OH_UdsHyperlink_Create()
```

**Description**

Creates an [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink) instance and a pointer to it. If this pointer is no longer required, use [OH_UdsHyperlink_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-uds-h#oh_udshyperlink_destroy) to destroy it. Otherwise, memory leaks may occur.

**Since**: 12

**Returns**

| Type | Description |
| --- | --- |
| OH_UdsHyperlink* | Returns a pointer to the [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink) instance created if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdsHyperlink_Destroy()

```
void OH_UdsHyperlink_Destroy(OH_UdsHyperlink* pThis)
```

**Description**

Destroys an [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink)* pThis | Pointer to the [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink) instance. |

#### OH_UdsHyperlink_GetType()

```
const char* OH_UdsHyperlink_GetType(OH_UdsHyperlink* pThis)
```

**Description**

Obtains the type ID from an [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink)* pThis | Pointer to the [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink) instance. |

**Returns**

| Type | Description |
| --- | --- |
| const char* | Returns a pointer to the type ID obtained if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdsHyperlink_GetUrl()

```
const char* OH_UdsHyperlink_GetUrl(OH_UdsHyperlink* pThis)
```

**Description**

Obtains the URL from an [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink)* pThis | Pointer to the [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink) instance. |

**Returns**

| Type | Description |
| --- | --- |
| const char* | Returns a pointer to the URL obtained if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdsHyperlink_GetDescription()

```
const char* OH_UdsHyperlink_GetDescription(OH_UdsHyperlink* pThis)
```

**Description**

Obtains the description from an [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink)* pThis | Pointer to the [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink) instance. |

**Returns**

| Type | Description |
| --- | --- |
| const char* | Returns a pointer to the description obtained if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdsHyperlink_SetUrl()

```
int OH_UdsHyperlink_SetUrl(OH_UdsHyperlink* pThis, const char* url)
```

**Description**

Sets the URL for an [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink)* pThis | Pointer to the [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink) instance. |
| const char* url | Pointer to the URL to set. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsHyperlink_SetDescription()

```
int OH_UdsHyperlink_SetDescription(OH_UdsHyperlink* pThis, const char* description)
```

**Description**

Sets the description for an [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink)* pThis | Pointer to the [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink) instance. |
| const char* description | Pointer to the description to set. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsHtml_Create()

```
OH_UdsHtml* OH_UdsHtml_Create()
```

**Description**

Creates an [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) instance and a pointer to it. If this pointer is no longer required, use [OH_UdsHtml_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-uds-h#oh_udshtml_destroy) to destroy it. Otherwise, memory leaks may occur.

**Since**: 12

**Returns**

| Type | Description |
| --- | --- |
| [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml)* | Returns a pointer to the [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) instance created if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdsHtml_Destroy()

```
void OH_UdsHtml_Destroy(OH_UdsHtml* pThis)
```

**Description**

Destroys an [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml)* pThis | Pointer to the [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) instance. |

#### OH_UdsHtml_GetType()

```
const char* OH_UdsHtml_GetType(OH_UdsHtml* pThis)
```

**Description**

Obtains the type ID from an [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml)* pThis | Pointer to the [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) instance. |

**Returns**

| Type | Description |
| --- | --- |
| const char* | Returns a pointer to the type ID obtained if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdsHtml_GetContent()

```
const char* OH_UdsHtml_GetContent(OH_UdsHtml* pThis)
```

**Description**

Obtains the HTML content from an [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml)* pThis | Pointer to the [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) instance. |

**Returns**

| Type | Description |
| --- | --- |
| const char* | Returns a pointer to the HTML content obtained if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdsHtml_GetPlainContent()

```
const char* OH_UdsHtml_GetPlainContent(OH_UdsHtml* pThis)
```

**Description**

Obtains the plaintext content from an [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml)* pThis | Pointer to the [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) instance. |

**Returns**

| Type | Description |
| --- | --- |
| const char* | Returns a pointer to the plaintext obtained if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdsHtml_SetContent()

```
int OH_UdsHtml_SetContent(OH_UdsHtml* pThis, const char* content)
```

**Description**

Sets the HTML content for an [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml)* pThis | Pointer to the [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) instance. |
| const char* content | Pointer to the content in HTML format to set. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsHtml_SetPlainContent()

```
int OH_UdsHtml_SetPlainContent(OH_UdsHtml* pThis, const char* plainContent)
```

**Description**

Sets the plaintext content for an [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml)* pThis | Pointer to the [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) instance. |
| const char* plainContent | Pointer to the plain text content to set. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsAppItem_Create()

```
OH_UdsAppItem* OH_UdsAppItem_Create()
```

**Description**

Creates an [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance and a pointer to it. If this pointer is no longer required, use [OH_UdsAppItem_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-uds-h#oh_udsappitem_destroy) to destroy it. Otherwise, memory leaks may occur.

**Since**: 12

**Returns**

| Type | Description |
| --- | --- |
| [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem)* | Returns a pointer to the [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance created if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdsAppItem_Destroy()

```
void OH_UdsAppItem_Destroy(OH_UdsAppItem* pThis)
```

**Description**

Destroys an [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem)* pThis | Pointer to the [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance. |

#### OH_UdsAppItem_GetType()

```
const char* OH_UdsAppItem_GetType(OH_UdsAppItem* pThis)
```

**Description**

Obtains the type ID from an [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem)* pThis | Pointer to the [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance. |

**Returns**

| Type | Description |
| --- | --- |
| const char* | Returns a pointer to the type ID obtained if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdsAppItem_GetId()

```
const char* OH_UdsAppItem_GetId(OH_UdsAppItem* pThis)
```

**Description**

Obtains the application ID from an [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem)* pThis | Pointer to the [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance. |

**Returns**

| Type | Description |
| --- | --- |
| const char* | Returns a pointer to the application ID obtained if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdsAppItem_GetName()

```
const char* OH_UdsAppItem_GetName(OH_UdsAppItem* pThis)
```

**Description**

Obtains the application name from an [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem)* pThis | Pointer to the [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance. |

**Returns**

| Type | Description |
| --- | --- |
| const char* | Returns a pointer to the application name obtained if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdsAppItem_GetIconId()

```
const char* OH_UdsAppItem_GetIconId(OH_UdsAppItem* pThis)
```

**Description**

Obtains the image ID from an [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem)* pThis | Pointer to the [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance. |

**Returns**

| Type | Description |
| --- | --- |
| const char* | Returns a pointer to the application icon ID obtained if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdsAppItem_GetLabelId()

```
const char* OH_UdsAppItem_GetLabelId(OH_UdsAppItem* pThis)
```

**Description**

Obtains the label ID from an [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem)* pThis | Pointer to the [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance. |

**Returns**

| Type | Description |
| --- | --- |
| const char* | Returns a pointer to the application label ID obtained if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdsAppItem_GetBundleName()

```
const char* OH_UdsAppItem_GetBundleName(OH_UdsAppItem* pThis)
```

**Description**

Obtains the bundle name from an [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem)* pThis | Pointer to the [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance. |

**Returns**

| Type | Description |
| --- | --- |
| const char* | Returns a pointer to the bundle name obtained if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdsAppItem_GetAbilityName()

```
const char* OH_UdsAppItem_GetAbilityName(OH_UdsAppItem* pThis)
```

**Description**

Obtains the ability name from an [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem)* pThis | Pointer to the [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance. |

**Returns**

| Type | Description |
| --- | --- |
| const char* | Returns a pointer to the ability name obtained if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdsAppItem_SetId()

```
int OH_UdsAppItem_SetId(OH_UdsAppItem* pThis, const char* appId)
```

**Description**

Sets the application ID for an [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem)* pThis | Pointer to the [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance. |
| const char* appId | Pointer to the application ID to set. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsAppItem_SetName()

```
int OH_UdsAppItem_SetName(OH_UdsAppItem* pThis, const char* appName)
```

**Description**

Sets the application name for an [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem)* pThis | Pointer to the [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance. |
| const char* appName | Pointer to the application name to set. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsAppItem_SetIconId()

```
int OH_UdsAppItem_SetIconId(OH_UdsAppItem* pThis, const char* appIconId)
```

**Description**

Sets the icon ID for an [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem)* pThis | Pointer to the [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance. |
| const char* appIconId | Pointer to the application icon ID to set. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsAppItem_SetLabelId()

```
int OH_UdsAppItem_SetLabelId(OH_UdsAppItem* pThis, const char* appLabelId)
```

**Description**

Sets the label ID for an [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem)* pThis | Pointer to the [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance. |
| const char* appLabelId | Pointer to the application label ID to set. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsAppItem_SetBundleName()

```
int OH_UdsAppItem_SetBundleName(OH_UdsAppItem* pThis, const char* bundleName)
```

**Description**

Sets the bundle name for an [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem)* pThis | Pointer to the [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance. |
| const char* bundleName | Pointer to the bundle name to set. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsAppItem_SetAbilityName()

```
int OH_UdsAppItem_SetAbilityName(OH_UdsAppItem* pThis, const char* abilityName)
```

**Description**

Sets the ability name for an [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem)* pThis | Pointer to the [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance. |
| const char* abilityName | Pointer to the ability name to set. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsFileUri_Create()

```
OH_UdsFileUri* OH_UdsFileUri_Create()
```

**Description**

Creates an [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) instance and a pointer to it. If this pointer is no longer required, use [OH_UdsFileUri_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-uds-h#oh_udsfileuri_destroy) to destroy it. Otherwise, memory leaks may occur.

**Since**: 13

**Returns**

| Type | Description |
| --- | --- |
| [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri)* | Returns a pointer to the [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) instance if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdsFileUri_Destroy()

```
void OH_UdsFileUri_Destroy(OH_UdsFileUri* pThis)
```

**Description**

Destroys an [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) instance.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri)* pThis | Pointer to the [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) instance. |

#### OH_UdsFileUri_GetType()

```
const char* OH_UdsFileUri_GetType(OH_UdsFileUri* pThis)
```

**Description**

Obtains the type ID from an [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) instance.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri)* pThis | Pointer to the [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) instance. |

**Returns**

| Type | Description |
| --- | --- |
| const char* | Returns a pointer to the type ID obtained if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdsFileUri_GetFileUri()

```
const char* OH_UdsFileUri_GetFileUri(OH_UdsFileUri* pThis)
```

**Description**

Obtains the file URI from an [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) instance.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri)* pThis | Pointer to the [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) instance. |

**Returns**

| Type | Description |
| --- | --- |
| const char* | Returns a pointer to the file URI obtained if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdsFileUri_GetFileType()

```
const char* OH_UdsFileUri_GetFileType(OH_UdsFileUri* pThis)
```

**Description**

Obtains the file type from an [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) instance.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri)* pThis | Pointer to the [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) instance. |

**Returns**

| Type | Description |
| --- | --- |
| const char* | Returns a pointer to the file type obtained if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdsFileUri_SetFileUri()

```
int OH_UdsFileUri_SetFileUri(OH_UdsFileUri* pThis, const char* fileUri)
```

**Description**

Sets the URI information for an [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) instance.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri)* pThis | Pointer to the [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) instance. |
| const char* fileUri | Pointer to the file URI to set. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsFileUri_SetFileType()

```
int OH_UdsFileUri_SetFileType(OH_UdsFileUri* pThis, const char* fileType)
```

**Description**

Sets the file type for an [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) instance.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri)* pThis | Pointer to the [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) instance. |
| const char* fileType | Pointer to the file type to set. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsPixelMap_Create()

```
OH_UdsPixelMap* OH_UdsPixelMap_Create()
```

**Description**

Creates an [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap) instance and a pointer to it. If this pointer is no longer required, use [OH_UdsPixelMap_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-uds-h#oh_udspixelmap_destroy) to destroy it. Otherwise, memory leaks may occur.

**Since**: 13

**Returns**

| Type | Description |
| --- | --- |
| [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap)* | Returns a pointer to the [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap) instance if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdsPixelMap_Destroy()

```
void OH_UdsPixelMap_Destroy(OH_UdsPixelMap* pThis)
```

**Description**

Destroys an [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap) instance.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap)* pThis | Pointer to the [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap) instance. |

#### OH_UdsPixelMap_GetType()

```
const char* OH_UdsPixelMap_GetType(OH_UdsPixelMap* pThis)
```

**Description**

Obtains the type ID from an [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap) instance.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap)* pThis | Pointer to the [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap) instance. |

**Returns**

| Type | Description |
| --- | --- |
| const char* | Returns a pointer to the type ID obtained if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdsPixelMap_GetPixelMap()

```
void OH_UdsPixelMap_GetPixelMap(OH_UdsPixelMap* pThis, OH_PixelmapNative* pixelmapNative)
```

**Description**

Obtains the pointer to the [OH_PixelmapNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapnative_antialiasinglevel) instance from an [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap) instance.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap)* pThis | Pointer to the [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap) instance. |
| OH_PixelmapNative* pixelmapNative | Pointer to the [OH_PixelmapNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapnative_antialiasinglevel) instance. |

#### OH_UdsPixelMap_SetPixelMap()

```
int OH_UdsPixelMap_SetPixelMap(OH_UdsPixelMap* pThis, OH_PixelmapNative* pixelmapNative)
```

**Description**

Sets the pixel image content for an [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap) instance.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap)* pThis | Pointer to the [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap) instance. |
| OH_PixelmapNative* pixelmapNative | Pointer to the [OH_PixelmapNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapnative_antialiasinglevel) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsArrayBuffer_Create()

```
OH_UdsArrayBuffer* OH_UdsArrayBuffer_Create()
```

**Description**

Creates an [OH_UdsArrayBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsarraybuffer) instance and a pointer to it. If this pointer is no longer required, use [OH_UdsArrayBuffer_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-uds-h#oh_udsarraybuffer_destroy) to destroy it. Otherwise, memory leaks may occur.

**Since**: 13

**Returns**

| Type | Description |
| --- | --- |
| [OH_UdsArrayBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsarraybuffer)* | Returns a pointer to the [OH_UdsArrayBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsarraybuffer) instance if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdsArrayBuffer_Destroy()

```
int OH_UdsArrayBuffer_Destroy(OH_UdsArrayBuffer* buffer)
```

**Description**

Destroys an [OH_UdsArrayBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsarraybuffer) instance.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsArrayBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsarraybuffer)* buffer | Pointer to the [OH_UdsArrayBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsarraybuffer) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsArrayBuffer_SetData()

```
int OH_UdsArrayBuffer_SetData(OH_UdsArrayBuffer* buffer, unsigned char* data, unsigned int len)
```

**Description**

Sets the data content for an [OH_UdsArrayBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsarraybuffer) instance.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsArrayBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsarraybuffer)* buffer | Pointer to the [OH_UdsArrayBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsarraybuffer) instance. |
| unsigned char* data | Pointer to the ArrayBuffer data to set. |
| unsigned int len | Length of the ArrayBuffer data to set. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsArrayBuffer_GetData()

```
int OH_UdsArrayBuffer_GetData(OH_UdsArrayBuffer* buffer, unsigned char** data, unsigned int* len)
```

**Description**

Obtains the custom ArrayBuffer data from an [OH_UdsArrayBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsarraybuffer) instance.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsArrayBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsarraybuffer)* buffer | Pointer to the [OH_UdsArrayBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsarraybuffer) instance. |
| unsigned char** data | Double pointer to the ArrayBuffer data obtained. |
| unsigned int* len | Pointer to the length of the ArrayBuffer data obtained. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsContentForm_Create()

```
OH_UdsContentForm* OH_UdsContentForm_Create()
```

**Description**

Creates an [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance and a pointer to it. If this pointer is no longer required, use [OH_UdsContentForm_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-uds-h#oh_udscontentform_destroy) to destroy it. Otherwise, memory leaks may occur.

**Since**: 14

**Returns**

| Type | Description |
| --- | --- |
| [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform)* | Returns a pointer to the [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdsContentForm_Destroy()

```
void OH_UdsContentForm_Destroy(OH_UdsContentForm* pThis)
```

**Description**

Destroys an [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance.

**Since**: 14

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform)* pThis | Pointer to the [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance. |

#### OH_UdsContentForm_GetType()

```
const char* OH_UdsContentForm_GetType(OH_UdsContentForm* pThis)
```

**Description**

Obtains the type ID from an [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance.

**Since**: 14

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform)* pThis | Pointer to the [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance. |

**Returns**

| Type | Description |
| --- | --- |
| const char* | Returns a pointer to the type ID obtained if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdsContentForm_GetThumbData()

```
int OH_UdsContentForm_GetThumbData(OH_UdsContentForm* pThis, unsigned char** thumbData, unsigned int* len)
```

**Description**

Obtains the image data from an [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance.

**Since**: 14

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform)* pThis | Pointer to the [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance. |
| unsigned char** thumbData | Double pointer to the binary image data obtained. |
| unsigned int* len | Pointer to the length of the binary image data obtained. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. Returns **UDMF_ERR** if an internal data error occurs. The possible cause may be the service error or insufficient memory. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsContentForm_GetDescription()

```
const char* OH_UdsContentForm_GetDescription(OH_UdsContentForm* pThis)
```

**Description**

Obtains the description from an [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance.

**Since**: 14

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform)* pThis | Pointer to the [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance. |

**Returns**

| Type | Description |
| --- | --- |
| const char* | Returns a pointer to the description string obtained if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdsContentForm_GetTitle()

```
const char* OH_UdsContentForm_GetTitle(OH_UdsContentForm* pThis)
```

**Description**

Obtains the title from an [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance.

**Since**: 14

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform)* pThis | Pointer to the [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance. |

**Returns**

| Type | Description |
| --- | --- |
| const char* | Returns a pointer to the title string obtained if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdsContentForm_GetAppIcon()

```
int OH_UdsContentForm_GetAppIcon(OH_UdsContentForm* pThis, unsigned char** appIcon, unsigned int* len)
```

**Description**

Obtains the application icon data from an [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance.

**Since**: 14

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform)* pThis | Pointer to the [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance. |
| unsigned char** appIcon | Double pointer to the binary application icon data obtained. |
| unsigned int* len | Pointer to the length of the binary application icon data obtained. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. Returns **UDMF_ERR** if an internal data error occurs. The possible cause may be the service error or insufficient memory. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsContentForm_GetAppName()

```
const char* OH_UdsContentForm_GetAppName(OH_UdsContentForm* pThis)
```

**Description**

Obtains the application name from an [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance.

**Since**: 14

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform)* pThis | Pointer to the [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance. |

**Returns**

| Type | Description |
| --- | --- |
| const char* | Returns a pointer to the application name obtained if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdsContentForm_GetLinkUri()

```
const char* OH_UdsContentForm_GetLinkUri(OH_UdsContentForm* pThis)
```

**Description**

Obtains the hyperlink from an [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance.

**Since**: 14

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform)* pThis | Pointer to the [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance. |

**Returns**

| Type | Description |
| --- | --- |
| const char* | Returns a pointer to the hyperlink obtained if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdsContentForm_SetThumbData()

```
int OH_UdsContentForm_SetThumbData(OH_UdsContentForm* pThis, const unsigned char* thumbData, unsigned int len)
```

**Description**

Sets the image data for an [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance.

**Since**: 14

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform)* pThis | Pointer to the [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance. |
| const unsigned char* thumbData | Pointer to the binary image data to set. |
| unsigned int len | Length of the binary image data to set. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsContentForm_SetDescription()

```
int OH_UdsContentForm_SetDescription(OH_UdsContentForm* pThis, const char* description)
```

**Description**

Sets the description for an [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance.

**Since**: 14

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform)* pThis | Pointer to the [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance. |
| const char* description | Pointer to the description to set. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsContentForm_SetTitle()

```
int OH_UdsContentForm_SetTitle(OH_UdsContentForm* pThis, const char* title)
```

**Description**

Sets the title for an [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance.

**Since**: 14

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform)* pThis | Pointer to the [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance. |
| const char* title | Pointer to the title to set. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsContentForm_SetAppIcon()

```
int OH_UdsContentForm_SetAppIcon(OH_UdsContentForm* pThis, const unsigned char* appIcon, unsigned int len)
```

**Description**

Sets the application icon data for an [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance.

**Since**: 14

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform)* pThis | Pointer to the [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance. |
| const unsigned char* appIcon | Pointer to the binary application icon data to set. |
| unsigned int len | Length of the binary application icon data to set. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsContentForm_SetAppName()

```
int OH_UdsContentForm_SetAppName(OH_UdsContentForm* pThis, const char* appName)
```

**Description**

Sets the application name for an [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance.

**Since**: 14

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform)* pThis | Pointer to the [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance. |
| const char* appName | Pointer to the application name to set. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsContentForm_SetLinkUri()

```
int OH_UdsContentForm_SetLinkUri(OH_UdsContentForm* pThis, const char* linkUri)
```

**Description**

Sets the hyperlink for an [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance.

**Since**: 14

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform)* pThis | Pointer to the [OH_UdsContentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udscontentform) instance. |
| const char* linkUri | Pointer to the hyperlink to set. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsPlainText_GetDetails()

```
int OH_UdsPlainText_GetDetails(OH_UdsPlainText* pThis, OH_UdsDetails* details)
```

**Description**

Obtains the pointer to the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance from an [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) instance.

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext)* pThis | Pointer to the [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) instance. |
| [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails)* details | Pointer to the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance, which cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsPlainText_SetDetails()

```
int OH_UdsPlainText_SetDetails(OH_UdsPlainText* pThis, const OH_UdsDetails* details)
```

**Description**

Sets the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) parameter for an [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) instance.

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext)* pThis | Pointer to the [OH_UdsPlainText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsplaintext) instance. |
| const [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails)* details | Pointer to the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance, which cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsHyperlink_GetDetails()

```
int OH_UdsHyperlink_GetDetails(OH_UdsHyperlink* pThis, OH_UdsDetails* details)
```

**Description**

Obtains the pointer to the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance from an [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink) instance.

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink)* pThis | Pointer to the [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink) instance. |
| [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails)* details | Pointer to the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance, which cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsHyperlink_SetDetails()

```
int OH_UdsHyperlink_SetDetails(OH_UdsHyperlink* pThis, const OH_UdsDetails* details)
```

**Description**

Sets the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) parameter for an [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink) instance.

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink)* pThis | Pointer to the [OH_UdsHyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshyperlink) instance. |
| const [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails)* details | Pointer to the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance, which cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsHtml_GetDetails()

```
int OH_UdsHtml_GetDetails(OH_UdsHtml* pThis, OH_UdsDetails* details)
```

**Description**

Obtains the pointer to the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance from an [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) instance.

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml)* pThis | Pointer to the [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) instance. |
| [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails)* details | Pointer to the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance, which cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsHtml_SetDetails()

```
int OH_UdsHtml_SetDetails(OH_UdsHtml* pThis, const OH_UdsDetails* details)
```

**Description**

Sets the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) parameter for an [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) instance.

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml)* pThis | Pointer to the [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) instance. |
| const [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails)* details | Pointer to the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance, which cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsAppItem_GetDetails()

```
int OH_UdsAppItem_GetDetails(OH_UdsAppItem* pThis, OH_UdsDetails* details)
```

**Description**

Obtains the pointer to the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance from an [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) object.

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem)* pThis | Pointer to the [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance. |
| [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails)* details | Pointer to the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance, which cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsAppItem_SetDetails()

```
int OH_UdsAppItem_SetDetails(OH_UdsAppItem* pThis, const OH_UdsDetails* details)
```

**Description**

Sets the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) parameter for an [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance.

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem)* pThis | Pointer to the [OH_UdsAppItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsappitem) instance. |
| const [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails)* details | Pointer to the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance, which cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsFileUri_GetDetails()

```
int OH_UdsFileUri_GetDetails(OH_UdsFileUri* pThis, OH_UdsDetails* details)
```

**Description**

Obtains the pointer to the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance from an [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) instance.

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri)* pThis | Pointer to the [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) instance. |
| [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails)* details | Pointer to the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance, which cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsFileUri_SetDetails()

```
int OH_UdsFileUri_SetDetails(OH_UdsFileUri* pThis, const OH_UdsDetails* details)
```

**Description**

Sets the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) parameter for an [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) instance.

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri)* pThis | Pointer to the [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) instance. |
| const [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails)* details | Pointer to the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance, which cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsPixelMap_GetDetails()

```
int OH_UdsPixelMap_GetDetails(OH_UdsPixelMap* pThis, OH_UdsDetails* details)
```

**Description**

Obtains the pointer to the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance from an [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap) instance.

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap)* pThis | Pointer to the [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap) instance. |
| [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails)* details | Pointer to the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance, which cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsPixelMap_SetDetails()

```
int OH_UdsPixelMap_SetDetails(OH_UdsPixelMap* pThis, const OH_UdsDetails* details)
```

**Description**

Sets the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) parameter for an [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap) instance.

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap)* pThis | Pointer to the [OH_UdsPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udspixelmap) instance. |
| const [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails)* details | Pointer to the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance, which cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsDetails_Create()

```
OH_UdsDetails* OH_UdsDetails_Create()
```

**Description**

Creates an [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance and a pointer to it.

If this pointer is no longer required, use [OH_UdsDetails_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-uds-h#oh_udsdetails_destroy) to destroy it. Otherwise, memory leaks may occur.

**Since**: 22

**Returns**

| Type | Description |
| --- | --- |
| [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails)* | Returns a pointer to the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance if the operation is successful; returns **nullptr** otherwise. |

#### OH_UdsDetails_Destroy()

```
void OH_UdsDetails_Destroy(OH_UdsDetails* pThis)
```

**Description**

Destroys an [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance.

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails)* pThis | Pointer to the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance. |

#### OH_UdsDetails_HasKey()

```
bool OH_UdsDetails_HasKey(const OH_UdsDetails* pThis, const char* key)
```

**Description**

Checks whether the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance contains the specified key.

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails)* pThis | Pointer to the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance. |
| const char* key | Key in a KV pair of the dictionary type. |

**Returns**

| Type | Description |
| --- | --- |
| bool | Returns a check result. The value **false** indicates that the specified key does not exist, and **true** indicates the opposite. |

#### OH_UdsDetails_Remove()

```
int OH_UdsDetails_Remove(OH_UdsDetails* pThis, const char* key)
```

**Description**

Deletes the specified KV pair from the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance.

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails)* pThis | Pointer to the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance. |
| const char* key | Key in a KV pair of the dictionary type. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsDetails_Clear()

```
int OH_UdsDetails_Clear(OH_UdsDetails* pThis)
```

**Description**

Clears all data from the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance.

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails)* pThis | Pointer to the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsDetails_SetValue()

```
int OH_UdsDetails_SetValue(OH_UdsDetails* pThis, const char* key, const char* value)
```

**Description**

Adds a KV pair to an [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance.

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails)* pThis | Pointer to the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance. |
| const char* key | Key in a KV pair of the dictionary type. |
| const char* value | Value in a KV pair of the dictionary type. |

**Returns**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsDetails_GetValue()

```
const char* OH_UdsDetails_GetValue(const OH_UdsDetails* pThis, const char* key)
```

**Description**

Obtains the value of a specified key from an [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance.

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| const [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails)* pThis | Pointer to the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance. |
| const char* key | Key in a KV pair of the dictionary type. |

**Returns**

| Type | Description |
| --- | --- |
| const char* | Returns a pointer to the value of the dictionary type if the input parameters are valid; returns **nullptr** otherwise. |

#### OH_UdsDetails_GetAllKeys()

```
char** OH_UdsDetails_GetAllKeys(OH_UdsDetails* pThis, unsigned int* count)
```

**Description**

Obtains the result set of all keys from an [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance.

**Since**: 22

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails)* pThis | Pointer to the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance. |
| unsigned int* count | Pointer to the length of the result set. |

**Returns**

| Type | Description |
| --- | --- |
| char** | Returns a double pointer to the result set if the operation is successful; returns **nullptr** otherwise. When [OH_UdsDetails_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-uds-h#oh_udsdetails_destroy) is used to destroy the [OH_UdsDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsdetails) instance, the return value is also released. |

#### OH_UdsHtml_SetAuthPolicy()

```
int OH_UdsHtml_SetAuthPolicy(OH_UdsHtml* pThis, uint32_t authPolicy)
```

**Description**

Sets an authorization policy for an [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) instance.

This authorization policy takes effect only in drag scenarios.

**Since:** 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml)* pThis | Pointer to the [OH_UdsHtml](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udshtml) instance. |
| uint32_t authPolicy | URI authorization policy in drag scenarios. The default value is **READ** (read-only authorization), which takes effect only in scenarios such as the **img** tag. This policy is used only for a single record and has the highest priority. For details about the policy, see [Udmf_AuthPermission](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-uds-h#udmf_authpermission). |

**Return**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |

#### OH_UdsFileUri_SetAuthPolicy()

```
int OH_UdsFileUri_SetAuthPolicy(OH_UdsFileUri* pThis, uint32_t authPolicy)
```

**Description**

Sets an authorization policy for an [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) instance.

This authorization policy takes effect only in drag-and-drop scenarios and does not take effect in other scenarios.

**Since:** 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri)* pThis | Pointer to the [OH_UdsFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-oh-udsfileuri) instance. |
| uint32_t authPolicy | URI authorization policy in the drag scenario. The default value is **READ+WRITE+PERSIST**, which is used only for a single record and has the highest priority. For details about the policy, see [Udmf_AuthPermission](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-uds-h#udmf_authpermission). |

**Return**

| Type | Description |
| --- | --- |
| int | Result code. Returns **UDMF_E_OK** if the operation is successful. Returns **UDMF_E_INVALID_PARAM** if an invalid parameter is passed in. For details, see [Udmf_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-udmf-err-code-h#udmf_errcode). |
