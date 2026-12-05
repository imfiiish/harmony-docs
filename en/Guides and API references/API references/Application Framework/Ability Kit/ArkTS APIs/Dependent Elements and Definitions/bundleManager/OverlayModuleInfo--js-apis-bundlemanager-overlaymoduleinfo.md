---
title: "OverlayModuleInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-overlaymoduleinfo
fileName: js-apis-bundlemanager-overlaymoduleinfo
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Dependent Elements and Definitions > bundleManager"
updated: "2026-12-02 12:00:09"
---
# OverlayModuleInfo

The module provides information about a module with the overlay feature. An application can obtain such information through [overlay.getOverlayModuleInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-overlay#overlaygetoverlaymoduleinfo).

The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { overlay } from '@kit.AbilityKit';
```

#### OverlayModuleInfo

**System capability**: SystemCapability.BundleManager.BundleFramework.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| bundleName | string | Yes | No | Bundle name of the application to which the module with the overlay feature belongs. |
| moduleName | string | Yes | No | Name of the module with the overlay feature. |
| targetModuleName | string | Yes | No | Name of the target module specified by the overlay feature, that is, the name of the module whose resources are to be replaced by the overlay package. |
| priority | number | Yes | No | Priority of the module with the overlay feature. The value is an integer ranging from 1 to 100. A larger value indicates a higher priority. |
| state | number | Yes | No | Whether the module with the overlay feature is [disabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-overlay#overlaysetoverlayenabled). The value **0** means that the module with the overlay feature is disabled, and **1** means the opposite. |
