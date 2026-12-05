---
title: "oh_fileio.h"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-fileio-h
fileName: capi-oh-fileio-h
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Core File Kit（文件基础服务） > C API > 头文件"
updated: "2026-11-30 07:19:40"
---
# oh_fileio.h

#### 概述

fileio模块接口定义，提供获取文件存储位置的native接口。

**引用文件：** <filemanagement/fileio/oh_fileio.h>

**库：** libohfileio.so

**系统能力：** SystemCapability.FileManagement.File.FileIO

**起始版本：** 12

**相关模块：** [FileIO](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-fileio)

#### 汇总

#### 枚举

| 名称 | typedef关键字 | 描述 |
| --- | --- | --- |
| [FileIO_FileLocation](#fileio_filelocation) | FileIO_FileLocation | 文件存储位置枚举值。 |

#### 函数

| 名称 | 描述 |
| --- | --- |
| [FileManagement_ErrCode OH_FileIO_GetFileLocation(char *uri, int uriLength, FileIO_FileLocation *location)](#oh_fileio_getfilelocation) | 获取文件存储位置。 |

#### 枚举类型说明

#### FileIO_FileLocation

```
enum FileIO_FileLocation
```

**描述**

文件存储位置枚举值。

**起始版本：** 12

| 枚举项 | 描述 |
| --- | --- |
| LOCAL = 1 | 文件存储于本地。 |
| CLOUD = 2 | 文件存储于云侧。 |
| LOCAL_AND_CLOUD = 3 | 文件存储于本地及云侧。 |

#### 函数说明

#### OH_FileIO_GetFileLocation()

```
FileManagement_ErrCode OH_FileIO_GetFileLocation(char *uri, int uriLength, FileIO_FileLocation *location)
```

**描述**

获取文件存储位置。

**起始版本：** 12

**参数：**

| 参数项 | 描述 |
| --- | --- |
| char *uri | 指向入参uri的指针。 |
| int uriLength | 入参uri字符串的长度。 |
| [FileIO_FileLocation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-fileio-h#fileio_filelocation) *location | 输出文件存储位置的指针。 |

**返回：**

| 类型 | 说明 |
| --- | --- |
| [FileManagement_ErrCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-error-code-h#filemanagement_errcode) | 返回FileManagement模块错误码[FileManagement_ErrCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-error-code-h#filemanagement_errcode)。 401 - Invalid input parameter, pointer is null. ERR_ENOENT 13900002 - No such file or directory. ERR_ENOMEM 13900011 - Failed to apply for memory. |
