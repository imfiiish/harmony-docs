---
title: "oh_fileio.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-fileio-h
fileName: capi-oh-fileio-h
lang: en
section: "Guides and API references > API references > Application Framework > Core File Kit > C APIs > Header Files"
updated: "2026-12-02 11:56:55"
---
# oh_fileio.h

#### Overview

Defines the native APIs used to obtain the location of a file.

**File to include**: <filemanagement/fileio/oh_fileio.h>

**Library**: libohfileio.so

**System capability**: SystemCapability.FileManagement.File.FileIO

**Since**: 12

**Related module**: [FileIO](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-fileio)

#### Summary

#### Enums

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [FileIO_FileLocation](#fileio_filelocation) | FileIO_FileLocation | Enumerates the file locations. |

#### Functions

| Name | Description |
| --- | --- |
| [FileManagement_ErrCode OH_FileIO_GetFileLocation(char *uri, int uriLength, FileIO_FileLocation *location)](#oh_fileio_getfilelocation) | Obtains the location of a file. |

#### Enum Description

#### FileIO_FileLocation

```
enum FileIO_FileLocation
```

**Description**

Enumerates the file locations.

**Since**: 12

| Enum Item | Description |
| --- | --- |
| LOCAL = 1 | The file is stored on the local device. |
| CLOUD = 2 | The file is stored on the cloud. |
| LOCAL_AND_CLOUD = 3 | The file is stored on the local device and cloud. |

#### Function Description

#### OH_FileIO_GetFileLocation()

```
FileManagement_ErrCode OH_FileIO_GetFileLocation(char *uri, int uriLength, FileIO_FileLocation *location)
```

**Description**

Obtains the location of a file.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| char *uri | Pointer to the URI of the file. |
| int uriLength | Length of the URI. |
| [FileIO_FileLocation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-fileio-h#fileio_filelocation) *location | Pointer to the location of the file obtained. |

**Returns**

| Type | Description |
| --- | --- |
| [FileManagement_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-error-code-h#filemanagement_errcode) | Returns the FileManagement module error code [FileManagement_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-error-code-h#filemanagement_errcode). 401 - Invalid input parameter, pointer is null. ERR_ENOENT 13900002 - No such file or directory. ERR_ENOMEM 13900011 - Failed to apply for memory. |
