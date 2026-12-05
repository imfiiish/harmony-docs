---
title: "@ohos.bundle.launcherBundleManager (launcherBundleManager Module)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-launcherbundlemanager
fileName: js-apis-launcherbundlemanager
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Both Models (Recommended)"
updated: "2026-12-02 11:58:38"
---
# @ohos.bundle.launcherBundleManager (launcherBundleManager Module)

The module providers APIs for launcher applications (applications with icons on the home screen) to obtain the [launcher ability information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-launcherabilityinfo).

The initial APIs of this module are supported since API version 18. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { launcherBundleManager } from '@kit.AbilityKit';
```

#### launcherBundleManager.getLauncherAbilityInfoSync

getLauncherAbilityInfoSync(bundleName: string, userId: number) : Array<[LauncherAbilityInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-launcherabilityinfo)>

Obtains the [launcher ability information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-launcherabilityinfo) based on the given bundle name and user ID.

**Required permissions**: ohos.permission.GET_BUNDLE_INFO_PRIVILEGED

**System capability**: SystemCapability.BundleManager.BundleFramework.Launcher

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| bundleName | string | Yes | Bundle name. |
| userId | number | Yes | User ID, which can be obtained by calling [getOsAccountLocalId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-osaccount#getosaccountlocalid9). |

**Returns**

| Type | Description |
| --- | --- |
| Array<[LauncherAbilityInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-launcherabilityinfo)> | Array of the [LauncherAbilityInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-launcherabilityinfo) objects obtained. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Bundle Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-bundle).

| ID | Error Message |
| --- | --- |
| 201 | Verify permission denied. |
| 801 | Capability not support. |
| 17700001 | The specified bundle name is not found. |
| 17700004 | The specified user ID is not found. |

**Example**

```
import { launcherBundleManager } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';

try {
  let data = launcherBundleManager.getLauncherAbilityInfoSync("com.example.demo", 100);
  console.info("data is " + JSON.stringify(data));
} catch (errData) {
  let code = (errData as BusinessError).code;
  let message = (errData as BusinessError).message;
  console.error(`errData is errCode:${code}  message:${message}`);
}
```

#### LauncherAbilityInfo

type LauncherAbilityInfo = _LauncherAbilityInfo

Defines the information about the launcher ability.

**System capability**: SystemCapability.BundleManager.BundleFramework.Launcher

| Type | Description |
| --- | --- |
| [_LauncherAbilityInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-launcherabilityinfo) | Ability information of the home screen application. |

#### ShortcutInfo20+

type ShortcutInfo = _ShortcutInfo

Defines the shortcut information defined in the [module.json5](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#shortcuts) file of the application.

**System capability**: SystemCapability.BundleManager.BundleFramework.Launcher

| Type | Description |
| --- | --- |
| [_ShortcutInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-shortcutinfo#shortcutinfo-1) | Shortcut information defined in the **module.json5** file. |

#### ShortcutWant20+

type ShortcutWant = _ShortcutWant

Defines the target [wants](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#wants) defined in the shortcut configuration.

**System capability**: SystemCapability.BundleManager.BundleFramework.Launcher

| Type | Description |
| --- | --- |
| [_ShortcutWant](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-shortcutinfo#shortcutwant) | Target [wants](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#wants) defined in the shortcut configuration. |

#### ParameterItem20+

type ParameterItem = _ParameterItem

Defines the custom data in the shortcut configuration.

**System capability**: SystemCapability.BundleManager.BundleFramework.Launcher

| Type | Description |
| --- | --- |
| [_ParameterItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-shortcutinfo#parameteritem) | Custom data in the shortcut configuration. |
