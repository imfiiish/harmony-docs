---
title: "Rcp_Urls"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___urls
fileName: _rcp___urls
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Remote Communication Kit（远场通信服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# Rcp_Urls

#### 概述

URLs，用于确定主机是否正在使用代理。

**起始版本：** 5.0.0(12)

**相关模块：** [RemoteCommunication](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview)

**所在头文件：** [rcp.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/rcp_8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| const char * [url](#url) | 匹配的URL。 |
| struct [Rcp_Urls](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___urls) * [next](#next) | 链式存储。指向下一个[Rcp_Urls](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___urls)的指针。 |

#### 结构体成员变量说明

#### next

```
struct Rcp_Urls* Rcp_Urls::next
```

**描述**

链式存储。指向下一个[Rcp_Urls](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___urls)的指针。

#### url

```
const char* Rcp_Urls::url
```

**描述**

匹配的URL。
