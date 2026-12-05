---
title: "NetworkBoost_MultiPathStateChange"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-multipath_statechange
fileName: network-boost-c-struct-multipath_statechange
lang: en
section: "Guides and API references > API references > System > Network > Network Boost Kit > C APIs > Structs"
updated: "2026-12-02 12:02:41"
---
# NetworkBoost_MultiPathStateChange

#### Overview

Defines multi-network concurrency status information, which is used to deliver notifications of multi-network concurrency status changes after the multi-network concurrency status change event callback is registered.

**Since:** 6.0.2(22)

**Related module:** [NetworkBoost](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview)

**Header file:** [network_boost_handover.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-files-handover)

#### Summary

#### Member Variables

| Variable | Description |
| --- | --- |
| [NetworkBoost_MultiPathState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_multipathstate) [multiPathState](#multipathstate) | Multi-network concurrency status. |
| [NetworkBoost_MultiPathChangeCause](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_multipathchangecause) [changeCause](#changecause) | Reason for a multi-network concurrency status change. |
| [NetworkBoost_NetHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_nethandle) [netHandle](#nethandle) | Network handle of the multi-network concurrency. |
| [NetworkBoost_PathState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_pathstate) [pathState](#pathstate) | Status of the data path other than the default path in multi-network concurrency. |
| [NetworkBoost_PathType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_pathtype) [pathType](#pathtype) | Type of the data path other than the default path in multi-network concurrency. |

#### Member Variable Description

#### multiPathState

```
NetworkBoost_MultiPathState NetworkBoost_MultiPathStateChange::multiPathState
```

**Description**

Multi-network concurrency status, including idle, establishing, established, and releasing.

#### changeCause

```
NetworkBoost_MultiPathChangeCause NetworkBoost_MultiPathStateChange::changeCause
```

**Description**

Reason for a multi-network concurrency status change, which is obtained when a status change occurs.

#### netHandle

```
NetworkBoost_NetHandle NetworkBoost_MultiPathStateChange::netHandle
```

**Description**

Network handle of the multi-network concurrency.

#### pathState

```
NetworkBoost_PathState NetworkBoost_MultiPathStateChange::pathState
```

**Description**

Status of the data path other than the default path in multi-network concurrency.

#### pathType

```
NetworkBoost_PathType NetworkBoost_MultiPathStateChange::pathType
```

**Description**

Type of the data path other than the default path in multi-network concurrency.
