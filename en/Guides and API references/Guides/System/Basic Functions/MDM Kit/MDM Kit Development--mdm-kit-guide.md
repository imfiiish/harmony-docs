---
title: "MDM Kit Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/mdm-kit-guide
fileName: mdm-kit-guide
lang: en
section: "Guides and API references > Guides > System > Basic Functions > MDM Kit"
updated: "2026-12-02 11:52:42"
---
# MDM Kit Development

#### Introduction

MDM Kit provides device management capabilities for [MDM apps](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/mdm-kit-term#mdm-app), including enterprise device management and event listening, app management, disable management, security management, device settings, device control, device information obtaining, hardware peripheral management, system management, and network communication management. For details about the specific APIs, see [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/mdm-arkts).

A device administrator application is an application with the [EnterpriseAdminExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/mdm-kit-admin).

#### How to Develop

To develop a device administrator application, perform the following steps:

1. Apply for qualification.
2. Create an **EnterpriseAdminExtensionAbility** instance.
3. Declare the permissions required.
4. Develop and debug MDM functionalities.
5. Distribute and deploy the app.

#### Applying for Qualification

Before you start developing an app, configure your project and app information in AppGallery Connect, including:

- Register as an enterprise developer.
- Create a project and create an application.
- Apply for the MDM app certificate and profile.

#### Creating an **EnterpriseAdminExtensionAbility** Instance

For details, see [EnterpriseAdminExtensionAbility Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/mdm-kit-admin).

#### Declaring Required Permissions

Before declaring the required permissions, ensure that the [basic principles for using permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-permission-mgmt-overview#basic-principles-for-using-permissions) are met. Then, declare the permissions required by the application under **requestPermissions** in the [module.json5](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file) file of the module of the project. Example:

```
"requestPermissions": [
// ···
  {
    "name": "ohos.permission.ENTERPRISE_MANAGE_RESTRICTIONS"
  },
// ···
],
```

The required permissions vary with the API to call. For details, see [@ohos.enterprise.adminManager (Administrator Permission Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-adminmanager) and other related APIs.

Apply for the declared MDM permission when applying for the certificate and profile of the MDM application. Otherwise, the application cannot obtain the permission.

#### Developing MDM Functionalities

1. Import modules. MDM Kit provides a wide variety of APIs for application management, communication management, security management, feature restriction management, system management, device settings and query, device control, and more. Import related modules based on service requirements. In this example, **adminManager** and **restrictions** are imported.
  ```
  import { adminManager, restrictions } from '@kit.MDMKit';
  ```
2. Call APIs to implement related functionalities. For example, disable Wi-Fi for devices.
  ```
  import { adminManager, restrictions } from '@kit.MDMKit';
  // ...
  import { Want } from '@kit.AbilityKit';
  // ...
    private wantTemp: Want = {
      bundleName: 'com.example.mdmsample',
      abilityName: 'EnterpriseAdminAbility',
    };
    // ...
      try {
        restrictions.setDisallowedPolicy(this.wantTemp, restrictions.FeatureForDevice.WIFI, isDisallow);
        console.info(isDisallow ? 'disable wifi success.' : 'enable wifi success.');
        // ...
      } catch (err) {
        console.error('setDisallowedPolicy fail.');
        // ...
      }
  ```

#### Debugging

The MDM APIs can be called only after the **EnterpriseAdminExtensionAbility** is enabled. During the debugging process, you can use the following hdc commands to enable and disable an **EnterpriseAdminExtensionAbility**:

```
# Enable a super administrator application.
hdc shell edm enable-admin -n Bundle_name -a EnterpriseAdminExtensionAbility_class_name
# Enable a BYOD device administrator application.
hdc shell edm enable-admin -n Bundle_name -a EnterpriseAdminExtensionAbility_class_name -t byod
# Starting from API version 23, this command can enable an application as a regular device administrator application. This command applies to PCs/2-in-1 devices, and an error message will be displayed if it is used on other device types.
hdc shell edm enable-admin -n Bundle_name -a EnterpriseAdminExtensionAbility_class_name -t da
# Disable an EnterpriseAdminExtensionAbility.
hdc shell edm disable-admin -n Bundle_name
```

An MDM application must be installed under the primary user (with account ID 100) to be enabled properly.

Only one super device administrator application can be enabled on a device.

BYOD, or Bring Your Own Device, allows enterprise employees to use their own mobile devices, such as laptops, tablets, and smartphones, on premises to obtain internal information and operate authorized enterprise applications.

The qualification application must be complete before the debugging.

#### Distributing and Deploying the App

Apply for commercial use of the developed and debugged MDM app.

Deploy the MDM app that has been released for commercial use on devices.
