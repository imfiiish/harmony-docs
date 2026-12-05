---
title: "Rcp_QuicStreamData"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___quic_stream_data
fileName: _rcp___quic_stream_data
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Rcp_QuicStreamData

#### Overview

Storage structure used to receive streaming data in a QUIC connection.

**Since:** 26.0.0

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp_quic.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_quic_h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [Rcp_QuicIoVec](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___quic_io_vec) *[iov](#iov) | Pointer to the [Rcp_QuicIoVec](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___quic_io_vec) struct array. |
| uint32_t [iovLen](#iovlen) | Length of the [Rcp_QuicIoVec](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___quic_io_vec) struct array. |
| bool [fin](#fin) | Indicates whether the data is the last data for streaming transmission. The value **true** indicates yes, and **false** indicates no. |

#### Struct Member Variable Description

#### iov

```
Rcp_QuicIoVec* Rcp_QuicStreamData::iov
```

**Description**

Pointer to the [Rcp_QuicIoVec](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___quic_io_vec) struct array.

#### iovLen

```
uint32_t Rcp_QuicStreamData::iovLen
```

**Description**

Length of the [Rcp_QuicIoVec](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___quic_io_vec) struct array.

#### fin

```
bool Rcp_QuicStreamData::fin
```

**Description**

Indicates whether the data is the last data for streaming transmission. The value **true** indicates yes, and **false** indicates no.
