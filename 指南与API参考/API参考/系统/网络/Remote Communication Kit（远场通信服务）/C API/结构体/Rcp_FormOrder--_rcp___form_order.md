---
title: "Rcp_FormOrder"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___form_order
fileName: _rcp___form_order
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Remote Communication Kit（远场通信服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# Rcp_FormOrder

#### 概述

表单发送顺序。key数组的顺序代表表单顺序。

**起始版本：** 26.0.0

**相关模块：** [RemoteCommunication](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview)

**所在头文件：** [rcp.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/rcp_8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| const char * const *[keys](#keys) | 元素为key的数组。 |
| size_t [size](#size) | key的个数。 |

#### 结构体成员变量说明

#### keys

```
const char * const * Rcp_FormOrder::keys
```

**描述**

元素为key的数组。

#### size

```
size_t Rcp_FormOrder::size
```

**描述**

key的个数。
