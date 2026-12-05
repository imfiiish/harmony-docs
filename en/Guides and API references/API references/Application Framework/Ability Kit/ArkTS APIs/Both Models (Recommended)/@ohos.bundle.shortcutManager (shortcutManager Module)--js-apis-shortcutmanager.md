---
title: "@ohos.bundle.shortcutManager (shortcutManager Module)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-shortcutmanager
fileName: js-apis-shortcutmanager
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Both Models (Recommended)"
updated: "2026-12-02 11:58:43"
---
# @ohos.bundle.shortcutManager (shortcutManager Module)

This module provides the application's management capabilities for [shortcuts](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/typical-scenario-configuration), including setting whether a shortcut is displayed. Through shortcuts, users can quickly launch specific features of an app from the home screen, improving the app's ease of use and user retention. Typical usage scenarios include: providing users with quick access to frequently used features, dynamically adjusting the display of shortcuts based on user habits, etc.

The initial APIs of this module are supported since API version 20. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { shortcutManager } from '@kit.AbilityKit';
```

#### shortcutManager.setShortcutVisibleForSelf

setShortcutVisibleForSelf(id: string, visible: boolean) : Promise<void>

Sets whether to display the specified shortcut for the current application. This API uses a promise to return the result.

**System capability**: SystemCapability.BundleManager.BundleFramework.Launcher

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| id | string | Yes | Shortcut ID, which is the value of the **shortcutId** field under the **shortcuts** tag in the [module.json5](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file) file. The value is a string of up to 63 bytes. |
| visible | boolean | Yes | Whether to display the shortcut. **true** to display, **false** otherwise. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Bundle Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-bundle).

| ID | Error Message |
| --- | --- |
| 17700070 | The specified shortcut id is illegal. |

**Example**

```
import { shortcutManager } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';

// Replace it with the shortcutId field under the shortcuts tag of the module.json5 file.
shortcutManager.setShortcutVisibleForSelf("shortcut_id", false)
  .then(() => {
    console.info('setShortcutVisibleForSelf success');
  }).catch((err: BusinessError) => {
  console.error(`setShortcutVisibleForSelf errData is errCode:${err.code}  message:${err.message}`);
});
```

#### shortcutManager.getAllShortcutInfoForSelf

getAllShortcutInfoForSelf(): Promise<Array<ShortcutInfo>>

Obtains all the shortcut information defined in the [configuration](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#shortcuts) file of the current application. This API uses a promise to return the result.

**System capability**: SystemCapability.BundleManager.BundleFramework.Launcher

**Return value**

| Type | Description |
| --- | --- |
| Promise<Array<[ShortcutInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-shortcutinfo)>> | Promise that returns all the shortcut information defined in the configuration file. |

**Example**

```
import { shortcutManager } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';

shortcutManager.getAllShortcutInfoForSelf()
  .then((data: shortcutManager.ShortcutInfo[]) => {
    console.info('getAllShortcutInfoForSelf shortcut data is' + JSON.stringify(data));
  }).catch((err: BusinessError) => {
  console.error(`getAllShortcutInfoForSelf errData is errCode:${err.code}  message:${err.message}`);
});
```

#### shortcutManager.isShortcutSupported

isShortcutSupported(): boolean

Checks whether the current device supports shortcuts.

**Since:** 26.0.0

**System capability:** SystemCapability.BundleManager.BundleFramework.Launcher

**Model restriction**: This API can be used only in the stage model.

**Return value**

| Type | Description |
| --- | --- |
| boolean | Indicates whether the current device supports shortcuts. The return value **true** indicates that the current device supports shortcuts; the return value **false** indicates that the current device does not support shortcuts. |

**Example**

```
import { shortcutManager } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';

try {
  let data = shortcutManager.isShortcutSupported();
  console.info('isShortcutSupported data is' + JSON.stringify(data));
} catch (err) {
  let message = (err as BusinessError).message;
  console.error(`isShortcutSupported errData is errCode:${err.code}  message:${err.message}`);
}
```

#### ShortcutInfo

type ShortcutInfo = _ShortcutInfo

Defines the shortcut information defined in the [module.json5](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#shortcuts) file of the application.

**System capability**: SystemCapability.BundleManager.BundleFramework.Launcher

| Type | Description |
| --- | --- |
| [_ShortcutInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-shortcutinfo#shortcutinfo-1) | Shortcut information defined in the configuration file. |

#### ShortcutWant

type ShortcutWant = _ShortcutWant

Defines the target [wants](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#wants) defined in the shortcut configuration.

**System capability**: SystemCapability.BundleManager.BundleFramework.Launcher

| Type | Description |
| --- | --- |
| [_ShortcutWant](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-shortcutinfo#shortcutwant) | Target [wants](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#wants) defined in the shortcut configuration. |

#### ParameterItem

type ParameterItem = _ParameterItem

Defines the custom data in the shortcut configuration.

**System capability**: SystemCapability.BundleManager.BundleFramework.Launcher

| Type | Description |
| --- | --- |
| [_ParameterItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-shortcutinfo#parameteritem) | Custom data in the shortcut configuration. |
