---
title: "deviceDetection (Device Hardware Consistency Check)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicesupport-api-devicedetection
fileName: servicesupport-api-devicedetection
lang: en
section: "Guides and API references > API references > System > Basic Functions > Service Support Kit > ArkTS APIs"
updated: "2026-12-02 12:00:54"
---
# deviceDetection (Device Hardware Consistency Check)

This module provides the genuine product verification service for core components of a device, including the screen, battery, and motherboard.

**Since**: 26.0.0

#### Modules to Import

```
import { BusinessError } from "@kit.BasicServicesKit";
import { deviceDetection } from "@kit.ServiceSupportKit";
```

#### deviceDetection.getDeviceComponentVerificationDetails

getDeviceComponentVerificationDetails(): Promise<DeviceComponentVerificationResult>

Obtains the device hardware consistency verification result. This API uses a promise to return the result.

**Model restriction**: This API can be used only in the stage model.

**Required permissions**: ohos.permission.DETECT_DEVICE

**System capability**: SystemCapability.HiViewDFX.DeviceDetection

**Since**: 26.0.0

**Returns**

| Type | Description |
| --- | --- |
| Promise<[DeviceComponentVerificationResult](#devicecomponentverificationresult)> | Promise used to return the hardware consistency verification result. |

**Error codes**:

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-service-support-kit).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. |
| 1029600001 | Insufficient memory. |
| 1029600101 | Service exception. |
| 1029600301 | Network error. |
| 1029600302 | Smart Diagnosis privacy statement not accepted. |

**Example**:

```
import { BusinessError } from "@kit.BasicServicesKit";
import { deviceDetection } from "@kit.ServiceSupportKit";

// Create and initialize a result object.
let result: deviceDetection.DeviceComponentVerificationResult = {
  componentDetails: []
};
try {
  // Receive the consistency verification result.
  result = await deviceDetection.getDeviceComponentVerificationDetails();
} catch (error) {
  // Capture exceptions.
  const err: BusinessError = error as BusinessError;
  console.error('enter into getDeviceComponentVerificationDetails catch, code is: ' + err.code + ' message is: ' + err.message);
}
```

#### DeviceComponentVerificationResult

Defines the device hardware consistency verification result.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.HiViewDFX.DeviceDetection

**Since**: 26.0.0

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| componentDetails | [ComponentVerificationDetail](#componentverificationdetail)[] | No | No | Hardware verification details. |

#### ComponentVerificationDetail

Defines the hardware verification result details.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.HiViewDFX.DeviceDetection

**Since**: 26.0.0

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| componentType | [ComponentType](#componenttype) | No | No | Hardware type. |
| resultType | [ResultType](#resulttype) | No | No | Verification result. |

#### ComponentType

Enumerates the types of hardware for consistency verification.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.HiViewDFX.DeviceDetection

**Since**: 26.0.0

| Name | Value | Description |
| --- | --- | --- |
| MOTHERBOARD | 'MOTHERBOARD' | Motherboard. |
| BATTERY | 'BATTERY' | Battery. |
| SCREEN | 'SCREEN' | Screen. |

#### ResultType

Enumerates the consistency verification results.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.HiViewDFX.DeviceDetection

**Since**: 26.0.0

| Name | Value | Description |
| --- | --- | --- |
| PASS | 0 | The hardware consistency verification is passed. |
| FAIL | 1 | The hardware consistency verification fails. |
| NO_DATA | 2 | No current hardware data is available in the verification system. |
| UNSURE | 3 | The verification result cannot be determined. |
