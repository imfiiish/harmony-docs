---
title: "SecurityAntivirus"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityantivirus
fileName: devicesecurity-capi-securityantivirus
lang: en
section: "Guides and API references > API references > System > Security > Device Security Kit > C API > Modules"
updated: "2026-12-02 12:02:20"
---
# SecurityAntivirus

#### Overview

The SecurityAntivirus module manages third-party antivirus apps.

**System capability:** SystemCapability.Security.SecurityAntivirus

**Since:** 6.0.0(20)

#### Summary

#### Files

| Name | Description |
| --- | --- |
| [security_antivirus.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-security-antivirus-8h) | Defines the APIs called by antivirus apps. |

#### Structs

| Name | Description |
| --- | --- |
| struct [SecurityAntivirus_Antivirus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-structs-securityantivirus) | Defines the antivirus app information, including the package name, current version number, last update time, antivirus switch state, and user ID. |

#### Enums

| Name | Description |
| --- | --- |
| [SecurityAntivirus_ErrCode](#securityantivirus_errcode){ SECURITY_ANTIVIRUS_SUCCESS = 0, SECURITY_ANTIVIRUS_PERMISSION_NOT_GRANTED = 201, SECURITY_ANTIVIRUS_PARAM_INVALID = 1019900001, SECURITY_ANTIVIRUS_NO_REGISTER = 1019900002, SECURITY_ANTIVIRUS_INNER_ERROR = 1019900003 } | Defines the VirusProtectionServiceManager error codes. |

#### Functions

| Name | Description |
| --- | --- |
| SecurityAntivirus_ErrCode [HMS_SecurityAntivirus_RegisterAntivirus](#hms_securityantivirus_registerantivirus)(const char* bundleName) | Called by a third-party Endpoint Detection and Response (EDR) app to register with the HarmonyOS VirusProtectionService. |
| SecurityAntivirus_ErrCode [HMS_SecurityAntivirus_UnregisterAntivirus](#hms_securityantivirus_unregisterantivirus)(const char* bundleName) | Called by a third-party EDR app to unregister from the HarmonyOS VirusProtectionService. |
| SecurityAntivirus_ErrCode [HMS_SecurityAntivirus_UpdateAntivirus](#hms_securityantivirus_updateantivirus)(const [SecurityAntivirus_Antivirus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-structs-securityantivirus)* antivirus) | Called by a third-party EDR app to update its information, including the package name, current version number, last update time, antivirus switch state, and user ID, to the HarmonyOS VirusProtectionService. |
| SecurityAntivirus_ErrCode [HMS_SecurityAntivirus_QueryAntivirus](#hms_securityantivirus_queryantivirus)([SecurityAntivirus_Antivirus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-structs-securityantivirus)** list, uint32_t* length) | Called by a zero trust app to query the HarmonyOS VirusProtectionService for the registration information of all third-party EDR apps. |
| SecurityAntivirus_ErrCode [HMS_SecurityAntivirus_QueryPreinstalledAntivirus](#hms_securityantivirus_querypreinstalledantivirus)([SecurityAntivirus_Antivirus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-structs-securityantivirus)** list, uint32_t* length) | Called by a Mobile Device Management (MDM) app to query the HarmonyOS VirusProtectionService for the antivirus function status of all users. |
| SecurityAntivirus_ErrCode [HMS_SecurityAntivirus_EnablePreinstalledAntivirus](#hms_securityantivirus_enablepreinstalledantivirus)(void) | Called by an MDM app to enable the antivirus function of the HarmonyOS VirusProtectionService for all users. |
| SecurityAntivirus_ErrCode [HMS_SecurityAntivirus_DisablePreinstalledAntivirus](#hms_securityantivirus_disablepreinstalledantivirus)(void) | Called by an MDM app to disable the antivirus function of the HarmonyOS VirusProtectionService for all users. |
| SecurityAntivirus_ErrCode [HMS_SecurityAntivirus_EnablePreinstalledAntivirusByAccount](#hms_securityantivirus_enablepreinstalledantivirusbyaccount)(int32_t accountId) | Called by an MDM app to enable the antivirus function of the HarmonyOS VirusProtectionService for a user with the specified **accountId**. |
| SecurityAntivirus_ErrCode [HMS_SecurityAntivirus_DisablePreinstalledAntivirusByAccount](#hms_securityantivirus_disablepreinstalledantivirusbyaccount)(int32_t accountId) | Called by an MDM app to disable the antivirus function of the HarmonyOS VirusProtectionService for a user with the specified **accountId**. |

#### Enumeration Type Description

#### SecurityAntivirus_ErrCode

```
enum SecurityAntivirus_ErrCode
```

**Description**

Defines the VirusProtectionServiceManager error codes.

**System capability:** SystemCapability.Security.SecurityAntivirus

**Since:** 6.0.0(20)

**Parameters:**

| Name | Description |
| --- | --- |
| SECURITY_ANTIVIRUS_SUCCESS | The API is called successfully. |
| SECURITY_ANTIVIRUS_PERMISSION_NOT_GRANTED | API call permission verification fails. |
| SECURITY_ANTIVIRUS_PARAM_INVALID | Input parameter verification fails. |
| SECURITY_ANTIVIRUS_NO_REGISTER | The antivirus app is not registered. |
| SECURITY_ANTIVIRUS_INNER_ERROR | An internal error occurs in the HarmonyOS VirusProtectionService. |

#### Function Description

#### HMS_SecurityAntivirus_RegisterAntivirus()

```
SecurityAntivirus_ErrCode HMS_SecurityAntivirus_RegisterAntivirus(const char* bundleName)
```

**Description**

Called by a third-party EDR app to register with the HarmonyOS VirusProtectionService.

**Since:** 6.0.0(20)

**Parameters:**

| Name | Description |
| --- | --- |
| const char* bundleName | Third-party EDR package name. |

**Permission:**

ohos.permission.REGISTER_ANTIVIRUS

**Returns:**

Function execution result. If the operation is successful, **0** is returned. If the permission verification fails, **201** is returned. If the input parameters do not comply with the specifications, **1019900001** is returned. If an internal error occurs in the HarmonyOS VirusProtectionService, **1019900003** is returned.

#### HMS_SecurityAntivirus_UnregisterAntivirus()

```
SecurityAntivirus_ErrCode HMS_SecurityAntivirus_UnregisterAntivirus(const char* bundleName)
```

**Description**

Called by a third-party EDR app to unregister from the HarmonyOS VirusProtectionService.

**Since:** 6.0.0(20)

**Parameters:**

| Name | Description |
| --- | --- |
| const char* bundleName | Third-party EDR package name. |

**Permission:**

ohos.permission.REGISTER_ANTIVIRUS

**Returns:**

Function execution result. If the operation is successful, **0** is returned. If the permission verification fails, **201** is returned. If the input parameters do not comply with the specifications, **1019900001** is returned. If an internal error occurs in the HarmonyOS VirusProtectionService, **1019900003** is returned.

#### HMS_SecurityAntivirus_UpdateAntivirus()

```
SecurityAntivirus_ErrCode HMS_SecurityAntivirus_UpdateAntivirus(const SecurityAntivirus_Antivirus* antivirus)
```

**Description**

Called by a third-party EDR app to update its information, including the package name, current version number, last update time, antivirus switch state, and user ID, to the HarmonyOS VirusProtectionService.

**Since:** 6.0.0(20)

**Parameters:**

| Name | Description |
| --- | --- |
| const SecurityAntivirus_Antivirus* antivirus | Updated information about a third-party EDR app, including the package name, current version number, last update time, antivirus switch state, and user ID. |

**Permission:**

ohos.permission.REGISTER_ANTIVIRUS

**Returns:**

Function execution result. If the operation is successful, **0** is returned. If the permission verification fails, **201** is returned. If the input parameters do not comply with the specifications, **1019900001** is returned. If the current app is not registered with the antivirus system, **1019900002** is returned. If an internal error occurs in the HarmonyOS VirusProtectionService, **1019900003** is returned.

#### HMS_SecurityAntivirus_QueryAntivirus()

```
SecurityAntivirus_ErrCode HMS_SecurityAntivirus_QueryAntivirus(SecurityAntivirus_Antivirus** list, uint32_t* length)
```

**Description**

Called by a zero trust app to query the HarmonyOS VirusProtectionService for the registration information of all third-party EDR apps.

**Since:** 6.0.0(20)

**Parameters:**

| Name | Description |
| --- | --- |
| SecurityAntivirus_Antivirus** list | Registration information list of third-party EDR apps. |
| uint32_t* length | Number of registered third-party EDR apps. |

**Permission:**

ohos.permission.MANAGE_ANTIVIRUS

**Returns:**

Function execution result. If the operation is successful, **0** is returned. If the permission verification fails, **201** is returned. If the input parameters do not comply with the specifications, **1019900001** is returned. If an internal error occurs in the HarmonyOS VirusProtectionService, **1019900003** is returned.

#### HMS_SecurityAntivirus_QueryPreinstalledAntivirus()

```
SecurityAntivirus_ErrCode HMS_SecurityAntivirus_QueryPreinstalledAntivirus(SecurityAntivirus_Antivirus** list, uint32_t* length)
```

**Description**

Called by an MDM app to query the HarmonyOS VirusProtectionService for the antivirus function status of all users.

**Since:** 6.0.0(20)

**Parameters:**

| Name | Description |
| --- | --- |
| SecurityAntivirus_Antivirus** list | Antivirus function status information list of all users of the HarmonyOS VirusProtectionService. |
| uint32_t* length | Number of antivirus function status records of all users of the HarmonyOS VirusProtectionService. |

**Permission:**

ohos.permission.MANAGE_PREINSTALLED_ANTIVIRUS

**Returns:**

Function execution result. If the operation is successful, **0** is returned. If the permission verification fails, **201** is returned. If the input parameters do not comply with the specifications, **1019900001** is returned. If an internal error occurs in the HarmonyOS VirusProtectionService, **1019900003** is returned.

#### HMS_SecurityAntivirus_EnablePreinstalledAntivirus()

```
SecurityAntivirus_ErrCode HMS_SecurityAntivirus_EnablePreinstalledAntivirus(void)
```

**Description**

Called by an MDM app to enable the antivirus function of the HarmonyOS VirusProtectionService for all users.

**Since:** 6.0.0(20)

**Permission:**

ohos.permission.MANAGE_PREINSTALLED_ANTIVIRUS

**Returns:**

Function execution result. If the operation is successful, **0** is returned. If the permission verification fails, **201** is returned. If an internal error occurs in the HarmonyOS VirusProtectionService, **1019900003** is returned.

#### HMS_SecurityAntivirus_DisablePreinstalledAntivirus()

```
SecurityAntivirus_ErrCode HMS_SecurityAntivirus_DisablePreinstalledAntivirus(void)
```

**Description**

Called by an MDM app to disable the antivirus function of the HarmonyOS VirusProtectionService for all users.

**Since:** 6.0.0(20)

**Permission:**

ohos.permission.MANAGE_PREINSTALLED_ANTIVIRUS

**Returns:**

Function execution result. If the operation is successful, **0** is returned. If the permission verification fails, **201** is returned. If an internal error occurs in the HarmonyOS VirusProtectionService, **1019900003** is returned.

#### HMS_SecurityAntivirus_EnablePreinstalledAntivirusByAccount()

```
SecurityAntivirus_ErrCode HMS_SecurityAntivirus_EnablePreinstalledAntivirusByAccount(int32_t accountId)
```

**Description**

Called by an MDM app to enable the antivirus function of the HarmonyOS VirusProtectionService for a user with the specified **accountId**.

**Since:** 6.0.0(20)

**Parameters:**

| Name | Description |
| --- | --- |
| int32_t accountId | User ID. |

**Permission:**

ohos.permission.MANAGE_PREINSTALLED_ANTIVIRUS

**Returns:**

Function execution result. If the operation is successful, **0** is returned. If the permission verification fails, **201** is returned. If the input parameters do not comply with the specifications, **1019900001** is returned. If an internal error occurs in the HarmonyOS VirusProtectionService, **1019900003** is returned.

#### HMS_SecurityAntivirus_DisablePreinstalledAntivirusByAccount()

```
SecurityAntivirus_ErrCode HMS_SecurityAntivirus_DisablePreinstalledAntivirusByAccount(int32_t accountId)
```

**Description**

Called by an MDM app to disable the antivirus function of the HarmonyOS VirusProtectionService for a user with the specified **accountId**.

**Since:** 6.0.0(20)

**Parameters:**

| Name | Description |
| --- | --- |
| int32_t accountId | User ID. |

**Permission:**

ohos.permission.MANAGE_PREINSTALLED_ANTIVIRUS

**Returns:**

Function execution result. If the operation is successful, **0** is returned. If the permission verification fails, **201** is returned. If the input parameters do not comply with the specifications, **1019900001** is returned. If an internal error occurs in the HarmonyOS VirusProtectionService, **1019900003** is returned.
