---
title: "Rcp_HeaderEntry"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___header_entry
fileName: _rcp___header_entry
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Remote Communication Kit（远场通信服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# Rcp_HeaderEntry

#### 概述

请求或响应的标头的所有键值对。

**起始版本：** 5.0.0(12)

**相关模块：** [RemoteCommunication](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview)

**所在头文件：** [rcp.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/rcp_8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| char * [key](#key) | 键。如果用户希望使用自定义的content-type覆盖系统原有的content-type，键必须使用小写的“content-type”。 |
| [Rcp_HeaderValue](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___header_value) * [value](#value) | 值。 |
| struct [Rcp_HeaderEntry](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___header_entry) * [next](#next) | 链式存储。指向下一个键值对[Rcp_HeaderEntry](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___header_entry)。 |

#### 结构体成员变量说明

#### key

```
char* Rcp_HeaderEntry::key
```

**描述**

键。如果用户希望使用自定义的content-type覆盖系统原有的content-type，键必须使用小写的“content-type”。

#### next

```
struct Rcp_HeaderEntry* Rcp_HeaderEntry::next
```

**描述**

链式存储。指向下一个键值对[Rcp_HeaderEntry](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___header_entry)。

#### value

```
Rcp_HeaderValue* Rcp_HeaderEntry::value
```

**描述**

标头键值对的值。
