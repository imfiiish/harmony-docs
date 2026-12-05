---
title: "@performance/hp-arkui-suggest-use-get-anonymousid-async"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hp-arkui-sg-anonymousid-async
fileName: ide-hp-arkui-sg-anonymousid-async
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @performance: Performance Rules"
updated: "2026-12-03 06:51:59"
---
# @performance/hp-arkui-suggest-use-get-anonymousid-async

Asynchronously obtain the anonymous ID for IFAA passwordless authentication on the main thread.

In scenarios where functions are time-consuming, modify the code according to this rule whenever possible.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@performance/hp-arkui-suggest-use-get-anonymousid-async": "suggestion",
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
import { ifaa } from '@kit.OnlineAuthenticationKit'
import { BusinessError } from '@kit.BasicServicesKit';

// Construct an input parameter following the TLV format defined by IFAA and convert it into a Uint8Array parameter. Here, the arg value needs to be replaced with the actual input parameter.
let arg = new Uint8Array([0]);
let getAnonIdPromise: Promise<Uint8Array> = ifaa.getAnonymousId(arg);
getAnonIdPromise.then(result => {
  console.info("Succeeded in doing getAnonymousId.");
  // Process the result.
}).catch((err: BusinessError) => {
  console.error(`Failed to call getAnonymousId. Code: ${err.code}, message: ${err.message}`);
});
```

#### Example of Incorrect Code

```
import { ifaa } from '@kit.OnlineAuthenticationKit'

// Construct an input parameter following the TLV format defined by IFAA and convert it into a Uint8Array parameter. Here, the arg value needs to be replaced with the actual input parameter.
let arg = new Uint8Array([0]);
let getAnonIdResult: Uint8Array = ifaa.getAnonymousIdSync(arg);
```

#### Rule Set

```
plugin:@performance/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
