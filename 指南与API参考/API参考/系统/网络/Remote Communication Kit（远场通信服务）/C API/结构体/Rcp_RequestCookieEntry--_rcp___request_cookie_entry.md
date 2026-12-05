---
title: "Rcp_RequestCookieEntry"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___request_cookie_entry
fileName: _rcp___request_cookie_entry
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Remote Communication Kit（远场通信服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# Rcp_RequestCookieEntry

#### 概述

描述请求的所有Cookie键值对。

**起始版本：** 5.0.0(12)

**相关模块：** [RemoteCommunication](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview)

**所在头文件：** [rcp.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/rcp_8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| char * [key](#key) | 请求Cookie键值对的键。 |
| char * [value](#value) | 请求Cookie键值对的值。 |
| struct [Rcp_RequestCookieEntry](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___request_cookie_entry) * [next](#next) | 链式存储。指向下一个[Rcp_RequestCookieEntry](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___request_cookie_entry)的指针。 |

#### 结构体成员变量说明

#### key

```
char* Rcp_RequestCookieEntry::key
```

**描述**

请求Cookie键值对的键。

#### next

```
struct Rcp_RequestCookieEntry* Rcp_RequestCookieEntry::next
```

**描述**

链式存储。指向下一个[Rcp_RequestCookieEntry](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___request_cookie_entry)的指针。

#### value

```
char* Rcp_RequestCookieEntry::value
```

**描述**

请求Cookie键值对的值。
