---
title: "EnterpriseAdminExtensionContext (Enterprise Device Management Extension Context)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-application-enterpriseadminextensioncontext
fileName: js-apis-application-enterpriseadminextensioncontext
lang: en
section: "Guides and API references > API references > System > Basic Functions > MDM Kit > ArkTS APIs > application"
updated: "2026-12-02 12:02:17"
---
# EnterpriseAdminExtensionContext (Enterprise Device Management Extension Context)

EnterpriseAdminExtensionContext is exported as a type in the @ohos.enterprise.common module. For details about the interface definition, see this document.

**EnterpriseAdminExtensionContext** is the context of [EnterpriseAdminExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterpriseadminextensionability) and inherits from [ExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-extensioncontext).

When an **EnterpriseAdminExtensionAbility** component is instantiated, the system automatically creates the corresponding **EnterpriseAdminExtensionContext**. You can use this **EnterpriseAdminExtensionContext** to obtain the sandbox path of the app and start other components. This context can only be used within the current **EnterpriseAdminExtensionAbility** and cannot be transferred to other components.

The initial APIs of this module are supported since API version 23. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The APIs of this module can be used only in the stage model.

The APIs of this module are open only to the device administrator application, and the device administrator application must be activated before the APIs are called. For details, see [MDM Kit Development Guide](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/mdm-kit-guide).

#### Modules to Import

```
import { common } from '@kit.MDMKit';
```

#### EnterpriseAdminExtensionContext

Context of the [EnterpriseAdminExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterpriseadminextensionability) component. It inherits from [ExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-extensioncontext).

#### startAbilityByAdmin

startAbilityByAdmin(admin: Want, want: Want): Promise<void>

Starts another component silently in the [EnterpriseAdminExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterpriseadminextensionability) component (without requiring user confirmation). It supports [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability) and [AppServiceExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-appserviceextensionability). After the call is successful, the target component is started and enters the running state. This API uses a promise to return the result asynchronously.

- Only third-party app components are supported; system app components are not supported.
- The component to start must be visible to external parties, that is, the **exported** field in the **module.json5** file must be set to **true**.
- [Implicit Want launch](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ability-terminology#implicit-want-launch) is not supported.
- If the **UIAbility** to start has permission protection, you need to apply for the corresponding permission.

**Required permissions:** ohos.permission.ENTERPRISE_START_ABILITIES

**System capability**: SystemCapability.Customization.EnterpriseDeviceManager

**Model restriction**: This API can be used only in the stage model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| admin | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) | Yes | Enterprise Device Management Extension component. The admin parameter must pass in the Enterprise Device Management Extension component information of the current application. The Want must contain the abilityName of the current application's Enterprise Device Management Extension capability and the bundleName of the application to which it belongs. After this parameter is set, the system uses it to verify the device administrator identity and permissions of the caller. |
| want | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) | Mandatory | Required information for starting a component. Want must contain abilityName of the enterprise device management extension ability and bundleName of the application where it resides. After being set, the system locates the target application based on bundleName, and locates and starts the target component based on abilityName. |

**Return values**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. If the component fails to be started, an error object is thrown. |

**Error codes**

For details about the error codes, see [Enterprise Device Management Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprisedevicemanager) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 9200001 | The application is not an administrator application of the device. |
| 9200014 | Failed to start the ability. |
| 9200015 | The ability does not exist. |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Failed to call the API due to limited device capabilities. |

**Example**

The information about the component to start must be configured in the module.json5 file. The permissions field is optional. Replace it or leave it empty based on the actual situation.

```
"abilities": [
  {
    "name": "MainAbility",
    "srcEntry": "./ets/MainAbility/MainAbility.ts",
    "description": "$string:MainAbility_desc",
    "icon": "$media:icon",
    "label": "$string:MainAbility_label",
    "startWindowIcon": "$media:icon",
    "startWindowBackground": "$color:white",
    "exported": true,
    // Identify the permission information of the current Ability component. When other applications access this Ability, they need to apply for the corresponding permission.
    // "permissions": [
    //   "ohos.permission.EXAMPLE_PERMISSION"
    // ]
  }
]
```

The caller app must request the corresponding permissions in the module.json5 file. When starting a component in another application, the caller application must obtain the permissions required by the component.

```
"requestPermissions": [
  // When starting a component of another application, apply for the permission identified by the component.
  // {
  //   "name": "ohos.permission.EXAMPLE_PERMISSION"
  // },
  {
    "name": "ohos.permission.ENTERPRISE_START_ABILITIES"
  }
]
```

```
import { EnterpriseAdminExtensionAbility } from '@kit.MDMKit';
import { preferences } from '@kit.ArkData';
import { Want } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';

/**
 * EnterpriseAdminExtensionAbility
 */
export default class EnterpriseAdminAbility extends EnterpriseAdminExtensionAbility {
  onAdminEnabled() {
    // Replace with the actual value.
    let admin: Want = {
      bundleName: 'com.example.myapplication',
      abilityName: 'EnterpriseAdminAbility'
    };
    // Replace with the actual value.
    let want: Want = {
      bundleName: 'com.example.myotherapplication',
      abilityName: 'MainAbility'
    };
    this.context.startAbilityByAdmin(admin, want).catch((err: BusinessError) => {
      console.error(`Failed to start an ability. Code: ${err.code}, message: ${err.message}`);
    });
    
    // Obtain the application file path through context.
    let preferencesDir = this.context.preferencesDir;
    console.info(`preferencesDir: ` + preferencesDir);
    
    // Obtain the preferences data through context.
    let options: preferences.Options = {
      // Replace with the actual value.
      name: "key"
    };
    try {
      let preference = preferences.getPreferencesSync(this.context, options);
      // Replace with the actual value.
      preference.putSync("key", "value");
      preference.flushSync();
    
      // Replace with the actual value.
      let value: string = preference.getSync('key', 'default') as string;
      console.info(`get preferences value: ${value}`);
    } catch (error) {
      console.error('get preference fail');
    }
  }
}
```
