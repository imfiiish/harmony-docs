---
title: "EnterpriseAdminExtensionAbility Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/mdm-kit-admin
fileName: mdm-kit-admin
lang: en
section: "Guides and API references > Guides > System > Basic Functions > MDM Kit"
updated: "2026-12-02 11:52:48"
---
# EnterpriseAdminExtensionAbility Development

#### Introduction

**EnterpriseAdminExtensionAbility** is an essential component for device administrator applications. When developing an MDM device administrator application, you need to create an **EnterpriseAdminExtensionAbility** instance and implement MDM service logic in this instance. **EnterpriseAdminExtensionAbility** implements notifications of system management status changes and defines the callbacks to be invoked when a device administrator application is enabled or disabled or an application is installed or uninstalled.

#### Available APIs

The following are the APIs used in this development example. For more APIs and usage, see [EnterpriseAdminExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterpriseadminextensionability).

| API | Description |
| --- | --- |
| [onAdminEnabled(): void](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterpriseadminextensionability#onadminenabled) | Called when a device administrator application is enabled. |
| [onAdminDisabled(): void](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterpriseadminextensionability#onadmindisabled) | Called when a device administrator application is disabled. |
| [onBundleAdded(bundleName: string): void](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterpriseadminextensionability#onbundleadded) | Called when an application is installed. |
| [onBundleRemoved(bundleName: string): void](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterpriseadminextensionability#onbundleremoved) | Called when an application is uninstalled. |
| [onDeviceAdminEnabled(bundleName: string): void](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterpriseadminextensionability#ondeviceadminenabled23) | Called when a common device administrator application is enabled. |
| [onDeviceAdminDisabled(bundleName: string): void](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterpriseadminextensionability#ondeviceadmindisabled23) | Called when a common device administrator application is disabled. |

#### How to Develop

Create a project. The project structure is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/18oItXkXQ6eWlvZ8xgiamQ/en-us_image_0000002828669725.png?HW-CC-KV=V1&HW-CC-Date=20261205T130441Z&HW-CC-Expire=31536000000&HW-CC-Sign=6465C31EA3B1DCA535BC44294E293088C2F9E89C4BB61ADCBEDE5505603293D4)

Create an **ExtensionAbility** of the **EnterpriseAdmin** type, that is, an **EnterpriseAdminExtensionAbility** instance.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/Q3cuLhM7SMKil8OdP2USBg/en-us_image_0000002800269840.png?HW-CC-KV=V1&HW-CC-Date=20261205T130441Z&HW-CC-Expire=31536000000&HW-CC-Sign=F908F2F3C3CA90DB3F1CFDD72EA833532BEAB61D0B8ECAC7613F51B4BF855C38)

Open the **EnterpriseAdminAbility.ets** file, import the **EnterpriseAdminExtensionAbility** module, enable it to inherit from the **EnterpriseAdminExtensionAbility** module, and define callbacks, such as **onAdminEnabled()** and **onAdminDisabled()**. When the device administrator application is enabled or disabled, the callback will be invoked to receive notifications.

```
import { EnterpriseAdminExtensionAbility } from '@kit.MDMKit';
// ...

export default class EnterpriseAdminAbility extends EnterpriseAdminExtensionAbility {
  // ...

  // Callback to be invoked when the device administrator application is enabled. Initialization policy can be set in this callback.
  onAdminEnabled() {
    console.info('onAdminEnabled');
    // ...
  }

  // Callback to be invoked when the device administrator application is disabled. This callback can be used to notify the enterprise administrator application that the device is no longer under management.
  onAdminDisabled() {
    console.info('onAdminDisabled');
    // ...
  }

  // Callback to be invoked when an application is installed. This callback can be used to report events.
  onBundleAdded(bundleName: string) {
    console.info('EnterpriseAdminAbility onBundleAdded bundleName:' + bundleName);
  }

  // Callback to be invoked when an application is uninstalled. This callback can be used to report events.
  onBundleRemoved(bundleName: string) {
    console.info('EnterpriseAdminAbility onBundleRemoved bundleName:' + bundleName);
  }

  // Callback for standard device management app activation. You can set initialization policies in this callback.
  onDeviceAdminEnabled(bundleName: string) {
    console.info('EnterpriseAdminAbility onDeviceAdminEnabled bundleName:' + bundleName);
  }

  // Callback for standard device management app deactivation. You can notify the enterprise administrator that the device is unmanaged in this callback.
  onDeviceAdminDisabled(bundleName: string) {
    console.info('EnterpriseAdminAbility onDeviceAdminDisabled bundleName:' + bundleName);
  }
};
```

In the [module.json5](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file) file of the project module, register **EnterpriseAdminAbility** as **ExtensionAbility**, and set **type** to **enterpriseAdmin** and **srcEntry** to the code path of the **ExtensionAbility** component.

```
"extensionAbilities": [
  {
    "name": "EnterpriseAdminAbility",
    "type": "enterpriseAdmin",
    "exported": true,
    "srcEntry": "./ets/enterpriseadminability/EnterpriseAdminAbility.ets"
  }
],
```
