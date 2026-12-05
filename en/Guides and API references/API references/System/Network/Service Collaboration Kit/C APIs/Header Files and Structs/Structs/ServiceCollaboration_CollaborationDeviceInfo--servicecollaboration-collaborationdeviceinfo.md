---
title: "ServiceCollaboration_CollaborationDeviceInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-collaborationdeviceinfo
fileName: servicecollaboration-collaborationdeviceinfo
lang: en
section: "Guides and API references > API references > System > Network > Service Collaboration Kit > C APIs > Header Files and Structs > Structs"
updated: "2026-12-02 12:02:42"
---
# ServiceCollaboration_CollaborationDeviceInfo

#### Overview

Device information object obtained through device interconnectivity, including basic device information and capability types.

**Since:** 5.0.0(12)

**Related module:** [ServiceCollaboration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module)

**Header file:** [service_collaboration_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t [deviceType](#devicetype) | Peer device type. The value is **0x14** for phones and **0x17** for tablets. |
| char [deviceNetworkId](#devicenetworkid) [[COLLABORATIONDEVICEINFO_DEVICENETWORKID_MAXLENGTH](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#collaborationdeviceinfo_devicenetworkid_maxlength)] | Network ID of the peer device. |
| char [deviceName](#devicename) [[COLLABORATIONDEVICEINFO_DEVICENAME_MAXLENGTH](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#collaborationdeviceinfo_devicename_maxlength)] | Name of the peer device. |
| uint32_t [filterNum](#filternum) | Size of the list of capability types supported by the peer device. |
| [ServiceCollaborationFilterType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#servicecollaborationfiltertype-1) * [serviceFilterTypes](#servicefiltertypes) | List of capability types supported by the peer device. |

#### Struct Member Variable Description

#### deviceName

```
char ServiceCollaboration_CollaborationDeviceInfo::deviceName[COLLABORATIONDEVICEINFO_DEVICENAME_MAXLENGTH]
```

**Description**

Name of the peer device.

#### deviceNetworkId

```
char ServiceCollaboration_CollaborationDeviceInfo::deviceNetworkId[COLLABORATIONDEVICEINFO_DEVICENETWORKID_MAXLENGTH]
```

**Description**

Network ID of the peer device.

#### deviceType

```
uint32_t ServiceCollaboration_CollaborationDeviceInfo::deviceType
```

**Description**

Peer device type. Only phones or tablets are supported. The value is **0x14** for phones and **0x17** for tablets.

#### filterNum

```
uint32_t ServiceCollaboration_CollaborationDeviceInfo::filterNum
```

**Description**

Size of the list of capability types supported by the peer device.

#### serviceFilterTypes

```
ServiceCollaborationFilterType* ServiceCollaboration_CollaborationDeviceInfo::serviceFilterTypes
```

**Description**

List of capability types supported by the peer device.
