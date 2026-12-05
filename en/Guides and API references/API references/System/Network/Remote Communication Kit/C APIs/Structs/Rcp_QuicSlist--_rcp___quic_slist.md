---
title: "Rcp_QuicSlist"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___quic_slist
fileName: _rcp___quic_slist
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Rcp_QuicSlist

#### Overview

Data structure of linked list data.

**Since:** 26.0.0

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp_quic.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_quic_h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| char *[data](#data) | Pointer to the string data content. |
| struct [Rcp_QuicSlist *](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___quic_slist) [next](#next) | Pointer to the next data content node. |

#### Struct Member Variable Description

#### data

```
char* Rcp_QuicSlist::data
```

**Description**

Pointer to the string data content.

#### next

```
struct Rcp_QuicSlist *Rcp_QuicSlist::next
```

**Description**

Pointer to the next data content node.
