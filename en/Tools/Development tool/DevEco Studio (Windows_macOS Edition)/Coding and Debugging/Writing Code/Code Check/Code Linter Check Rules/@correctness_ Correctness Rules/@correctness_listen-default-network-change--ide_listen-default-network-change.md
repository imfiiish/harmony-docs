---
title: "@correctness/listen-default-network-change"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide_listen-default-network-change
fileName: ide_listen-default-network-change
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @correctness: Correctness Rules"
updated: "2026-12-03 06:51:58"
---
# @correctness/listen-default-network-change

Consider configuring the app to listen for changes in the default network and disable data transmission on the existing network and switch to the new network for data transmission whenever changes are detected.

This rule takes effect only during a comprehensive check of networked apps across the entire project.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@correctness/listen-default-network-change": "suggestion"
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
// With the ohos.permission.GET_NETWORK_INFO permission configured
import connection from '@ohos.net.connection';
export function test() {
  const defaultNet = connection.getDefaultNetSync();
  const netCapabilities = connection.getNetCapabilitiesSync(defaultNet);
  let bearerTypes = netCapabilities.bearerTypes;
  const netConnection = connection.createNetConnection();
  netConnection.on('netCapabilitiesChange', (netCap: connection.NetCapabilityInfo) => {
    const newBearTypes = netCap.netCap.bearerTypes;
    if (newBearTypes !== bearerTypes) {
      bearerTypes = newBearTypes;
    }
  });
}
```

#### Example of Incorrect Code

```
// With the ohos.permission.GET_NETWORK_INFO permission configured
// import connection from '@ohos.net.connection';
// The `on(type: 'netCapabilitiesChange', callback: Callback<connection.NetCapabilityInfo>)`, `getDefaultNet`/`getDefaultNetSync` and `getNetCapabilities`/`getNetCapabilitiesSync` functions are not called.
```

#### Rule Set

```
plugin:@correctness/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
