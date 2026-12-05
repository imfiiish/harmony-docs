---
title: "Preparations"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/enterprisespace-preparations
fileName: enterprisespace-preparations
lang: en
section: "Guides and API references > Guides > Application Services > Enterprise Space Kit"
updated: "2026-12-02 11:48:11"
---
# Preparations

#### Preparing the Environment

- HarmonyOS: HarmonyOS 6.0.0 Release or later
- DevEco Studio: DevEco Studio 6.0.0 Release or later
- HarmonyOS SDK: HarmonyOS 6.0.0 Release SDK or later

#### Applying for Qualification

Before you start developing an app, configure your project and app information in AppGallery Connect, including:

- Register a HUAWEI ID and complete [enterprise identity verification](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/mdm-kit-guide#distributing-and-deploying-the-app).
- [Create a project](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-createproject-0000001100334664) and [create a HarmonyOS app](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-createapp-0000001146718717).
- Apply for an enterprise MDM app release certificate and an enterprise MDM app release profile.

#### Applying for Required Permissions

Before requesting permissions, ensure that the [basic principles for using permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-permission-mgmt-overview#basic-principles-for-using-permissions) are met. Then, declare required permissions under **requestPermissions** in the [module.json5 configuration file](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file) of the module of the project.

**Table 1** Permission description

| App Capability | Scenario | Required Permission |
| --- | --- | --- |
| Inter-workspace data transfer | Set and obtain review information using the inter-workspace data transfer APIs. | ohos.permission.ENTERPRISE_FILE_TRANSFER_AUDIT_POLICY_MANAGEMENT |
| Workspace management | Deliver the workspace lifecycle management policy. | ohos.permission.ENTERPRISE_MANAGE_LOCAL_PUBLICSPACES |
| Workspace management | Query workspace information. | ohos.permission.QUERY_LOCAL_WORKSPACES |
| Workspace management | Subscribe to workspace events. | ohos.permission.ENTERPRISE_WORKSPACES_EVENT_SUBSCRIBE |

Example:

```
"requestPermissions": [
  {
    "name": "ohos.permission.ENTERPRISE_FILE_TRANSFER_AUDIT_POLICY_MANAGEMENT"
  },
  {
    "name": "ohos.permission.ENTERPRISE_MANAGE_LOCAL_PUBLICSPACES"
  },
  {
    "name": "ohos.permission.QUERY_LOCAL_WORKSPACES"
  },
  {
    "name": "ohos.permission.ENTERPRISE_WORKSPACES_EVENT_SUBSCRIBE"
  }
]
```
