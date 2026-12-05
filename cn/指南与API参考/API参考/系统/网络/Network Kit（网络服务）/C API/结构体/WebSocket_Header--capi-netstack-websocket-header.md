---
title: "WebSocket_Header"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack-websocket-header
fileName: capi-netstack-websocket-header
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Network Kit（网络服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# WebSocket_Header

```
struct WebSocket_Header {...}
```

#### 概述

WebSocket客户端增加header的链表节点。

**起始版本：** 11

**相关模块：** [netstack](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack)

**所在头文件：** [net_websocket_type.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-net-websocket-type-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| const char *fieldName | header的字段名。 |
| const char *fieldValue | header的字段内容。 |
| struct [WebSocket_Header](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-netstack-websocket-header) *next | header链表的next指针。 |
