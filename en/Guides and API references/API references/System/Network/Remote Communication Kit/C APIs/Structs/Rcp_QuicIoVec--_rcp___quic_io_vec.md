---
title: "Rcp_QuicIoVec"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___quic_io_vec
fileName: _rcp___quic_io_vec
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Rcp_QuicIoVec

#### Overview

Data structure used to store binary content.

**Since:** 26.0.0

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp_quic.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_quic_h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint8_t *[data](#data) | Pointer to the data content. |
| uint64_t [length](#length) | Data content length. |

#### Struct Member Variable Description

#### data

```
uint8_t* Rcp_QuicIoVec::data
```

**Description**

Pointer to the data content.

#### length

```
uint64_t Rcp_QuicIoVec::length
```

**Description**

Data content length.
