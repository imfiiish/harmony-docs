---
title: "Rcp_CookieAttributeEntry"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___cookie_attribute_entry
fileName: _rcp___cookie_attribute_entry
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Remote Communication Kit（远场通信服务） > C API > 结构体"
updated: "2026-11-30 07:26:29"
---
# Rcp_CookieAttributeEntry

#### 概述

响应Cookie属性条目。

**起始版本：** 5.0.0(12)

**相关模块：** [RemoteCommunication](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview)

**所在头文件：** [rcp.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/rcp_8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| const char * [key](#key) | 键。 |
| const char * [value](#value) | 值。 |
| struct [Rcp_CookieAttributeEntry](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___cookie_attribute_entry) * [next](#next) | 链式存储。指向下一个[Rcp_CookieAttributeEntry](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___cookie_attribute_entry)的指针。 |

#### 结构体成员变量说明

#### key

```
const char* Rcp_CookieAttributeEntry::key
```

**描述**

键。

#### next

```
struct Rcp_CookieAttributeEntry* Rcp_CookieAttributeEntry::next
```

**描述**

链式存储。指向下一个[Rcp_CookieAttributeEntry](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___cookie_attribute_entry)的指针。

#### value

```
const char* Rcp_CookieAttributeEntry::value
```

**描述**

值。
