---
title: "ServiceCollaboration_CollaborationDeviceInfoSets"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-collaborationdeviceinfosets
fileName: servicecollaboration-collaborationdeviceinfosets
lang: en
section: "Guides and API references > API references > System > Network > Service Collaboration Kit > C APIs > Header Files and Structs > Structs"
updated: "2026-12-02 12:02:42"
---
# ServiceCollaboration_CollaborationDeviceInfoSets

#### Overview

Set of peer device information objects obtained through [HMS_ServiceCollaboration_GetCollaborationDeviceInfos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#hms_servicecollaboration_getcollaborationdeviceinfos).

**Since:** 5.0.0(12)

**Related module:** [ServiceCollaboration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module)

**Header file:** [service_collaboration_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t [size](#size) | Size of the peer device information object set. |
| [ServiceCollaboration_CollaborationDeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-collaborationdeviceinfo) * [deviceInfoSets](#deviceinfosets) | Set of peer device information objects. |

#### Struct Member Variable Description

#### deviceInfoSets

```
ServiceCollaboration_CollaborationDeviceInfo* ServiceCollaboration_CollaborationDeviceInfoSets::deviceInfoSets
```

**Description**

Set of peer device information objects.

#### size

```
uint32_t ServiceCollaboration_CollaborationDeviceInfoSets::size
```

**Description**

Size of the peer device information object set.
