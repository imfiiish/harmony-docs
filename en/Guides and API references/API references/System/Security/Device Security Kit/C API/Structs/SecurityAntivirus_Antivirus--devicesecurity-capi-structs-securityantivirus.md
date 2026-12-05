---
title: "SecurityAntivirus_Antivirus"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-structs-securityantivirus
fileName: devicesecurity-capi-structs-securityantivirus
lang: en
section: "Guides and API references > API references > System > Security > Device Security Kit > C API > Structs"
updated: "2026-12-02 12:02:20"
---
# SecurityAntivirus_Antivirus

#### Overview

Defines antivirus app information.

**Since:** 6.0.0(20)

**Related module:** [SecurityAntivirus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityantivirus)

**Header file:** [security_antivirus.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-security-antivirus-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| const char *[bundleName](#bundlename) | Antivirus app package name. |
| const char *[metadata](#metadata) | Antivirus app information, including the current version number, last update time, antivirus switch state, and user ID. |

#### Struct Member Variable Description

#### bundleName

```
const char *SecurityAntivirus_Antivirus::bundleName
```

**Description**

Antivirus app package name. For details about the requirements for the package name, please refer to [here](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-configuration-file).

#### metadata

```
const char *SecurityAntivirus_Antivirus::metadata
```

**Description**

Antivirus app information, which is a JSON string containing the current version number, last update time, antivirus switch state, and user ID. For details about the requirements for the version number field, see [app.json5 Configuration File](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-configuration-file). The last update time is a 10-digit second-level or 13-digit millisecond-level timestamp. The antivirus switch state can only be **on** or **off**. The user ID is specified by **user_id**. An example is as follows:

```
{
"version": "1.0.0.0",
"last_update_time": "1751877696",
"protection_status": "on/off",
"user_id": "100"
}
```
