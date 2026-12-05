---
title: "Development Preparations"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-preparations
fileName: scenario-fusion-preparations
lang: en
section: "Guides and API references > Guides > Application Services > Scenario Fusion Kit"
updated: "2026-12-02 11:48:15"
---
# Development Preparations

Complete basic preparations and fingerprint configuration by referring to [Application Development Preparations](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview) before proceeding with subsequent development activities.

#### Requesting Permissions

You need to request required permissions according to your actual needs by complying with the [Basic Principles for Using Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-permission-mgmt-overview#basic-principles-for-using-permissions). Then, declare the required permissions by referring to [Declaring Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions).

| Permission | Scenario |
| --- | --- |
| ohos.permission.GET_WIFI_INFO | Request this permission to obtain Wi-Fi information in scenario-specific API calls. (The permission is not required for 5.0.1(13) and later versions.) |
| ohos.permission.ACCESS_BLUETOOTH | Request this permission to obtain Bluetooth status information in scenario-specific API calls. (The permission is not required for 5.0.1(13) and later versions.) |

**Note:**

To obtain the user program access control permission, please refer to [app access control details](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-abilityaccessctrl#requestpermissionsfromuser9).
