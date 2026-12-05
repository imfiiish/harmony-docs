---
title: "Bluetooth Resources"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-reasonable-bluetooth-use
fileName: bpta-reasonable-bluetooth-use
lang: en
section: "Best practices > Application Quality > Power Consumption  > Optimizing Application Power Consumption > Low Power Consumption of Background Tasks > Proper Use of Background Hardware Resources"
updated: "2026-11-23 13:53:26"
---
# Bluetooth Resources

Apps without continuous tasks are not allowed to perform Bluetooth scanning when they are switched to the background.

#### Constraints

The system forcibly stops the scanning when the app is switched to the background and resumes the scanning when the app is switched back to the foreground.

#### Example

```
import { UIAbility } from '@kit.AbilityKit';
import { ble } from '@kit.ConnectivityKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

// ...
export default class EntryAbility extends UIAbility {
  // ...
  onForeground(): void {
    try {
      //Initiate Ble scan and broadcast as required by the service at the foreground
      ble.startBLEScan([scanFilter], scanOptions);
      ble.startAdvertising(setting, advData, advResponse);
    } catch (error) {
      let err = error as BusinessError;
      hilog.warn(0x000, 'testTag', `startBLEScan or startAdvertising failed, code=${err.code}, message=${err.message}`);
    }
  }

  onBackground(): void {
    try {
      // Return to the background to stop the Ble scanning and broadcast, which is the same as the application
      ble.stopBLEScan();
      ble.stopAdvertising();
    } catch (error) {
      let err = error as BusinessError;
      hilog.warn(0x000, 'testTag', `stopBLEScan or stopAdvertising failed, code=${err.code}, message=${err.message}`);
    }
  }
}
```

For details about how to use Bluetooth-related APIs, refer to [BLE Scanning and Advertising](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ble-development-guide).
