---
title: "oh_location.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-h
fileName: capi-oh-location-h
lang: en
section: "Guides and API references > API references > Application Services > Location Kit > C APIs > Header Files"
updated: "2026-12-02 11:55:10"
---
# oh_location.h

#### Overview

Defines APIs for querying the location switch status, and starting and stopping location.

**File to include**: <LocationKit/oh_location.h>

**Library**: liblocation_ndk.so

**System capability**: SystemCapability.Location.Location.Core

**Since**: 13

**Related module**: [Location](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-location)

#### Summary

#### Functions

| Name | Description |
| --- | --- |
| [Location_ResultCode OH_Location_IsLocatingEnabled(bool* enabled)](#oh_location_islocatingenabled) | Checks whether the location switch is enabled. |
| [Location_ResultCode OH_Location_StartLocating(const Location_RequestConfig* requestConfig)](#oh_location_startlocating) | Starts the location process and subscribes to location changes. |
| [Location_ResultCode OH_Location_StopLocating(const Location_RequestConfig* requestConfig)](#oh_location_stoplocating) | Stops the location process and unsubscribes from location changes. |

#### Function Description

#### OH_Location_IsLocatingEnabled()

```
Location_ResultCode OH_Location_IsLocatingEnabled(bool* enabled)
```

**Description**

Checks whether the location switch is enabled.

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| bool* enabled | Pointer of the bool type, which is used to receive the location switch status. If the value is **true**, the location switch is enabled. If the value is **false**, the location switch is disabled. A null pointer is prohibited. If a null pointer is passed in, an error is returned. |

**Returns**

| Type | Description |
| --- | --- |
| [Location_ResultCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_resultcode) | Operation result. For details, see [Location_ResultCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_resultcode). [LOCATION_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_resultcode) if the location switch status is queried successfully; [LOCATION_INVALID_PARAM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_resultcode) if the input parameter is a null pointer; [LOCATION_SERVICE_UNAVAILABLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_resultcode) if the location service is abnormal. |

#### OH_Location_StartLocating()

```
Location_ResultCode OH_Location_StartLocating(const Location_RequestConfig* requestConfig)
```

**Description**

Starts the location process and subscribes to location changes.

**Required permission**: ohos.permission.APPROXIMATELY_LOCATION

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [const Location_RequestConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-location-location-requestconfig)* requestConfig | Pointer to the **Location_RequestConfig** instance, which can be created using [OH_Location_CreateRequestConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#oh_location_createrequestconfig). This parameter is used to specify the location scene and location reporting interval. For details, see [Location_RequestConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-location-location-requestconfig). |

**Returns**

| Type | Description |
| --- | --- |
| [Location_ResultCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_resultcode) | Operation result. For details, see [Location_ResultCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_resultcode). [LOCATION_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_resultcode) if the location process is started successfully; [LOCATION_INVALID_PARAM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_resultcode) if the input **requestConfig** is a null pointer; [LOCATION_PERMISSION_DENIED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_resultcode) if the permission verification failed; [LOCATION_NOT_SUPPORTED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_resultcode) if the device does not support this function; [LOCATION_SERVICE_UNAVAILABLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_resultcode) if the location service is abnormal; [LOCATION_SWITCH_OFF](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_resultcode) if the location switch is disabled. |

#### OH_Location_StopLocating()

```
Location_ResultCode OH_Location_StopLocating(const Location_RequestConfig* requestConfig)
```

**Description**

Stops the location process and unsubscribes from location changes.

**Required permission**: ohos.permission.APPROXIMATELY_LOCATION

**Since**: 13

**Parameters**

| Name | Description |
| --- | --- |
| [const Location_RequestConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-location-location-requestconfig)* requestConfig | Pointer to the **Location_RequestConfig** instance. The value of this parameter must be the same as the pointer to **requestConfig** in [OH_Location_StartLocating](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-h#oh_location_startlocating). For details, see [Location_RequestConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-location-location-requestconfig). A null pointer is prohibited. If a null pointer is passed in, an error is returned. |

**Returns**

| Type | Description |
| --- | --- |
| [Location_ResultCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_resultcode) | Operation result. For details, see [Location_ResultCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_resultcode). [LOCATION_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_resultcode) if the location process is stopped successfully; [LOCATION_INVALID_PARAM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_resultcode) if the input parameter is a null pointer, 2. or the input parameter is different from the pointer to **requestConfig** in [OH_Location_StartLocating](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-h#oh_location_startlocating); [LOCATION_PERMISSION_DENIED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_resultcode) if the permission verification failed; [LOCATION_NOT_SUPPORTED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_resultcode) if the device does not support this function; [LOCATION_SERVICE_UNAVAILABLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_resultcode) if the location service is abnormal; [LOCATION_SWITCH_OFF](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-location-type-h#location_resultcode) if the location switch is disabled. |
