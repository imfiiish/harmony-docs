---
title: "Development Preparations"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/dataguard-preparations
fileName: dataguard-preparations
lang: en
section: "Guides and API references > Guides > System > Security > Enterprise Data Guard Kit"
updated: "2026-12-02 11:52:41"
---
# Development Preparations

#### Preparing the environment:

- HarmonyOS: HarmonyOS NEXT Developer Beta 1 or later
- DevEco Studio: DevEco Studio NEXT Developer Beta 1 or later
- HarmonyOS SDK: HarmonyOS NEXT Developer Beta 1 SDK or later

#### Applying for Qualification

Before you start developing an app, configure your project and app information in AppGallery Connect. including:

- [Register a HUAWEI ID](https://developer.huawei.com/consumer/en/doc/start/registration-and-verification-0000001053628148) and complete [enterprise identity verification](https://developer.huawei.com/consumer/en/doc/start/edrna-0000001062678489).
- [Create a project](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-create-project-0000002242804048). Under the project, [create a HarmonyOS app](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-create-app-0000002247955506).
- Apply for an enterprise MDM app release certificate and an enterprise MDM app release profile.

#### Requesting Permissions

Before applying for permissions, ensure that the [basic principles for using permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-permission-mgmt-overview#basic-principles-for-using-permissions) are met. Then, apply for the development permissions required by the app under **requestPermissions** in the [module.json5 configuration file](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file) of the module of the project.

| App Capability | Required Permission |
| --- | --- |
| Hierarchical file management | ohos.permission.FILE_GUARD_MANAGER ohos.permission.SET_FILE_GUARD_POLICY |
| Enterprise recovery key | ohos.permission.ENTERPRISE_RECOVERY_KEY |

For example:

```
"requestPermissions": [
  {
    "name": "ohos.permission.FILE_GUARD_MANAGER"
  },
  {
    "name": "ohos.permission.SET_FILE_GUARD_POLICY"
  },
  {
    "name": "ohos.permission.ENTERPRISE_RECOVERY_KEY"
  }
]
```
