---
title: "FileShare_PolicyInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-fileshare-fileshare-policyinfo
fileName: capi-fileshare-fileshare-policyinfo
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Core File Kit（文件基础服务） > C API > 结构体"
updated: "2026-11-30 07:19:17"
---
# FileShare_PolicyInfo

```
typedef struct FileShare_PolicyInfo {...} FileShare_PolicyInfo
```

#### 概述

需要授予或激活URI访问权限的策略信息，用于描述跨应用文件共享场景中的目标URI和访问模式。

**起始版本：** 12

**相关模块：** [fileShare](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-fileshare)

**所在头文件：** [oh_file_share.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-file-share-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| char *uri | 需要授予或激活访问权限的URI，需符合系统URI格式规范。 |
| unsigned int length | uri指向字符串的字节长度，不包含字符串结束符'\0'。 |
| unsigned int operationMode | 授予或激活权限的URI访问模式。READ_MODE表示读取权限，WRITE_MODE表示写入权限。 示例：FileShare_OperationMode.READ_MODE 或者 FileShare_OperationMode.READ_MODE\|FileShare_OperationMode.WRITE_MODE。 |
