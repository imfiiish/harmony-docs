---
title: "ServiceCollaborationCallback"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaborationcallback
fileName: servicecollaborationcallback
lang: en
section: "Guides and API references > API references > System > Network > Service Collaboration Kit > C APIs > Header Files and Structs > Structs"
updated: "2026-12-02 12:02:43"
---
# ServiceCollaborationCallback

#### Overview

Callback method passed to [HMS_ServiceCollaboration_StartCollaboration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#hms_servicecollaboration_startcollaboration) or [HMS_ServiceCollaboration_StartCollaborationV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#hms_servicecollaboration_startcollaborationv2), which is used to pass the status information of device interconnectivity.

**Since:** 5.0.0(12)

**Related module:** [ServiceCollaboration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module)

**Header file:** [service_collaboration_api.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t(* [OnEvent](#onevent) )([ServiceCollaborationEventCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#servicecollaborationeventcode-1) code, uint32_t extraCode) | Called when the status of the device interconnectivity service changes. |
| int32_t(* [OnDataCallback](#ondatacallback) )([ServiceCollaborationEventCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#servicecollaborationeventcode-1) code, [ServiceCollaborationDataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#servicecollaborationdatatype-1) dataType, uint32_t dataSize, char *data) | Called when the data of the device interconnectivity service is returned. |

#### Struct Member Variable Description

#### OnDataCallback

```
int32_t(* ServiceCollaborationCallback::OnDataCallback) (ServiceCollaborationEventCode code, ServiceCollaborationDataType dataType, uint32_t dataSize, char *data)
```

**Description**

Called when the data of the device interconnectivity service is returned.

**Parameters:**

| Name | Description |
| --- | --- |
| [ServiceCollaborationEventCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#servicecollaborationeventcode-1) code | Error code. |
| [ServiceCollaborationDataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#servicecollaborationdatatype-1) dataType | Types of the data returned. |
| uint32_t dataSize | Data size, in bytes. |
| char *data | Data. |

#### OnEvent

```
int32_t(* ServiceCollaborationCallback::OnEvent) (ServiceCollaborationEventCode code, uint32_t extraCode)
```

**Description**

Called when the status of the device interconnectivity service changes.

**Parameters:**

| Name | Description |
| --- | --- |
| [ServiceCollaborationEventCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#servicecollaborationeventcode-1) code | Error code. |
| uint32_t extraCode | Extended status code, which carries additional information that is not provided by the error code. |
