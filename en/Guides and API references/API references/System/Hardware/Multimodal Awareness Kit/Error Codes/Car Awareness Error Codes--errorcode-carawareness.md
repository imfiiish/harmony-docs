---
title: "Car Awareness Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-carawareness
fileName: errorcode-carawareness
lang: en
section: "Guides and API references > API references > System > Hardware > Multimodal Awareness Kit > Error Codes"
updated: "2026-12-02 12:01:43"
---
# Car Awareness Error Codes

This topic describes only module-specific error codes. For details about universal error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 34000001 Service Exception

**Error Message**

Service exception.

**Description**

This error code is reported when a service exception occurs while calling the onSpatialMotion, offSpatialMotion, onRealTimeWeather, offRealTimeWeather, onRefueling, offRefueling, and getAllCapabilityList APIs of the carAwareness module.

**Possible Causes**

The service status is abnormal.

**Solution**

1. Retry the operation at a specified interval (for example, 1s) or at an exponential increase interval.
2. If the service remains unavailable after three consecutive retries, stop attempting and prioritize obtaining device logs for further analysis.

#### 34000002 Specific Capability Not Supported

**Error Message**

Specific capability not supported.

**Description**

This error code is reported when the specified capability is not supported while calling the onSpatialMotion, onRealTimeWeather, or onRefueling API of the carAwareness module.

**Possible Causes**

1. The device hardware does not have the sensors required by the corresponding awareness capability (such as an exterior camera or rear-seat camera).
2. The current device model is not adapted to this awareness capability and is not in the capability support list.
3. The passed awareness capability parameter is invalid and is not within the valid value range of the Capability enum.

**Solution**

1. Call the getAllCapabilityList API in advance to query the awareness capability list supported by the current device, and confirm that the capability to be used is within the supported range before calling the corresponding API.
2. Check whether the passed Capability parameter is a valid enum value to avoid spelling errors or passing undefined values.
3. For devices that do not support this capability, implement degraded adaptation in the service to avoid directly calling the corresponding API and triggering an exception.
