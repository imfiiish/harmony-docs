---
title: "ModuleInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundle-moduleinfo
fileName: js-apis-bundle-moduleinfo
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > APIs No Longer Maintained > bundle"
updated: "2026-12-02 12:00:02"
---
# ModuleInfo

The ModuleInfo module provides module information of an application.

The initial APIs of this module are supported since API version 7. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The APIs of this module have been deprecated since API version 9. You are advised to use [bundleManager-HapModuleInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-hapmoduleinfo) instead.

#### ModuleInfo(deprecated)

This API has been supported since API version 7 and deprecated since API version 9. You are advised to use [bundleManager-HapModuleInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-hapmoduleinfo#hapmoduleinfo-1) instead.

**System capability**: SystemCapability.BundleManager.BundleFramework

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| moduleName | string | Yes | No | Module name. |
| moduleSourceDir | string | Yes | No | Installation directory. Do not access resource files using concatenated paths. Use [@ohos.resourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resource-manager) instead. |
