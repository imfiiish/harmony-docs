---
title: "ServiceCollaboration_SelectInfoV2"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-selectinfov2
fileName: servicecollaboration-selectinfov2
lang: en
section: "Guides and API references > API references > System > Network > Service Collaboration Kit > C APIs > Header Files and Structs > Structs"
updated: "2026-12-02 12:02:43"
---
# ServiceCollaboration_SelectInfoV2

#### Overview

Selected device information when [HMS_ServiceCollaboration_StartCollaborationV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#hms_servicecollaboration_startcollaborationv2) is used to trigger device interconnectivity. Devices with the image and video upload capabilities can be selected.

**Since:** 6.1.0(23)

**Related module:** [ServiceCollaboration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module)

**Header file:** [service_collaboration_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [ServiceCollaborationFilterType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#servicecollaborationfiltertype) [serviceFilterType](#servicefiltertype) | Expected device capability type. |
| char [deviceNetworkId](#devicenetworkid) [[COLLABORATIONDEVICEINFO_DEVICENETWORKID_MAXLENGTH](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#collaborationdeviceinfo_devicenetworkid_maxlength)] | Network ID of the selected device. |
| uint32_t [maxSize](#maxsize) | Maximum number of images that can be selected. |
| char uri[[SERVICE_COLLABORATION_URI_MAXLENGTH](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#service_collaboration_uri_maxlength)] | URI of the app sandbox directory. |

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

Maximum number of images that can be selected. The default value is **50**. The value ranges from 1 to 50.

#### serviceFilterType

```
ServiceCollaborationFilterType ServiceCollaboration_SelectInfo::serviceFilterType
```

**Description**

Expected device capability type.

#### uri

```
char ServiceCollaboration_SelectInfo::uri[SERVICE_COLLABORATION_URI_MAXLENGTH]
```

**Description**

URI of the app sandbox directory.
