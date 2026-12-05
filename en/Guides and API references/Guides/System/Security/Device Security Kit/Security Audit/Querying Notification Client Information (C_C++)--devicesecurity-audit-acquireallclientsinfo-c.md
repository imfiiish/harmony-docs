---
title: "Querying Notification Client Information (C/C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-audit-acquireallclientsinfo-c
fileName: devicesecurity-audit-acquireallclientsinfo-c
lang: en
section: "Guides and API references > Guides > System > Security > Device Security Kit > Security Audit"
updated: "2026-12-02 11:53:21"
---
# Querying Notification Client Information (C/C++)

Since 26.0.0, third-party security apps can obtain information about all security audit notification clients on the device.

#### Use Cases

Your app can call the [HMS_SecurityAudit_AcquireAllClientsInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityaudit#hms_securityaudit_acquireallclientsinfo) API to obtain information about all security audit notification clients that have subscribed to notification events on a device, including the number of created clients and the process name, process ID, and user ID of the creator of each client.

#### Constraints

1. Currently, this capability is supported only on PCs/2-in-1 devices.
2. Currently, information about all security audit notification clients can be queried. A maximum of 16 clients are supported.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/G8sGohRXQd6GIHPYFlqjHQ/en-us_image_0000002800269756.png?HW-CC-KV=V1&HW-CC-Date=20261205T130434Z&HW-CC-Expire=31536000000&HW-CC-Sign=9F97CB95C01F6F702807271B8C6ECE185168F13D9CDA381056C081805DF1E3EB)

**Process description:**

1. Your app calls the [HMS_SecurityAudit_AcquireAllClientsInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityaudit#hms_securityaudit_acquireallclientsinfo) API to obtain information about all security audit notification clients.
2. The [HMS_SecurityAudit_AcquireAllClientsInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityaudit#hms_securityaudit_acquireallclientsinfo) API synchronously returns the notification client information to your app, which then processes services based on the returned information.

#### API Description

The following table lists the APIs. For details about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityaudit#hms_securityaudit_acquireallclientsinfo).

| API | Description |
| --- | --- |
| int32_t [HMS_SecurityAudit_AcquireAllClientsInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityaudit#hms_securityaudit_acquireallclientsinfo)(char** outOwnedResult) | Obtains information about all security audit notification clients. |

#### Development Procedure

When preparing for the development, you need to apply for the **ohos.permission.QUERY_AUDIT_EVENT** permission. Only enterprise apps in the trustlist can apply for this permission. For details about how to apply for this permission, please refer to [Permissions for Enterprise Applications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-enterprise-apps).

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
3. Call the [HMS_SecurityAudit_AcquireAllClientsInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-capi-securityaudit#hms_securityaudit_acquireallclientsinfo) API to obtain information about all security audit authentication clients.
  After processing services based on the notification client information, an app needs to release the memory allocated for the input and output parameters of the query API.
  ```
  char *outOwnedResult = nullptr;
  int32_t ret = HMS_SecurityAudit_AcquireAllClientsInfo(&outOwnedResult);
  if (ret == 0 && outOwnedResult != nullptr) {
      printf("HMS_SecurityAudit_AcquireAllClientsInfo outOwnedResult: %s\n", outOwnedResult);
  } else {
       printf("HMS_SecurityAudit_AcquireAllClientsInfo failed with error: %d\n", ret);
  }
  // ...
  if (outOwnedResult != nullptr) {
      delete[] outOwnedResult;
      outOwnedResult = nullptr;
  }
  ```
