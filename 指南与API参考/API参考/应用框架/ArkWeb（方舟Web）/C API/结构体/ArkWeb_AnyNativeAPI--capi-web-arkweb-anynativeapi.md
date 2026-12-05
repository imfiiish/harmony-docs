---
title: "ArkWeb_AnyNativeAPI"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-web-arkweb-anynativeapi
fileName: capi-web-arkweb-anynativeapi
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkWeb（方舟Web） > C API > 结构体"
updated: "2026-11-30 07:18:50"
---
# ArkWeb_AnyNativeAPI

```
typedef struct {...} ArkWeb_AnyNativeAPI
```

#### 概述

ArkWeb_AnyNativeAPI是ArkWeb Native API的基础结构体类型，用于统一表示通过[OH_ArkWeb_GetNativeAPI](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkweb-interface-h#oh_arkweb_getnativeapi)接口获取到的各类Native API结构体指针。该结构体包含一个size_t类型的size成员，用于记录当前结构体的大小。

**起始版本：** 12

**相关模块：** [Web](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-web)

**所在头文件：** [arkweb_interface.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-arkweb-interface-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| size_t size | 结构体对应的大小。 |
