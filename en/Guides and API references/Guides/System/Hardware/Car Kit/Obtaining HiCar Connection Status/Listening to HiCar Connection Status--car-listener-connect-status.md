---
title: "Listening to HiCar Connection Status"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/car-listener-connect-status
fileName: car-listener-connect-status
lang: en
section: "Guides and API references > Guides > System > Hardware > Car Kit > Obtaining HiCar Connection Status"
updated: "2026-12-02 11:53:08"
---
# Listening to HiCar Connection Status

#### Use Cases

An ecosystem app can obtain connection information by listening to the smart mobility connection status to adapt to HiCar services (for example, app hop).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/bRNPppJuTIK-mE8i0PE47A/en-us_image_0000002800109914.png?HW-CC-KV=V1&HW-CC-Date=20261205T130441Z&HW-CC-Expire=31536000000&HW-CC-Sign=8B1B8F238A12474BEE6746CE0E5D0CAE45FCE454F91CD681F34C5FB4FD380567)

#### API Description

The following table describes the APIs for listening to the HiCar connection status.

| API | Description |
| --- | --- |
| [on('smartMobilityStatus')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/car-smartmobilitycommon#onsmartmobilitystatus) | Registers a smart mobility connection status listener. |
| [off('smartMobilityStatus')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/car-smartmobilitycommon#offsmartmobilitystatus) | Unregisters a smart mobility connection status listener. |

#### Development Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/03/v3/wph9iEujSfKl-CEwGKYXnw/en-us_image_0000002828549809.png?HW-CC-KV=V1&HW-CC-Date=20261205T130441Z&HW-CC-Expire=31536000000&HW-CC-Sign=89647CBE484DE58A29937A005AD50CD47CC82AD12ED384861E7B09437B30D649)

#### Development Procedure

1. Import required modules.
  ```
  import { smartMobilityCommon } from '@kit.CarKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Listen to HiCar connection status.
  When your app is adapted for HiCar, it needs to register a smart mobility connection status listener to execute corresponding service logic.
  ```
  try {
    // Obtain the SmartMobilityAwareness instance.
    let awareness: smartMobilityCommon.SmartMobilityAwareness = smartMobilityCommon.getSmartMobilityAwareness();
  
    // Service type.
    let types: smartMobilityCommon.SmartMobilityType[] = [smartMobilityCommon.SmartMobilityType.HICAR];
  
    // Mobility connection status callback function.
    const callBack = (info: smartMobilityCommon.SmartMobilityInfo) => {
      hilog.info(0x0000, 'testTag', 'Received smart mobility info: ', JSON.stringify(info));
      // ...
      if (info.status === smartMobilityCommon.SmartMobilityStatus.RUNNING) {
        // Connection success notification.
      } else if (info.status === smartMobilityCommon.SmartMobilityStatus.IDLE) {
        // Disconnection notification.
      }
    };
    // Register a smart mobility connection status listener.
    awareness.on('smartMobilityStatus', types, callBack);
    // ...
  } catch (e) {
    // Obtain the error code for an API call exception and handle the exception.
    hilog.error(0x0000, 'testTag', `on smart mobility status listener error, error code: ${e?.code}`);
  }
  ```
3. Cancel the listening.
  When exiting, the app needs to unregister the listener to reduce unnecessary system resource consumption.
  ```
  try {
    // Obtain the SmartMobilityAwareness instance.
    let awareness: smartMobilityCommon.SmartMobilityAwareness = smartMobilityCommon.getSmartMobilityAwareness();
    // Service type.
    let types: smartMobilityCommon.SmartMobilityType[] = [smartMobilityCommon.SmartMobilityType.HICAR];
    // Unregister the smart mobility connection status listener.
    awareness.off('smartMobilityStatus', types);
    // ...
  } catch (e) {
    // Obtain the error code for an API call exception and handle the exception.
    hilog.error(0x0000, 'testTag', `off smart mobility status listener error, error code: ${e?.code}`);
  }
  ```
