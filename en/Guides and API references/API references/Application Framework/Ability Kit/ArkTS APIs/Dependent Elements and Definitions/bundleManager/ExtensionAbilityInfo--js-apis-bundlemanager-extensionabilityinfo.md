---
title: "ExtensionAbilityInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-extensionabilityinfo
fileName: js-apis-bundlemanager-extensionabilityinfo
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Dependent Elements and Definitions > bundleManager"
updated: "2026-12-02 11:59:53"
---
# ExtensionAbilityInfo

The module defines the ExtensionAbility information. An application can obtain its own ExtensionAbility information through [bundleManager.getBundleInfoForSelf](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager#bundlemanagergetbundleinfoforself), with **GET_BUNDLE_INFO_WITH_HAP_MODULE** and **GET_BUNDLE_INFO_WITH_EXTENSION_ABILITY** passed in to [bundleFlags](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager#bundleflag).

The initial APIs of this module are supported since API version 9. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { bundleManager } from '@kit.AbilityKit';
```

#### ExtensionAbilityInfo

**System capability**: SystemCapability.BundleManager.BundleFramework.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| bundleName | string | Yes | No | Bundle name. **Atomic service API**: This API can be used in atomic services since API version 11. |
| moduleName | string | Yes | No | Name of the HAP file to which the ExtensionAbility belongs. **Atomic service API**: This API can be used in atomic services since API version 11. |
| name | string | Yes | No | Name of the ExtensionAbility. **Atomic service API**: This API can be used in atomic services since API version 11. |
| labelId | number | Yes | No | ID of the ExtensionAbility label. **Atomic service API**: This API can be used in atomic services since API version 11. |
| descriptionId | number | Yes | No | ID of the ExtensionAbility description. **Atomic service API**: This API can be used in atomic services since API version 11. |
| iconId | number | Yes | No | ID of the ExtensionAbility icon. **Atomic service API**: This API can be used in atomic services since API version 11. |
| exported | boolean | Yes | No | Whether the ExtensionAbility can be called by other applications. **true** if the ExtensionAbility can be called by other applications, **false** otherwise. **Atomic service API**: This API can be used in atomic services since API version 11. |
| extensionAbilityType | [bundleManager.ExtensionAbilityType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager#extensionabilitytype) | Yes | No | Type of the ExtensionAbility. **Atomic service API**: This API can be used in atomic services since API version 11. |
| permissions | Array<string> | Yes | No | Permissions required for other bundles to call the ExtensionAbility. **Atomic service API**: This API can be used in atomic services since API version 11. |
| applicationInfo | [ApplicationInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-applicationinfo) | Yes | No | Application configuration information . This field is not returned when the [getBundleInfoForSelf](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager#bundlemanagergetbundleinfoforself) or [getBundleInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager#bundlemanagergetbundleinfo14) is used to obtain ExtensionAbilityInfo information. You can obtain the related information by obtaining the [bundleInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-bundleinfo#bundleinfo-1).appInfo object. **Atomic service API**: This API can be used in atomic services since API version 11. |
| metadata | Array<[Metadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-metadata)> | Yes | No | Metadata of the ExtensionAbility. The information can be obtained by passing in **GET_BUNDLE_INFO_WITH_HAP_MODULE**, **GET_BUNDLE_INFO_WITH_EXTENSION_ABILITY**, and **GET_BUNDLE_INFO_WITH_METADATA** to the **bundleFlags** parameter of [getBundleInfoForSelf](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager#bundlemanagergetbundleinfoforself). **Atomic service API**: This API can be used in atomic services since API version 11. |
| enabled | boolean | Yes | No | Whether the ExtensionAbility is enabled. **true** if enabled, **false** otherwise. **Atomic service API**: This API can be used in atomic services since API version 11. |
| readPermission | string | Yes | No | Permission required for reading data from the ExtensionAbility. **Atomic service API**: This API can be used in atomic services since API version 11. |
| writePermission | string | Yes | No | Permission required for writing data to the ExtensionAbility. **Atomic service API**: This API can be used in atomic services since API version 11. |
| extensionAbilityTypeName11+ | string | Yes | No | Type of the ExtensionAbility. For details about available values, see [the type field under the extensionabilities tag](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#extensionabilities). **Atomic service API**: This API can be used in atomic services since API version 11. |
| skills12+ | Array<[Skill](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-skill)> | Yes | No | Skills of the ExtensionAbility. **Atomic service API**: This API can be used in atomic services since API version 12. |
| appIndex12+ | number | Yes | No | Index of an application clone. It takes effect only for cloned applications. |
