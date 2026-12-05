---
title: "Preparations"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/enterprisethreatprotection-prepare
fileName: enterprisethreatprotection-prepare
lang: en
section: "Guides and API references > Guides > System > Security > Enterprise Threat Protection Kit"
updated: "2026-12-02 11:52:41"
---
# Preparations

#### Applying for Qualification

Before you start developing an app, configure your project and app information in AppGallery Connect, including:

- [Register a HUAWEI ID](https://developer.huawei.com/consumer/en/doc/start/registration-and-verification-0000001053628148) and complete [enterprise identity verification](https://developer.huawei.com/consumer/en/doc/start/edrna-0000001062678489).
- [Create a project](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-create-project-0000002242804048). Under the project, [create a HarmonyOS app](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-create-app-0000002247955506).
- Apply for an enterprise app release certificate and an enterprise app release profile.

#### Applying for Permissions

Before applying for permissions, ensure that the [basic principles for using permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-permission-mgmt-overview#basic-principles-for-using-permissions) are met. Then, declare development permissions required by the app under **requestPermissions** in the [module.json5 configuration file](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file) of the module of the project. To use the virus detection and handling capabilities, apply for the [ohos.permission.SCAN_REMEDIATE_VIRUS](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-enterprise-apps#ohospermissionscan_remediate_virus) permission. This permission is available only to enterprise antivirus software. The following is an example of the permission application code:

```
"requestPermissions": [
  {
    "name": "ohos.permission.SCAN_REMEDIATE_VIRUS"
  }
]
```
