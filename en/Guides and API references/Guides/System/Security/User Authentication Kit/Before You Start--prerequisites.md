---
title: "Before You Start"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/prerequisites
fileName: prerequisites
lang: en
section: "Guides and API references > Guides > System > Security > User Authentication Kit"
updated: "2026-12-02 11:52:41"
---
# Before You Start

Before you get started, learn about the development process.

- [Obtain supported authentication capabilities](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/obtain-supported-authentication-capabilities).
- [Initiate a request for user authentication and obtain the authentication result](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/start-authentication).
- Verify and use the authentication result. For details, see [Key Access Control via Secondary Authentication](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-identity-authentication-overview).
- (Optional) [Cancel authentication](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cancel-authentication).
- (Optional) [Apply custom authentication](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/apply-custom-authentication).

#### Requesting Permissions

Before developing an application capable of user authentication based on biometric features (such as face and fingerprints), you must apply for the ohos.permission.ACCESS_BIOMETRIC permission.

This permission is a system_grant permission and must be declared in the **requestPermissions** tag in the **module.json5** file. For details, see [Declaring Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions).

To query and subscribe to user recognition results, you must request ohos.permission.ACCESS_USER_PASSIVE_RECOGNITION, which is also authorized in system_grant mode.
