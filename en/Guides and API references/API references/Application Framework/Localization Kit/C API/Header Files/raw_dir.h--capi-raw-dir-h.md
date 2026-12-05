---
title: "raw_dir.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-dir-h
fileName: capi-raw-dir-h
lang: en
section: "Guides and API references > API references > Application Framework > Localization Kit > C API > Header Files"
updated: "2026-12-02 11:56:39"
---
# raw_dir.h

#### Overview

Provides functions for rawfile directory operations, including iterating a directory, obtaining the number of files, obtaining file names, and closing a directory.

**File to include**: <rawfile/raw_dir.h>

**Library**: librawfile.z.so

**System capability**: SystemCapability.Global.ResourceManager

**Since**: 8

**Related module**: [rawfile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [RawDir](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-rawdir) | RawDir | Represents an opened rawfile directory object, which can be used to iterate the directory and the files in it. It is obtained through the [OH_ResourceManager_OpenRawDir](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_openrawdir) function, and must be closed and released by calling [OH_ResourceManager_CloseRawDir](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-dir-h#oh_resourcemanager_closerawdir) after use. |

#### Functions

| Name | Description |
| --- | --- |
| [const char *OH_ResourceManager_GetRawFileName(RawDir *rawDir, int index)](#oh_resourcemanager_getrawfilename) | Obtains the name of a file in the rawfile directory by index. When you need to iterate the rawfile directory, you can use this function together with [OH_ResourceManager_GetRawFileCount](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-dir-h#oh_resourcemanager_getrawfilecount) to iterate the directory in a loop. |
| [int OH_ResourceManager_GetRawFileCount(RawDir *rawDir)](#oh_resourcemanager_getrawfilecount) | Obtains the number of subdirectories and files in the rawfile directory. When you need to iterate the rawfile directory, you can use this function together with [OH_ResourceManager_GetRawFileName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-dir-h#oh_resourcemanager_getrawfilename) to iterate the directory in a loop. |
| [void OH_ResourceManager_CloseRawDir(RawDir *rawDir)](#oh_resourcemanager_closerawdir) | Closes an opened RawDir object and releases all related resources. After iterating the rawfile directory, you must call this function to close the directory and release resources. |

#### Function Description

#### OH_ResourceManager_GetRawFileName()

```
const char *OH_ResourceManager_GetRawFileName(RawDir *rawDir, int index)
```

**Description**

Obtains the name of a file in the rawfile directory by index. When you need to iterate the rawfile directory, you can use this function together with [OH_ResourceManager_GetRawFileCount](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-dir-h#oh_resourcemanager_getrawfilecount) to iterate the directory in a loop.

**Since**: 8

**Parameters**

| Name | Description |
| --- | --- |
| [RawDir](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-rawdir) *rawDir | Input parameter. Pointer to the RawDir object, obtained through [OH_ResourceManager_OpenRawDir](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_openrawdir). |
| int index | Input parameter. Index of the file in the rawfile directory. The value ranges from 0 to the total number of files minus 1. |

**Returns**

| Type | Description |
| --- | --- |
| const char * | Pointer to the file name string, which can be used as an input parameter of [OH_ResourceManager_OpenRawFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_openrawfile). NULL is returned on failure. Possible causes include rawDir being NULL, index being out of the valid range, or the directory being empty. After [OH_ResourceManager_CloseRawDir](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-dir-h#oh_resourcemanager_closerawdir) is called, this pointer is released at the same time. If you need to save the file name, copy the string content in a timely manner. |

**Reference**

[OH_ResourceManager_OpenRawFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_openrawfile)

#### OH_ResourceManager_GetRawFileCount()

```
int OH_ResourceManager_GetRawFileCount(RawDir *rawDir)
```

**Description**

Obtains the number of subdirectories and files in the rawfile directory. When you need to iterate the rawfile directory, you can use this function together with [OH_ResourceManager_GetRawFileName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-dir-h#oh_resourcemanager_getrawfilename) to iterate the directory in a loop.

**Since**: 8

**Parameters**

| Name | Description |
| --- | --- |
| [RawDir](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-rawdir) *rawDir | Input parameter. Pointer to the RawDir object, obtained through [OH_ResourceManager_OpenRawDir](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_openrawdir). |

**Returns**

| Type | Description |
| --- | --- |
| int | Number of rawfile subdirectories and files. Subdirectories and files in rawfile subdirectories are not counted recursively. Returns 0 if rawDir is NULL or the directory is empty. |

**Reference**

[OH_ResourceManager_GetRawFileName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-dir-h#oh_resourcemanager_getrawfilename)

#### OH_ResourceManager_CloseRawDir()

```
void OH_ResourceManager_CloseRawDir(RawDir *rawDir)
```

**Description**

Closes an opened RawDir object and releases all related resources. After iterating the rawfile directory, you must call this function to close the directory and release resources.

**Since**: 8

**Parameters**

| Name | Description |
| --- | --- |
| [RawDir](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-rawdir) *rawDir | Input parameter. Pointer to the RawDir object, obtained through [OH_ResourceManager_OpenRawDir](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_openrawdir). After the directory is closed, the pointer becomes invalid and cannot be used for other operations. |

**Reference**

[OH_ResourceManager_OpenRawDir](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-raw-file-manager-h#oh_resourcemanager_openrawdir)
