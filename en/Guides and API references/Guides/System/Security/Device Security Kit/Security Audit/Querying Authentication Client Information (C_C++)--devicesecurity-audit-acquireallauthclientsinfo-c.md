---
title: "Querying Authentication Client Information (C/C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-audit-acquireallauthclientsinfo-c
fileName: devicesecurity-audit-acquireallauthclientsinfo-c
lang: en
section: "Guides and API references > Guides > System > Security > Device Security Kit > Security Audit"
updated: "2026-12-02 11:53:21"
---
# Querying Authentication Client Information (C/C++)

Since API version 26.0.0, the function of querying authentication client information is added. This function allows app to obtain information about all clients that have subscribed to authentication events on the device. Authentication information refers to the records of security audit events that are intercepted and blocked by the system.

#### Use Cases

An app can call the [HMS_SecurityAudit_AcquireAllAuthClientsInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityaudit#hms_securityaudit_acquireallauthclientsinfo) API to obtain information about all clients that have subscribed to authentication events on a device, including the number of created clients and the process name, process ID, and user ID of the creator of each client. This API is usually used to obtain information about clients that have been created on a device when your app fails to create an authentication client.

#### Constraints

1. Currently, this capability is supported only on PCs/2-in-1 devices.
2. Currently, information about all security audit authentication clients can be queried. A maximum of 16 clients are supported.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/rSOawwQFR8eMm1UUW7UBvw/en-us_image_0000002800109820.png?HW-CC-KV=V1&HW-CC-Date=20261205T130434Z&HW-CC-Expire=31536000000&HW-CC-Sign=38C910F4596376658531ED8C78774F652B98C1A47A948DF43DE3520F4EA2D081)

**Process description:**

1. An app calls the [HMS_SecurityAudit_AcquireAllAuthClientsInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityaudit#hms_securityaudit_acquireallauthclientsinfo) API to obtain information about all security audit authentication clients.
2. The [HMS_SecurityAudit_AcquireAllAuthClientsInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityaudit#hms_securityaudit_acquireallauthclientsinfo) API synchronously returns the authentication client information to the app, which then processes services based on the returned information.

#### API Description

The following table lists the APIs. For details about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityaudit#hms_securityaudit_acquireallauthclientsinfo).

| API | Description |
| --- | --- |
| int32_t [HMS_SecurityAudit_AcquireAllAuthClientsInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityaudit#hms_securityaudit_acquireallauthclientsinfo)(char** outOwnedResult) | Obtains information about all security audit authentication clients. |

#### Development Procedure

When preparing for the development, you need to apply for the **ohos.permission.kernel.AUTH_AUDIT_EVENT** permission. Only enterprise apps in the trustlist can apply for this permission. For details about how to apply for this permission, please refer to [Permissions for Enterprise Applications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-enterprise-apps).

1. Import and link the security audit shared library in **CMakeLists.txt**.
  ```
  find_library(dsm-lib libsecurityaudit_ndk.z.so)
  target_link_libraries(entry PUBLIC libace_napi.z.so ${dsm-lib})
  ```
2. Import the security audit header file.
  ```
  #include <cstdio>
  #include "DeviceSecurityKit/security_audit.h"
  ```
3. Call the [HMS_SecurityAudit_AcquireAllAuthClientsInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityaudit#hms_securityaudit_acquireallauthclientsinfo) API to obtain information about all security audit authentication clients.
  After processing services based on the authentication client information, an app needs to release the memory allocated for the input and output parameters of the query API.
  ```
  char *outOwnedResult = nullptr;
  int32_t ret = HMS_SecurityAudit_AcquireAllAuthClientsInfo(&outOwnedResult);
  if (ret == 0 && outOwnedResult != nullptr) {
      printf("HMS_SecurityAudit_AcquireAllAuthClientsInfo outOwnedResult: %s\n", outOwnedResult);
  } else {
       printf("HMS_SecurityAudit_AcquireAllAuthClientsInfo failed with error: %d\n", ret);
  }
  // ...
  if (outOwnedResult != nullptr) {
      delete[] outOwnedResult;
      outOwnedResult = nullptr;
  }
  ```
