---
title: "@correctness/listen-multi-network-concurrent"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_listen-multi-network-concurrent
fileName: ide_listen-multi-network-concurrent
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @correctness: Correctness Rules"
updated: "2026-12-03 06:51:58"
---
# @correctness/listen-multi-network-concurrent

Consider subscribing to network handover notifications so that the app can be notified before and after the network switches between Wi-Fi and cellular data.

This rule takes effect only during a comprehensive check of networked apps across the entire project.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@correctness/listen-multi-network-concurrent": "suggestion"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
// With the ohos.permission.GET_NETWORK_INFO permission configured
import { netHandover } from '@kit.NetworkBoostKit';
import { BusinessError } from '@kit.BasicServicesKit';
try {
  netHandover.on('handoverChange', (info: netHandover.HandoverInfo) => {
    if (info.handoverStart) {
      console.info('handover start');
    } else if (info.handoverComplete) {
      console.info('handover complete');
    }
  });
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
try {
  netHandover.off('handoverChange');
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

#### Example of Incorrect Code

```
// With the ohos.permission.GET_NETWORK_INFO permission configured
// The `on(type: 'handoverChange', callback: Callback<HandoverInfo>)` function is not called.
```

#### Rule Set

```
plugin:@correctness/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
