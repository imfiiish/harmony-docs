---
title: "security_antivirus.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-security-antivirus-8h
fileName: devicesecurity-capi-security-antivirus-8h
lang: en
section: "Guides and API references > API references > System > Security > Device Security Kit > C API > Header Files"
updated: "2026-12-02 12:02:20"
---
# security_antivirus.h

#### Overview

This file defines functions related to the VirusProtectionServiceManager.

**File to include:** <DeviceSecurityKit/security_antivirus.h>

**Library**: libsecurityantivirus_ndk.z.so

**System capability:** SystemCapability.Security.SecurityAntivirus

**Since:** 6.0.0(20)

**Related module:** [SecurityAntivirus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityantivirus)

#### Summary

#### Structs

| Name | Description |
| --- | --- |
| struct [SecurityAntivirus_Antivirus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-structs-securityantivirus) | Defines the antivirus service app information, including the package name, current version number, last update time, antivirus switch state, and user ID. |

#### Enums

| Name | Description |
| --- | --- |
| [SecurityAntivirus_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityantivirus#securityantivirus_errcode){ SECURITY_ANTIVIRUS_SUCCESS = 0, SECURITY_ANTIVIRUS_PERMISSION_NOT_GRANTED = 201, SECURITY_ANTIVIRUS_PARAM_INVALID = 1019900001, SECURITY_ANTIVIRUS_NO_REGISTER = 1019900002, SECURITY_ANTIVIRUS_INNER_ERROR = 1019900003 } | Defines the VirusProtectionServiceManager error codes. |

#### Functions

| Name | Description |
| --- | --- |
| SecurityAntivirus_ErrCode [HMS_SecurityAntivirus_RegisterAntivirus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityantivirus#hms_securityantivirus_registerantivirus)(const char* bundleName) | Called by a third-party EDR app to register with the HarmonyOS VirusProtectionService. |
| SecurityAntivirus_ErrCode [HMS_SecurityAntivirus_UnregisterAntivirus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityantivirus#hms_securityantivirus_unregisterantivirus)(const char* bundleName) | Called by a third-party EDR app to unregister from the HarmonyOS VirusProtectionService. |
| SecurityAntivirus_ErrCode [HMS_SecurityAntivirus_UpdateAntivirus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityantivirus#hms_securityantivirus_updateantivirus)(const [SecurityAntivirus_Antivirus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-structs-securityantivirus)* antivirus) | Called by a third-party EDR app to update its information, including the package name, current version number, last update time, antivirus switch state, and user ID, to the HarmonyOS VirusProtectionService. |
| SecurityAntivirus_ErrCode [HMS_SecurityAntivirus_QueryAntivirus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityantivirus#hms_securityantivirus_queryantivirus)([SecurityAntivirus_Antivirus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-structs-securityantivirus)** list, uint32_t* length) | Called by a zero trust app to query the HarmonyOS VirusProtectionService for the registration information of all third-party EDR apps. |
| SecurityAntivirus_ErrCode [HMS_SecurityAntivirus_QueryPreinstalledAntivirus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityantivirus#hms_securityantivirus_querypreinstalledantivirus)([SecurityAntivirus_Antivirus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-structs-securityantivirus)** list, uint32_t* length) | Called by an MDM app to query the HarmonyOS VirusProtectionService for the antivirus function status of all users. |
| SecurityAntivirus_ErrCode [HMS_SecurityAntivirus_EnablePreinstalledAntivirus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityantivirus#hms_securityantivirus_enablepreinstalledantivirus)(void) | Called by an MDM app to enable the antivirus function of the HarmonyOS VirusProtectionService for all users. |
| SecurityAntivirus_ErrCode [HMS_SecurityAntivirus_DisablePreinstalledAntivirus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityantivirus#hms_securityantivirus_disablepreinstalledantivirus)(void) | Called by an MDM app to disable the antivirus function of the HarmonyOS VirusProtectionService for all users. |
| SecurityAntivirus_ErrCode [HMS_SecurityAntivirus_EnablePreinstalledAntivirusByAccount](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityantivirus#hms_securityantivirus_enablepreinstalledantivirusbyaccount)(int32_t accountId) | Called by an MDM app to enable the antivirus function of the HarmonyOS VirusProtectionService for a user with the specified **accountId**. |
| SecurityAntivirus_ErrCode [HMS_SecurityAntivirus_DisablePreinstalledAntivirusByAccount](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityantivirus#hms_securityantivirus_disablepreinstalledantivirusbyaccount)(int32_t accountId) | Called by an MDM app to disable the antivirus function of the HarmonyOS VirusProtectionService for a user with the specified **accountId**. |
