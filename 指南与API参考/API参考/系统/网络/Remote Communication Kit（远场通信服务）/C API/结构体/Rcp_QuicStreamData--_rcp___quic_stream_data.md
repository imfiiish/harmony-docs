---
title: "Rcp_QuicStreamData"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___quic_stream_data
fileName: _rcp___quic_stream_data
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Remote Communication Kit（远场通信服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# Rcp_QuicStreamData

#### 概述

quic连接中用于接收流式数据的存储结构。

**起始版本：** 26.0.0

**相关模块：** [RemoteCommunication](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview)

**所在头文件：** [rcp_quic.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/rcp_quic_h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [Rcp_QuicIoVec](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___quic_io_vec) *[iov](#iov) | 指向[Rcp_QuicIoVec](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___quic_io_vec)结构体数组的指针。 |
| uint32_t [iovLen](#iovlen) | [Rcp_QuicIoVec](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___quic_io_vec)结构体数组的长度。 |
| bool [fin](#fin) | 标记是否为流式传输的最后数据。true表示是流式传输的最后数据，false表示不是流式传输的最后数据。 |

#### 结构体成员变量说明

#### iov

```
Rcp_QuicIoVec* Rcp_QuicStreamData::iov
```

**描述**

指向[Rcp_QuicIoVec](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___quic_io_vec)结构体数组的指针。

#### iovLen

```
uint32_t Rcp_QuicStreamData::iovLen
```

**描述**

[Rcp_QuicIoVec](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___quic_io_vec)结构体数组的长度。

#### fin

```
bool Rcp_QuicStreamData::fin
```

**描述**

标记是否为流式传输的最后数据。true表示是流式传输的最后数据，false表示不是流式传输的最后数据。
