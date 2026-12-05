---
title: "@correctness/request-user-authorization-second-time-check"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-request-user-authorization-second-time-check
fileName: ide-request-user-authorization-second-time-check
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @correctness: Correctness Rules"
updated: "2026-12-03 06:51:58"
---
# @correctness/request-user-authorization-second-time-check

Use the [requestPermissionOnSetting()](https://developer.huawei.com/consumer/en/doc/harmonyos-references/api/js-apis-abilityaccessctrl#requestpermissiononsetting12) API to display the permission setting dialog box and guide the user to grant the permission if second-time permission authorization is required.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@correctness/request-user-authorization-second-time-check": "suggestion"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
import { abilityAccessCtrl, common } from '@kit.AbilityKit';

export default class EntryAbility {
  onCreate() {
    const atManager = abilityAccessCtrl.createAtManager();
    const context = getContext(this) as common.UIAbilityContext;

    // First request using requestPermissionsFromUser
    atManager.requestPermissionsFromUser(context, ['ohos.permission.CAMERA']);

    // Second request using requestPermissionOnSetting to display the permission setting dialog box
    atManager.requestPermissionOnSetting(context, ['ohos.permission.CAMERA']);
  }
}
```

#### Example of Incorrect Code

```
import { abilityAccessCtrl, common } from '@kit.AbilityKit';

export default class EntryAbility {
  onCreate() {
    const atManager = abilityAccessCtrl.createAtManager();
    const context = getContext(this) as common.UIAbilityContext;
    // Only requestPermissionsFromUser is called, and requestPermissionOnSetting is not called.
    atManager.requestPermissionsFromUser(context, ['ohos.permission.MICROPHONE']);
    atManager.requestPermissionsFromUser(context, ['ohos.permission.READ_CALENDAR']); 
  }
}
```

#### Rule Set

```
plugin:@correctness/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
