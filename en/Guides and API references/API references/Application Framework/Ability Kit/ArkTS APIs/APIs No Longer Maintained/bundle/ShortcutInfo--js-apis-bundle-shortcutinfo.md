---
title: "ShortcutInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundle-shortcutinfo
fileName: js-apis-bundle-shortcutinfo
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > APIs No Longer Maintained > bundle"
updated: "2026-12-02 12:00:06"
---
# ShortcutInfo

The module defines shortcut information configured in the configuration file. For the [FA model](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ability-terminology#fa-model), the information is configured in the [config.json](https://developer.huawei.com/consumer/en/doc/lite-wearable-guides/application-configuration-file-overview-fa) file. For the [stage model](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ability-terminology#stage-model), the information is configured in the configuration file under **resources/base/profile** in the development view.

The initial APIs of this module are supported since API version 7. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The APIs of this module have been deprecated since API version 9. You are advised to use [bundleManager-ShortcutInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-shortcutinfo) instead.

#### ShortcutInfo(deprecated)

This API has been supported since API version 7 and deprecated since API version 9. You are advised to use [bundleManager-ShortcutInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-shortcutinfo#shortcutinfo-1) instead.

**System capability**: SystemCapability.BundleManager.BundleFramework

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| id | string | Yes | No | ID of the application to which the shortcut belongs. |
| bundleName | string | Yes | No | Name of the bundle that contains the shortcut. |
| hostAbility | string | Yes | No | Local ability information of the shortcut. |
| icon | string | Yes | No | Icon of the shortcut. |
| iconId8+ | number | Yes | No | Icon ID of the shortcut. |
| label | string | Yes | No | Name of the shortcut. |
| labelId8+ | number | Yes | No | Name ID of the shortcut. |
| disableMessage | string | Yes | No | Message displayed when the shortcut is disabled. |
| wants | Array<ShortcutWant> | Yes | No | Want list for the shortcut. |
| isStatic | boolean | Yes | Yes | Whether the shortcut is static. **true** if static, **false** otherwise. |
| isHomeShortcut | boolean | Yes | Yes | Whether the shortcut is a home shortcut. **true** if the shortcut is a home shortcut, **false** otherwise. |
| isEnabled | boolean | Yes | Yes | Whether the shortcut is enabled. **true** if enabled, **false** otherwise. |
