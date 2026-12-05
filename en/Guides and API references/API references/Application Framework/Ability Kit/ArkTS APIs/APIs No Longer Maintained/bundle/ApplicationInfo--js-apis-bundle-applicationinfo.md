---
title: "ApplicationInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundle-applicationinfo
fileName: js-apis-bundle-applicationinfo
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > APIs No Longer Maintained > bundle"
updated: "2026-12-02 11:59:22"
---
# ApplicationInfo

The module provides application information. Unless otherwise specified, the information is obtained through [bundle.getApplicationInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundle#bundlegetapplicationinfodeprecated).

The initial APIs of this module are supported since API version 7. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The APIs of this module have been deprecated since API version 9. You are advised to use [bundleManager-ApplicationInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-applicationinfo) instead.

#### ApplicationInfo(deprecated)

This API has been supported since API version 7 and deprecated since API version 9. You are advised to use [bundleManager-ApplicationInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-applicationinfo#applicationinfo-1) instead.

**System capability**: SystemCapability.BundleManager.BundleFramework

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| name | string | Yes | No | Application name. |
| description | string | Yes | No | Application description. |
| descriptionId | number | Yes | No | ID of the application description. |
| systemApp | boolean | Yes | No | Whether the application is a system application. **true** if yes, **false** otherwise. |
| enabled | boolean | Yes | No | Whether the application is enabled. **true** if enabled, **false** otherwise. |
| label | string | Yes | No | Application label. |
| labelId | string | Yes | No | ID of the application label. |
| icon | string | Yes | No | Application icon. |
| iconId | string | Yes | No | ID of the application icon. |
| process | string | Yes | No | Process name. |
| supportedModes | number | Yes | No | Modes supported by the application. Currently, only the **drive** mode is defined. This attribute applies only to telematics devices. |
| moduleSourceDirs | Array<string> | Yes | No | Relative paths for storing application resources. Do not access resource files using concatenated paths. Use [@ohos.resourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resource-manager) instead. |
| permissions | Array<string> | Yes | No | Permissions required for accessing the application. The value is obtained by passing in GET_APPLICATION_INFO_WITH_PERMISSION to [bundle.getApplicationInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundle#bundlegetapplicationinfodeprecated). |
| moduleInfos | Array<[ModuleInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundle-moduleinfo)> | Yes | No | Application module information. |
| entryDir | string | Yes | No | Path for storing application files. Do not access resource files using concatenated paths. Use [@ohos.resourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resource-manager) instead. |
| codePath8+ | string | Yes | No | Installation directory of the application. Do not access resource files using concatenated paths. Use [@ohos.resourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resource-manager) instead. |
| metaData8+ | Map<string, Array<[CustomizeData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundle-customizedata)>> | Yes | No | Custom metadata of the application. The value is obtained by passing in GET_APPLICATION_INFO_WITH_METADATA to [bundle.getApplicationInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundle#bundlegetapplicationinfodeprecated). |
| removable8+ | boolean | Yes | No | Whether the application is removable. **true** if removable, **false** otherwise. |
| accessTokenId8+ | number | Yes | No | Access token ID of the application. |
| uid8+ | number | Yes | No | UID of the application. |
| entityType | string | Yes | No | Type of the application, for example, gaming, social networking, movies, and news. |
