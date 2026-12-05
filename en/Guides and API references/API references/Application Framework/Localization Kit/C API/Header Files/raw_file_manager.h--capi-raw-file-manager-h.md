---
title: "raw_file_manager.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h
fileName: capi-raw-file-manager-h
lang: en
section: "Guides and API references > API references > Application Framework > Localization Kit > C API > Header Files"
updated: "2026-12-02 11:57:10"
---
# raw_file_manager.h

#### Overview

This module can be used to create and release NativeResourceManager objects, and open rawfile files and directories.

**File to include**: <rawfile/raw_file_manager.h>

**Library**: librawfile.z.so

**System capability**: SystemCapability.Global.ResourceManager

**Since**: 8

**Related module**: [rawfile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) | NativeResourceManager | Represents the ResourceManager object on the native layer. NativeResourceManager encapsulates the native implementation of the JavaScript ResourceManager and can be obtained through the [OH_ResourceManager_InitNativeResourceManager()](#oh_resourcemanager_initnativeresourcemanager) function. |

#### Functions

| Name | Description |
| --- | --- |
| [NativeResourceManager *OH_ResourceManager_InitNativeResourceManager(napi_env env, napi_value jsResMgr)](#oh_resourcemanager_initnativeresourcemanager) | Initializes the NativeResourceManager object. |
| [void OH_ResourceManager_ReleaseNativeResourceManager(NativeResourceManager *resMgr)](#oh_resourcemanager_releasenativeresourcemanager) | Releases the NativeResourceManager object and its associated resources. |
| [RawDir *OH_ResourceManager_OpenRawDir(const NativeResourceManager *mgr, const char *dirName)](#oh_resourcemanager_openrawdir) | Opens a rawfile directory. |
| [RawFile *OH_ResourceManager_OpenRawFile(const NativeResourceManager *mgr, const char *fileName)](#oh_resourcemanager_openrawfile) | Opens a rawfile and returns a RawFile object for reading the rawfile content. |
| [RawFile64 *OH_ResourceManager_OpenRawFile64(const NativeResourceManager *mgr, const char *fileName)](#oh_resourcemanager_openrawfile64) | Opens a rawfile and returns a RawFile object for reading the rawfile content. Files larger than 2 GB are supported. |
| [bool OH_ResourceManager_IsRawDir(const NativeResourceManager *mgr, const char *path)](#oh_resourcemanager_israwdir) | Determines whether the specified path is a subdirectory of a rawfile. Used to determine whether the corresponding path is a directory before traversing the directory, or whether the corresponding path is a file before opening the file. |

#### Function Description

#### OH_ResourceManager_InitNativeResourceManager()

```
NativeResourceManager *OH_ResourceManager_InitNativeResourceManager(napi_env env, napi_value jsResMgr)
```

**Description**

Initializes a NativeResourceManager object.

**Since**: 8

**Parameters**

| Name | Description |
| --- | --- |
| napi_env env | Input parameter. Pointer to the JavaScript Native Interface (napi) environment. |
| napi_value jsResMgr | Input parameter. Reference to the JavaScript ResourceManager object. |

**Returns**

| Type | Description |
| --- | --- |
| [NativeResourceManager *](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) | Returns a pointer to the NativeResourceManager object. If initialization fails, NULL is returned, possibly because the env or jsResMgr parameter is invalid. The memory of this pointer is allocated by this function. After use, you must call [OH_ResourceManager_ReleaseNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_releasenativeresourcemanager) to release it. |

#### OH_ResourceManager_ReleaseNativeResourceManager()

```
void OH_ResourceManager_ReleaseNativeResourceManager(NativeResourceManager *resMgr)
```

**Description**

Releases a NativeResourceManager object and its associated resources.

**Since**: 8

**Parameters**

| Name | Description |
| --- | --- |
| [NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *resMgr | Input parameter. Pointer to the NativeResourceManager object to be released. After release, the resMgr pointer becomes invalid and cannot be used for other operations. |

#### OH_ResourceManager_OpenRawDir()

```
RawDir *OH_ResourceManager_OpenRawDir(const NativeResourceManager *mgr, const char *dirName)
```

**Description**

Opens a rawfile directory.

**Since**: 8

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object. |
| const char *dirName | Input parameter. Path of the directory to be opened. The path is relative to the rawfile root directory, for example, "images/icons". An empty string indicates opening the rawfile root directory. |

**Returns**

| Type | Description |
| --- | --- |
| [RawDir *](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-rawdir) | Returns a pointer to the RawDir object. If the call fails or mgr is null, NULL is returned. After use, you must call [OH_ResourceManager_CloseRawDir](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-dir-h#oh_resourcemanager_closerawdir) to release it. |

**Reference**

[OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager)

[OH_ResourceManager_CloseRawDir](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-dir-h#oh_resourcemanager_closerawdir)

#### OH_ResourceManager_OpenRawFile()

```
RawFile *OH_ResourceManager_OpenRawFile(const NativeResourceManager *mgr, const char *fileName)
```

**Description**

Opens a rawfile and returns a RawFile object for reading the file content.

**Since**: 8

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object. |
| const char *fileName | Input parameter. Path of the file to be opened, relative to the root directory of the rawfile, for example, "images/icons/1.png". |

**Returns**

| Type | Description |
| --- | --- |
| [RawFile *](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-rawfile) | Returns a pointer to the RawFile object. If the call fails or the input parameter is null, NULL is returned. After use, you must call [OH_ResourceManager_CloseRawFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-h#oh_resourcemanager_closerawfile) to release it. |

**Reference**

[OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager)

[OH_ResourceManager_CloseRawFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-h#oh_resourcemanager_closerawfile)

#### OH_ResourceManager_OpenRawFile64()

```
RawFile64 *OH_ResourceManager_OpenRawFile64(const NativeResourceManager *mgr, const char *fileName)
```

**Description**

Opens a rawfile and returns a RawFile object for reading the file content. Files larger than 2 GB are supported.

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object. |
| const char *fileName | Input parameter. Path of the file to be opened, relative to the root directory of the rawfile, for example, "images/icons/1.png". |

**Returns**

| Type | Description |
| --- | --- |
| [RawFile64 *](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-rawfile64) | Returns a pointer to the RawFile object. If the call fails or the input parameter is null, NULL is returned. After use, you must call [OH_ResourceManager_CloseRawFile64](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-h#oh_resourcemanager_closerawfile64) to release it. |

**Reference**

[OH_ResourceManager_InitNativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_initnativeresourcemanager)

[OH_ResourceManager_CloseRawFile64](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-h#oh_resourcemanager_closerawfile64)

#### OH_ResourceManager_IsRawDir()

```
bool OH_ResourceManager_IsRawDir(const NativeResourceManager *mgr, const char *path)
```

**Description**

Determines whether the specified path is a subdirectory of a rawfile. It is used to determine whether the corresponding path is a directory before traversing a directory, or whether the corresponding path is a file before opening a file.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [const NativeResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-nativeresourcemanager) *mgr | Input parameter. Pointer to the NativeResourceManager object. |
| const char *path | Path to be determined. Path relative to the root directory of the rawfile, for example, "images/icons". |

**Returns**

| Type | Description |
| --- | --- |
| bool | **true** if the path is a subdirectory in the **rawfile** directory; **false** otherwise. |
