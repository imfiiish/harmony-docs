---
title: "ProcessInformation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-processinformation
fileName: js-apis-inner-application-processinformation
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Dependent Elements and Definitions > application"
updated: "2026-12-02 12:00:21"
---
# ProcessInformation

The module defines the process information. The information can be obtained through [getRunningProcessInformation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-appmanager#appmanagergetrunningprocessinformation) of appManager.

The initial APIs of this module are supported since API version 9. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { appManager } from '@kit.AbilityKit';
```

#### Properties

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| pid | number | No | No | Process ID. **Atomic service API**: This API can be used in atomic services since API version 11. |
| uid | number | No | No | UID of the application. **Atomic service API**: This API can be used in atomic services since API version 11. |
| processName | string | No | No | Process name. **Atomic service API**: This API can be used in atomic services since API version 11. |
| bundleNames | Array<string> | No | No | Names of all running bundles in the process. **Atomic service API**: This API can be used in atomic services since API version 11. |
| state10+ | [appManager.ProcessState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-appmanager#processstate10) | No | No | Running status of the process. **Atomic service API**: This API can be used in atomic services since API version 11. |
| bundleType12+ | [bundleManager.BundleType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager#bundletype) | No | No | Type of the bundle running in the process. **Atomic service API**: This API can be used in atomic services since API version 12. |
| appCloneIndex12+ | number | No | Yes | Index of an application clone. **Atomic service API**: This API can be used in atomic services since API version 12. |

**Example**

```
import { appManager } from '@kit.AbilityKit';

appManager.getRunningProcessInformation((error, data) => {
  if (error) {
    console.error(`getRunningProcessInformation fail, error: ${JSON.stringify(error)}`);
  } else {
    console.info(`getRunningProcessInformation success, data: ${JSON.stringify(data)}`);
  }
});
```
