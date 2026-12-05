---
title: "ServiceCollaboration_SelectInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-selectinfo
fileName: servicecollaboration-selectinfo
lang: en
section: "Guides and API references > API references > System > Network > Service Collaboration Kit > C APIs > Header Files and Structs > Structs"
updated: "2026-12-02 12:02:43"
---
# ServiceCollaboration_SelectInfo

#### Overview

Selected device information when [HMS_ServiceCollaboration_StartCollaboration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#hms_servicecollaboration_startcollaboration) is used to trigger device interconnectivity.

**Since:** 5.0.0(12)

**Related module:** [ServiceCollaboration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module)

**Header file:** [service_collaboration_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [ServiceCollaborationFilterType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#servicecollaborationfiltertype-1) [serviceFilterType](#servicefiltertype) | Expected device capability type. |
| char [deviceNetworkId](#devicenetworkid) [[COLLABORATIONDEVICEINFO_DEVICENETWORKID_MAXLENGTH](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#collaborationdeviceinfo_devicenetworkid_maxlength)] | Network ID of the selected device. |
| uint32_t [maxSize](#maxsize) | Maximum number of images that can be selected. |

#### Struct Member Variable Description

#### deviceNetworkId

```
char ServiceCollaboration_SelectInfo::deviceNetworkId[COLLABORATIONDEVICEINFO_DEVICENETWORKID_MAXLENGTH]
```

**Description**

Network ID of the selected device.

#### maxSize

```
uint32_t ServiceCollaboration_SelectInfo::maxSize
```

**Description**

Maximum number of images that can be selected. The default value is **50**.

#### serviceFilterType

```
ServiceCollaborationFilterType ServiceCollaboration_SelectInfo::serviceFilterType
```

**Description**

Expected device capability type.
