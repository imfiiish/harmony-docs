---
title: "oh_environment.h"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-environment-h
fileName: capi-oh-environment-h
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Core File Kit（文件基础服务） > C API > 头文件"
updated: "2026-11-30 07:18:51"
---
# oh_environment.h

#### 概述

environment模块接口定义，使用environment提供的native接口，获取公共文件根目录的沙箱路径。

**引用文件：** <filemanagement/environment/oh_environment.h>

**库：** libohenvironment.so

**系统能力：** SystemCapability.FileManagement.File.Environment.FolderObtain

**设备行为差异**：

- 在API版本26.0.0及之后：该接口在PC/2in1和Tablet中可正常调用，在其他设备类型中返回801错误码。
- 在API版本26.0.0之前：该接口在PC/2in1可正常调用，在其他设备类型中返回801错误码。

**起始版本：** 12

**相关模块：** [Environment](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-environment)

#### 汇总

#### 函数

| 名称 | 描述 |
| --- | --- |
| [FileManagement_ErrCode OH_Environment_GetUserDownloadDir(char **result)](#oh_environment_getuserdownloaddir) | 获取Download根目录沙箱路径。 |
| [FileManagement_ErrCode OH_Environment_GetUserDesktopDir(char **result)](#oh_environment_getuserdesktopdir) | 获取Desktop根目录沙箱路径。 |
| [FileManagement_ErrCode OH_Environment_GetUserDocumentDir(char **result)](#oh_environment_getuserdocumentdir) | 获取Document根目录沙箱路径。 |

#### 函数说明

#### OH_Environment_GetUserDownloadDir()

```
FileManagement_ErrCode OH_Environment_GetUserDownloadDir(char **result)
```

**描述**

获取Download根目录沙箱路径。

**起始版本：** 12

**参数：**

| 参数项 | 描述 |
| --- | --- |
| char **result | Download根目录路径指针。请引用头文件malloc.h并使用free()进行资源释放。 |

**返回：**

| 类型 | 说明 |
| --- | --- |
| [FileManagement_ErrCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-error-code-h#filemanagement_errcode) | 返回FileManagement模块错误码[FileManagement_ErrCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-error-code-h#filemanagement_errcode)。 ERR_INVALID_PARAMETER 401 - Invalid input parameter, pointer is null. ERR_DEVICE_NOT_SUPPORTED 801 - Device not supported. ERR_ENOMEM 13900011 - Failed to apply for memory. |

#### OH_Environment_GetUserDesktopDir()

```
FileManagement_ErrCode OH_Environment_GetUserDesktopDir(char **result)
```

**描述**

获取Desktop根目录沙箱路径。

**起始版本：** 12

**参数：**

| 参数项 | 描述 |
| --- | --- |
| char **result | Desktop根目录路径指针。请引用头文件malloc.h并使用free()进行资源释放。 |

**返回：**

| 类型 | 说明 |
| --- | --- |
| [FileManagement_ErrCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-error-code-h#filemanagement_errcode) | 返回FileManagement模块错误码[FileManagement_ErrCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-error-code-h#filemanagement_errcode)。 ERR_INVALID_PARAMETER 401 - Invalid input parameter, pointer is null. ERR_DEVICE_NOT_SUPPORTED 801 - Device not supported. ERR_ENOMEM 13900011 - Failed to apply for memory. |

#### OH_Environment_GetUserDocumentDir()

```
FileManagement_ErrCode OH_Environment_GetUserDocumentDir(char **result)
```

**描述**

获取Document根目录沙箱路径。

**起始版本：** 12

**参数：**

| 参数项 | 描述 |
| --- | --- |
| char **result | Document根目录路径指针。请引用头文件malloc.h并使用free()进行资源释放。 |

**返回：**

| 类型 | 说明 |
| --- | --- |
| [FileManagement_ErrCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-error-code-h#filemanagement_errcode) | 返回FileManagement模块错误码[FileManagement_ErrCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-error-code-h#filemanagement_errcode)。 ERR_INVALID_PARAMETER 401 - Invalid input parameter, pointer is null. ERR_DEVICE_NOT_SUPPORTED 801 - Device not supported. ERR_ENOMEM 13900011 - Failed to apply for memory. |
