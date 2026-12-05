---
title: "Rcp_QuicSlist"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___quic_slist
fileName: _rcp___quic_slist
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Remote Communication Kit（远场通信服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# Rcp_QuicSlist

#### 概述

链表数据结构。

**起始版本：** 26.0.0

**相关模块：** [RemoteCommunication](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview)

**所在头文件：** [rcp_quic.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/rcp_quic_h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| char *[data](#data) | 字符串数据内容指针。 |
| struct [Rcp_QuicSlist *](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___quic_slist) [next](#next) | 下一个数据内容节点指针。 |

#### 结构体成员变量说明

#### data

```
char* Rcp_QuicSlist::data
```

**描述**

字符串数据内容指针。

#### next

```
struct Rcp_QuicSlist *Rcp_QuicSlist::next
```

**描述**

下一个数据内容节点指针。
