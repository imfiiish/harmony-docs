---
title: "@performance/hp-arkui-use-id-in-get-resource-sync-api"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_hp-arkui-use-id-in-get-resource-sync-api
fileName: ide_hp-arkui-use-id-in-get-resource-sync-api
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @performance: Performance Rules"
updated: "2026-12-03 06:51:59"
---
# @performance/hp-arkui-use-id-in-get-resource-sync-api

Use the **getColorSync** and **getStringSync** overloads that accept an **id** parameter.

In scenarios where functions are time-consuming, modify the code according to this rule whenever possible.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@performance/hp-arkui-use-id-in-get-resource-sync-api": "suggestion",
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
import { BusinessError } from '@ohos.base';

try {
  // Color resource configured in local resources
  this.context.resourceManager.getColorSync($r('app.color.test').id);
} catch (error) {
  let code = (error as BusinessError).code;
  let message = (error as BusinessError).message;
  console.error(`getColorSync failed, error code: ${code}, message: ${message}.`);
}
```

#### Example of Incorrect Code

```
import { BusinessError } from '@ohos.base';

try {
  // Color resource configured in local resources
  this.context.resourceManager.getColorSync($r('app.color.test'));
} catch (error) {
  let code = (error as BusinessError).code;
  let message = (error as BusinessError).message;
  console.error(`getColorSync failed, error code: ${code}, message: ${message}.`);
}
```

#### Rule Set

```
plugin:@performance/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
