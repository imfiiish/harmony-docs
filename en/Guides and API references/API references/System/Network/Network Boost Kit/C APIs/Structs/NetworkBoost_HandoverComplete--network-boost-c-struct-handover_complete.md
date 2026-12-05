---
title: "NetworkBoost_HandoverComplete"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-handover_complete
fileName: network-boost-c-struct-handover_complete
lang: en
section: "Guides and API references > API references > System > Network > Network Boost Kit > C APIs > Structs"
updated: "2026-12-02 12:02:20"
---
# NetworkBoost_HandoverComplete

#### Overview

Defines the information about the end of network handover.

**Since:** 5.1.0(18)

**Related module:** [NetworkBoost](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview)

**Header file:** [network_boost_handover.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-files-handover)

#### Summary

#### Member Variables

| Variable | Description |
| --- | --- |
| [NetworkBoost_ErrorResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_errorresult-1) [result](#result) | Network handover result. |
| bool [handoverContinue](#handovercontinue) | Indicates whether to wait for the **HandoverComplete** message. If there are more than two paths, multiple **HandoverComplete** messages may be received. **true**: There will be more links to be activated and a subsequent **HandoverComplete** message will be sent when multiple target networks exist. **false**: This is already the last **HandoverComplete** message and the handover process ends. |
| uint32_t [oldPathLifetime](#oldpathlifetime) | Remaining lifetime of the old link, in seconds. The value can be any positive integer or **0**. |
| [NetworkBoost_DataSpeedAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-data_speed_action) [oldDataSpeedAction](#olddataspeedaction) | Recommended packet transmission rate for the link before handover. |
| bool [pathTypeChanged](#pathtypechanged) | Indicates whether the types of the old and new links are different. The value **true** indicates yes (for example, between Wi-Fi and cellular network), and **false** indicates no. |
| [NetworkBoost_NetHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-net_handle) [newNetHandle](#newnethandle) | Network handle information of the link after handover. |
| [NetworkBoost_ReEstAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_reestaction-1) [reEstAction](#reestaction) | Link re-establishment type. |
| [NetworkBoost_DataSpeedAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-data_speed_action) [newDataSpeedAction](#newdataspeedaction) | Recommended packet transmission rate for the link after handover. |

#### Member Variable Description

#### handoverContinue

```
bool NetworkBoost_HandoverComplete::handoverContinue
```

**Description**

Indicates whether to wait for the **HandoverComplete** message. If there are more than two paths, multiple **HandoverComplete** messages may be received.

**true**: There will be more links to be activated and a subsequent **HandoverComplete** message will be sent when multiple target networks exist.

**false**: This is already the last **HandoverComplete** message and the handover process ends.

#### newDataSpeedAction

```
NetworkBoost_DataSpeedAction NetworkBoost_HandoverComplete::newDataSpeedAction
```

**Description**

Recommended packet transmission rate for the link after handover.

#### newNetHandle

```
NetworkBoost_NetHandle NetworkBoost_HandoverComplete::newNetHandle
```

**Description**

Network handle information of the link after handover.

#### oldDataSpeedAction

```
NetworkBoost_DataSpeedAction NetworkBoost_HandoverComplete::oldDataSpeedAction
```

**Description**

Recommended packet transmission rate for the link before handover.

#### oldPathLifetime

```
uint32_t NetworkBoost_HandoverComplete::oldPathLifetime
```

**Description**

Remaining lifetime of the old link, in seconds. The value can be any positive integer or **0**.

#### pathTypeChanged

```
bool NetworkBoost_HandoverComplete::pathTypeChanged
```

**Description**

Indicates whether the types of the old and new links are different. The value **true** indicates yes (for example, between Wi-Fi and cellular network), and **false** indicates no.

#### reEstAction

```
NetworkBoost_ReEstAction NetworkBoost_HandoverComplete::reEstAction
```

**Description**

Link re-establishment type.

#### result

```
NetworkBoost_ErrorResult NetworkBoost_HandoverComplete::result
```

**Description**

Network handover result.
