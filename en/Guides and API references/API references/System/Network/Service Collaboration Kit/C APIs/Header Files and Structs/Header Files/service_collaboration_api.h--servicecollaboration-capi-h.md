---
title: "service_collaboration_api.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-h
fileName: servicecollaboration-capi-h
lang: en
section: "Guides and API references > API references > System > Network > Service Collaboration Kit > C APIs > Header Files and Structs > Header Files"
updated: "2026-12-02 12:02:42"
---
# service_collaboration_api.h

#### Overview

Defines the device interconnectivity APIs and relevant types.

**File to include:** <service_collaboration/service_collaboration_api.h>

**Library:** libservice_collaboration_ndk.z.so

**System capability:** SystemCapability.Collaboration.Service

**Since:** 5.0.0(12)

**Related module:** [ServiceCollaboration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module)

#### Summary

#### Structs

| Name | Description |
| --- | --- |
| struct [ServiceCollaboration_CollaborationDeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-collaborationdeviceinfo) | Device information object obtained through device interconnectivity, including basic device information and capability types. |
| struct [ServiceCollaboration_CollaborationDeviceInfoSets](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-collaborationdeviceinfosets) | Set of peer device information objects obtained through [HMS_ServiceCollaboration_GetCollaborationDeviceInfos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#hms_servicecollaboration_getcollaborationdeviceinfos). |
| struct [ServiceCollaboration_SelectInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-selectinfo) | Selected device information when [HMS_ServiceCollaboration_StartCollaboration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#hms_servicecollaboration_startcollaboration) is used to trigger device interconnectivity. |
| struct [ServiceCollaborationCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaborationcallback) | Callback method passed to [HMS_ServiceCollaboration_StartCollaboration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#hms_servicecollaboration_startcollaboration) or [HMS_ServiceCollaboration_StartCollaborationV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#hms_servicecollaboration_startcollaborationv2), which is used to pass the status information of device interconnectivity. |
| struct [ServiceCollaboration_SelectInfoV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-selectinfov2) | Information about the selected device when [HMS_ServiceCollaboration_StartCollaborationV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#hms_servicecollaboration_startcollaborationv2) is used to trigger device interconnectivity. Devices with the capability of sending back images and videos can be selected. |

#### Macros

| Name | Description |
| --- | --- |
| [COLLABORATIONDEVICEINFO_DEVICENETWORKID_MAXLENGTH](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#collaborationdeviceinfo_devicenetworkid_maxlength) 65 | Maximum length of the device network ID. |
| [COLLABORATIONDEVICEINFO_DEVICENAME_MAXLENGTH](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#collaborationdeviceinfo_devicename_maxlength) 128 | Maximum length of the device name. |
| [SERVICE_COLLABORATION_URI_MAXLENGTH](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#service_collaboration_uri_maxlength) 4096 | Maximum length of the URI of the app sandbox directory. |

#### Types

| Name | Description |
| --- | --- |
| typedef enum [ServiceCollaborationFilterType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#servicecollaborationfiltertype-1) [ServiceCollaborationFilterType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#servicecollaborationfiltertype) | Device interconnectivity capability types. |
| typedef enum [ServiceCollaborationDataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#servicecollaborationdatatype-1) [ServiceCollaborationDataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#servicecollaborationdatatype) | Types of the data returned. |
| typedef enum [ServiceCollaborationEventCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#servicecollaborationeventcode-1) [ServiceCollaborationEventCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#servicecollaborationeventcode) | Enumeration of error codes. |
| typedef enum [CollaborationDeviceFilterType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#collaborationdevicefiltertype) [CollaborationDeviceFilterType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#collaborationdevicefiltertype) | Device types of the callee in device interconnectivity. |
| typedef struct [ServiceCollaboration_CollaborationDeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-collaborationdeviceinfo) [ServiceCollaboration_CollaborationDeviceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#servicecollaboration_collaborationdeviceinfo) | Device information object. |
| typedef struct [ServiceCollaboration_CollaborationDeviceInfoSets](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-collaborationdeviceinfosets) [ServiceCollaboration_CollaborationDeviceInfoSets](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#servicecollaboration_collaborationdeviceinfosets) | Set of device information objects. |
| typedef struct [ServiceCollaboration_SelectInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-selectinfo) [ServiceCollaboration_SelectInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#servicecollaboration_selectinfo) | Information about the selected device. |
| typedef struct [ServiceCollaborationCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaborationcallback) [ServiceCollaborationCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#servicecollaborationcallback) | Callback method passed to [HMS_ServiceCollaboration_StartCollaboration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#hms_servicecollaboration_startcollaboration) or [HMS_ServiceCollaboration_StartCollaborationV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#hms_servicecollaboration_startcollaborationv2), which is used to pass the status information of device interconnectivity. |
| typedef struct [ServiceCollaboration_SelectInfoV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-selectinfov2) [ServiceCollaboration_SelectInfoV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#servicecollaboration_selectinfov2) | Information about the selected device. |

#### Enums

| Name | Description |
| --- | --- |
| [ServiceCollaborationFilterType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#servicecollaborationfiltertype-1) { TAKE_PHOTO = 1, SCAN_DOCUMENT = 2, IMAGE_PICKER = 3, VIDEO_PICKER = 5, IMAGE_VIDEO_PICKER = 6 } | Device interconnectivity capability types. |
| [ServiceCollaborationDataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#servicecollaborationdatatype-1){ IMAGE = 1, VIDEO = 2 } | Types of the data returned. |
| [ServiceCollaborationEventCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#servicecollaborationeventcode-1){ LAST_DATA_BACK = 1001202000, PEER_CANCEL = 1001202001, NETWORK_ERROR = 1001202002, PEER_WIFI_NOT_OPEN = 1001202004, LOCAL_WIFI_NOT_OPEN = 1001202005, DATA_BACK_START = 1001202006, MIDDLE_DATA_BACK = 1001202007, TIMEOUT_AUTO_CANCEL = 1001202008, DATA_READ_FAILED = 1001202009, LINK_SHUTDOWN = 1001202011, REMOTE_HOTSPOT_CONFLICT = 1001202013, REMOTE_DISTRIBUTED_SERVICES_CONFLICT = 1001202014, SEND_VIDEO_SUCCESS = 1001202015, MULTI_VIDEO_SENDING_BACK = 1001202016, STORE_VIDEO_FAIL = 1001202017 } | Enumeration of error codes. |
| [CollaborationDeviceFilterType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#collaborationdevicefiltertype) { PHONE = 1, TABLET = 2, PC_2IN1 = 3 } | Device types of the callee in device interconnectivity. |

#### Functions

| Name | Description |
| --- | --- |
| [ServiceCollaboration_CollaborationDeviceInfoSets](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-collaborationdeviceinfosets)* [HMS_ServiceCollaboration_GetCollaborationDeviceInfos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#hms_servicecollaboration_getcollaborationdeviceinfos)( uint32_t fileterNum, [ServiceCollaborationFilterType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#servicecollaborationfiltertype-1) serviceFileterTypes[]); | Obtains the list of devices that support related capabilities. |
| uint32_t [HMS_ServiceCollaboration_StartCollaboration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#hms_servicecollaboration_startcollaboration)( const [ServiceCollaboration_SelectInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-selectinfo)* selectService, [ServiceCollaborationCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaborationcallback)* callback) | Starts the capability of sending images across devices. |
| int32_t [HMS_ServiceCollaboration_StopCollaboration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#hms_servicecollaboration_stopcollaboration)(uint32_t collaborationId); | Disables the device interconnectivity capability. |
| uint32_t [HMS_ServiceCollaboration_StartCollaborationV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#hms_servicecollaboration_startcollaborationv2)( const [ServiceCollaboration_SelectInfoV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-selectinfov2)* selectService, [ServiceCollaborationCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaborationcallback)* callback) | Starts the capability of sending images and videos across devices. |
| [ServiceCollaboration_CollaborationDeviceInfoSets](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-collaborationdeviceinfosets)* [HMS_ServiceCollaboration_GetCollaborationDeviceInfosV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#hms_servicecollaboration_getcollaborationdeviceinfosv2) ( uint32_t deviceFilterNum, [CollaborationDeviceFilterType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#collaborationdevicefiltertype) deviceFilterTypes[], uint32_t serviceFilterNum, [ServiceCollaborationFilterType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-capi-module#servicecollaborationfiltertype) serviceFilterTypes[]) | Obtains the list of specified devices that support related capabilities. |
