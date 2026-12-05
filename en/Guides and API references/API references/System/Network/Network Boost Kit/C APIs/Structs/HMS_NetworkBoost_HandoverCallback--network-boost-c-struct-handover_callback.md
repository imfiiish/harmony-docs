---
title: "HMS_NetworkBoost_HandoverCallback"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-handover_callback
fileName: network-boost-c-struct-handover_callback
lang: en
section: "Guides and API references > API references > System > Network > Network Boost Kit > C APIs > Structs"
updated: "2026-12-02 12:02:07"
---
# HMS_NetworkBoost_HandoverCallback

#### Overview

Callback used to return the details about the start and end of a network handover.

**Since:** 5.1.0(18)

**Related module:** [NetworkBoost](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview)

**Header file:** [network_boost_handover.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-files-handover)

#### Summary

#### Member Variables

| Variable | Description |
| --- | --- |
| [HMS_NetworkBoost_OnHandoverStart](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#hms_networkboost_onhandoverstart) [onNetworkHandoverStart](#onnetworkhandoverstart) | Defines the callback triggered when the network handover starts. |
| [HMS_NetworkBoost_OnHandoverComplete](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#hms_networkboost_onhandovercomplete) [onNetworkHandoverComplete](#onnetworkhandovercomplete) | Defines the callback triggered when the network handover ends. |

#### Member Variable Description

#### onNetworkHandoverStart

```
HMS_NetworkBoost_OnHandoverStart HMS_NetworkBoost_HandoverCallback::onNetworkHandoverStart
```

**Description**

Defines the callback triggered when the network handover starts.

#### onNetworkHandoverComplete

```
HMS_NetworkBoost_OnHandoverComplete HMS_NetworkBoost_HandoverCallback::onNetworkHandoverComplete
```

**Description**

Defines the callback triggered when the network handover ends.
