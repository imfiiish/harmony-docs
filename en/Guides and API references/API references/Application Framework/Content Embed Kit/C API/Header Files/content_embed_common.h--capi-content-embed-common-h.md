---
title: "content_embed_common.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-content-embed-common-h
fileName: capi-content-embed-common-h
lang: en
section: "Guides and API references > API references > Application Framework > Content Embed Kit > C API > Header Files"
updated: "2026-12-02 11:56:21"
---
# content_embed_common.h

#### Overview

Provides the error code definitions for the ContentEmbed module and the type enumeration descriptions for the capabilities supported by embedded documents.

**File to include**: <ContentEmbedKit/content_embed/content_embed_common.h>

**Library:** libcontent_embed_ndk.so

**System capability**: SystemCapability.ContentEmbed.ObjectEditor

**Since**: 24

**Related module:** [ContentEmbed](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed)

#### Summary

#### Enumerations

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [ContentEmbed_ErrorCode](#contentembed_errorcode) | ContentEmbed_ErrorCode | Defines the error codes of the Content Embed Kit. |
| [ContentEmbed_CapabilityCode](#contentembed_capabilitycode) | ContentEmbed_CapabilityCode | Enumerates the capabilities supported by embedded document objects. Multiple capability values can be combined using bit masks. |

#### Macros

| Name | Description |
| --- | --- |
| MAX_OEID_LENGTH (1 * 40) | Indicates the maximum string length of the object ID (OEID) of an embedded document. **Since**: 24 |

#### Enumeration Description

#### ContentEmbed_ErrorCode

```
enum ContentEmbed_ErrorCode
```

**Description**

Defines the error codes of the Content Embed Kit.

**Since**: 24

| Enum Item | Description |
| --- | --- |
| CE_ERR_OK = 0 | Operation succeeded. **Since:** 24 |
| CE_PERMISSION_DENIED = 201 | Permission verification failed. **Since:** 24 |
| CE_ERR_PARAM_INVALID = 401 | Invalid parameter. **Since:** 24 |
| CE_ERR_DEVICE_NOT_SUPPORTED = 801 | The current device does not support this feature. **Since:** 24 |
| CE_ERR_NULL_POINTER = 35300001 | A null pointer is returned, possibly due to memory allocation failure or an internal error. **Since:** 24 |
| CE_ERR_CLIENT_CALLBACK_NOT_REGISTERED = 35300002 | The client has not registered the corresponding callback. **Since:** 24 |
| CE_ERR_EXTENSION_ERROR = 35300003 | An unknown error occurred in the OE Extension. **Since:** 24 |
| CE_ERR_SYSTEM_ABNORMAL = 35300004 | The system service is abnormal, possibly because the service is not started, the connection is interrupted, or the permission is insufficient. **Since:** 24 |
| CE_ERR_STORAGE_OPERATION_FAILED = 35300005 | An operation related to the Storage object of the OE document failed. **Since:** 24 |
| CE_ERR_STREAM_OPERATION_FAILED = 35300006 | An operation related to the Stream object of the OE document failed. **Since:** 24 |
| CE_ERR_FILE_OPERATION_FAILED = 35300007 | A file operation failed, possibly because the file does not exist, the permission is insufficient, the path is incorrect, or the disk space is insufficient. **Since:** 24 |
| CE_ERR_IN_DLP_SANDBOX = 35300008 | The current application is running in a DLP sandbox environment, and the related features are not supported. **Since:** 24 |
| CE_ERR_IMAGE_PACKER_OPERATION_FAILED = 35300009 | The ImagePacker operation failed. **Since:** 24 |
| CE_ERR_CLIENT_CALLBACK_FAILED = 35300010 | An exception occurred while the callback registered by the client was being executed. **Since:** 24 |
| CE_ERR_EXTENSION_ABNORMAL_EXIT = 35300011 | The OE Extension exited unexpectedly. **Since:** 24 |
| CE_ERR_INVALID_LINKING_PATH = 35300012 | A file in a directory that is not allowed to be linked is linked, for example, a file in the application sandbox directory. **Since:** 24 |
| CE_ERR_CONNECT_LIMIT_EXCEED = 35300013 | The current OE Extension connections exceed the limit. **Since:** 24 |
| CE_ERR_FILE_NOT_GRANT = 35300014 | The current file is not authorized. **Since:** 24 |
| CE_ERR_DISK_FULL = 35300015 | The current disk space is insufficient. **Since:** 24 |
| CE_ERR_EXTENSION_NOT_SUPPORT = 35300016 | The current OE Extension does not support this capability. **Since:** 24 |

#### ContentEmbed_CapabilityCode

```
enum ContentEmbed_CapabilityCode
```

**Description**

Enumerates the functions supported by embedded document objects. Multiple capability values can be combined using bit masks.

**Since**: 24

| Enum Item | Description |
| --- | --- |
| CE_CAPABILITY_SUPPORT_SNAPSHOT = 1 << 0 | Indicates that the snapshot image of an OE document can be obtained. **Since**: 24 |
| CE_CAPABILITY_SUPPORT_DO_EDIT = 1 << 1 | Indicates that the OE document can be edited. **Since**: 24 |
