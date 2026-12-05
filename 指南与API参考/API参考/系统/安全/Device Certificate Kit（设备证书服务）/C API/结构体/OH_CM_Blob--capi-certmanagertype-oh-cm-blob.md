---
title: "OH_CM_Blob"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-certmanagertype-oh-cm-blob
fileName: capi-certmanagertype-oh-cm-blob
lang: cn
section: "指南与API参考 > API参考 > 系统 > 安全 > Device Certificate Kit（设备证书服务） > C API > 结构体"
updated: "2026-11-30 07:25:57"
---
# OH_CM_Blob

```
typedef struct {...} OH_CM_Blob
```

#### 概述

定义存放数据的结构体类型。

**起始版本：** 22

**相关模块：** [CertManagerType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-certmanagertype)

**所在头文件：** [cm_native_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-cm-native-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t size | 数据大小。单位：Byte。 |
| uint8_t *data | 指向数据内存的指针。 |
