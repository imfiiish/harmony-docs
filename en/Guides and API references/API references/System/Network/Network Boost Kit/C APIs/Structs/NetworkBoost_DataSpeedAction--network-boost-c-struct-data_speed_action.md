---
title: "NetworkBoost_DataSpeedAction"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-struct-data_speed_action
fileName: network-boost-c-struct-data_speed_action
lang: en
section: "Guides and API references > API references > System > Network > Network Boost Kit > C APIs > Structs"
updated: "2026-12-02 12:02:19"
---
# NetworkBoost_DataSpeedAction

#### Overview

Defines the recommended packet transmission rate. This struct is used in the network acceleration module when the system needs to provide customized uplink and downlink bandwidth suggestions for a specific app.

**Since:** 5.1.0(18)

**Related module:** [NetworkBoost](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview)

**Header file:** [network_boost_handover.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-files-handover)

#### Summary

#### Member Variables

| Variable | Description |
| --- | --- |
| [NetworkBoost_DataSpeedSimpleAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/network-boost-c-overview#networkboost_dataspeedsimpleaction-1) [dataSpeedSimpleAction](#dataspeedsimpleaction) | Simple suggested packet transmission policy. It represents the recommended packet transmission policy for an app in the current network environment, guiding the app to optimize its data transmission behavior. |
| uint64_t [linkUpBandwidth](#linkupbandwidth) | Uplink bandwidth, in bit/s. It represents the uplink bandwidth capacity of the device's current network connection, supporting evaluation of upload speed and resource allocation. |
| uint64_t [linkDownBandwidth](#linkdownbandwidth) | Downlink bandwidth, in bit/s. It represents the downlink bandwidth capacity of the device's current network connection, supporting evaluation of download speed and resource allocation. |

#### Member Variable Description

#### dataSpeedSimpleAction

```
NetworkBoost_DataSpeedSimpleAction NetworkBoost_DataSpeedAction::dataSpeedSimpleAction
```

**Description**

Simple suggested packet transmission policy.

#### linkDownBandwidth

```
uint64_t NetworkBoost_DataSpeedAction::linkDownBandwidth
```

**Description**

Downlink bandwidth.

#### linkUpBandwidth

```
uint64_t NetworkBoost_DataSpeedAction::linkUpBandwidth
```

**Description**

Uplink bandwidth.
