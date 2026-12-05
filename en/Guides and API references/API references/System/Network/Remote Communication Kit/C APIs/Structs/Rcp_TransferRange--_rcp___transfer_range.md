---
title: "Rcp_TransferRange"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___transfer_range
fileName: _rcp___transfer_range
lang: en
section: "Guides and API references > API references > System > Network > Remote Communication Kit > C APIs > Structs"
updated: "2026-12-02 12:02:42"
---
# Rcp_TransferRange

#### Overview

HTTP transmission range. This configuration will be converted into the HTTP Range header. An HTTP request with such a header requires the server to return only a part of the HTTP response.

**Since:** 5.0.0(12)

**Related module:** [RemoteCommunication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-overview)

**Header file:** [rcp.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/rcp_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int64_t [from](#from) | Transfer start point. |
| bool [hasZeroFrom](#haszerofrom) | Indicates whether to start from zero. The options are **true** (yes) and **false** (no). The default value is **false**. |
| int64_t [to](#to) | Transfer end point. |
| bool [hasZeroTo](#haszeroto) | Indicates whether to end with zero. The options are **true** (yes) and **false** (no). The default value is **false**. |
| struct [Rcp_TransferRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___transfer_range) * [next](#next) | Pointer to the next [Rcp_TransferRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___transfer_range) in the data chain. |

#### Struct Member Variable Description

#### from

```
int64_t Rcp_TransferRange::from
```

**Description**

Transfer start point.

#### hasZeroFrom

```
bool Rcp_TransferRange::hasZeroFrom
```

**Description**

Indicates whether the range starts from zero. The options are **true** (yes) and **false** (no). The default value is **false**.

#### hasZeroTo

```
bool Rcp_TransferRange::hasZeroTo
```

**Description**

Indicates whether to end with zero. The options are **true** (yes) and **false** (no). The default value is **false**.

#### next

```
struct Rcp_TransferRange* Rcp_TransferRange::next
```

**Description**

Pointer to the next [Rcp_TransferRange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_rcp___transfer_range) in the data chain.

#### to

```
int64_t Rcp_TransferRange::to
```

**Description**

Transfer end point.
