---
title: "ProcessInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-app-processinfo
fileName: js-apis-inner-app-processinfo
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > FA Model > app"
updated: "2026-12-02 11:59:33"
---
# ProcessInfo

The module defines process information. You can use [getProcessInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-app-context#contextgetprocessinfo7) to obtain information about the processes running on the current ability.

The initial APIs of this module are supported since API version 7. The APIs of this module can be used only in the FA model. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import featureAbility from '@ohos.ability.featureAbility';
```

#### Attributes

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| pid | number | No | No | Process ID. |
| processName | string | No | No | Process name. |

**Example**

```
import featureAbility from '@ohos.ability.featureAbility';

let context = featureAbility.getContext();
context.getProcessInfo((error, data) => {
    if (error && error.code !== 0) {
        console.error(`getProcessInfo fail, error: ${JSON.stringify(error)}`);
    } else {
        console.info(`getProcessInfo success, data: ${JSON.stringify(data)}`);
        let pid = data.pid;
        let processName = data.processName;
    }
});
```
