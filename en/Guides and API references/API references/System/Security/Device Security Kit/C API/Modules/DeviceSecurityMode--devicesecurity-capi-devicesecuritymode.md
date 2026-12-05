---
title: "DeviceSecurityMode"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-devicesecuritymode
fileName: devicesecurity-capi-devicesecuritymode
lang: en
section: "Guides and API references > API references > System > Security > Device Security Kit > C API > Modules"
updated: "2026-12-02 12:02:06"
---
# DeviceSecurityMode

#### Overview

The DeviceSecurityMode module is used to manage the device security mode.

**System capability:** SystemCapability.Security.SafetyDetect

**Since:** 5.0.1(13)

#### Summary

#### Files

| Name | Description |
| --- | --- |
| [device_security_mode.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-device-security-mode-8h) | Defines the function related to the device security mode. |

#### Type Definition

| Name | Description |
| --- | --- |
| typedef enum [DSM_DeviceSecurityMode](#dsm_devicesecuritymode-1) [DSM_DeviceSecurityMode](#dsm_devicesecuritymode) | Defines the device security mode. |

#### Enums

| Name | Description |
| --- | --- |
| [DSM_DeviceSecurityMode](#dsm_devicesecuritymode-1) { DSM_NORMAL_MODE = 0, DSM_SECURE_SHIELD_MODE = 1 } | Enumerates the device security modes. |

#### Function

| Name | Description |
| --- | --- |
| [DSM_DeviceSecurityMode](#dsm_devicesecuritymode-1) [HMS_DSM_GetDeviceSecurityMode(void)](#hms_dsm_getdevicesecuritymode) | Queries the security mode of the current device. |

#### Type Description

#### DSM_DeviceSecurityMode

```
typedef enum DSM_DeviceSecurityMode DSM_DeviceSecurityMode
```

**Description**

Defines the device security mode.

**Since:** 5.0.1(13)

#### Enumeration Type Description

#### DSM_DeviceSecurityMode

```
enum DSM_DeviceSecurityMode
```

**Description**

Enumerates the device security modes.

**Since:** 5.0.1(13)

| Enumerated Value | Description |
| --- | --- |
| DSM_NORMAL_MODE | Common mode, which is the default device security mode. |
| DSM_SECURE_SHIELD_MODE | Secure Shield mode, which is used to protect devices from sophisticated cyberattacks. Certain web browsing features and network technologies are restricted in this mode. |

#### Function Description

#### HMS_DSM_GetDeviceSecurityMode()

```
DSM_DeviceSecurityMode HMS_DSM_GetDeviceSecurityMode(void)
```

**Description**

Queries the security mode of the current device.

**Since:** 5.0.1(13)

**Returns:**

For details, please refer to [DSM_DeviceSecurityMode](#dsm_devicesecuritymode-1).
