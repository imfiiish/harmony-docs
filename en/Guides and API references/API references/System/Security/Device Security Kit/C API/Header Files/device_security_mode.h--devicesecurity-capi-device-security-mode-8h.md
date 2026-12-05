---
title: "device_security_mode.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-device-security-mode-8h
fileName: devicesecurity-capi-device-security-mode-8h
lang: en
section: "Guides and API references > API references > System > Security > Device Security Kit > C API > Header Files"
updated: "2026-12-02 12:02:06"
---
# device_security_mode.h

#### Overview

The file defines the function related to the device security mode.

**File to include:** <DeviceSecurityKit/device_security_mode.h>

**Library:** libdevice_security_mode.z.so

**System capability:** SystemCapability.Security.SafetyDetect

**Since:** 5.0.1(13)

**Related module:** [DeviceSecurityMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-devicesecuritymode)

#### Summary

#### Type Definition

| Name | Description |
| --- | --- |
| typedef enum [DSM_DeviceSecurityMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-devicesecuritymode#dsm_devicesecuritymode-1) [DSM_DeviceSecurityMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-devicesecuritymode#dsm_devicesecuritymode) | Defines the device security mode. |

#### Enumeration

| Name | Description |
| --- | --- |
| [DSM_DeviceSecurityMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-devicesecuritymode#dsm_devicesecuritymode-1) { DSM_NORMAL_MODE = 0, DSM_SECURE_SHIELD_MODE = 1 } | Enumerated the device security modes. |

#### Functions

| Name | Description |
| --- | --- |
| [DSM_DeviceSecurityMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-devicesecuritymode#dsm_devicesecuritymode-1) [HMS_DSM_GetDeviceSecurityMode(void)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-devicesecuritymode#hms_dsm_getdevicesecuritymode) | Queries the security mode of the current device. |
