---
title: "LauncherAbilityInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-launcherabilityinfo
fileName: js-apis-bundlemanager-launcherabilityinfo
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Dependent Elements and Definitions > bundleManager"
updated: "2026-12-02 12:00:02"
---
# LauncherAbilityInfo

The module describes the ability information of the launcher application. The information can be obtained by calling [getLauncherAbilityInfoSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-launcherbundlemanager#launcherbundlemanagergetlauncherabilityinfosync).

The initial APIs of this module are supported since API version 18. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { launcherBundleManager } from '@kit.AbilityKit';
```

#### LauncherAbilityInfo

**System capability**: SystemCapability.BundleManager.BundleFramework.Launcher

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| applicationInfo | [ApplicationInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-applicationinfo) | Yes | No | Application information of the launcher ability. |
| elementName | [ElementName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-elementname) | Yes | No | Element name of the launcher ability. |
| labelId | number | Yes | No | Label ID of the launcher ability. |
| iconId | number | Yes | No | Icon ID of the launcher ability. |
| userId | number | Yes | No | User ID of the launcher ability. |
| installTime | number | Yes | No | Timestamp when the launcher ability was installed, in milliseconds. |
