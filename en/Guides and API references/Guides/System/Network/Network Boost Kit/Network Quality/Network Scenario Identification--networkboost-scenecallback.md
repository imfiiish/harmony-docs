---
title: "Network Scenario Identification"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/networkboost-scenecallback
fileName: networkboost-scenecallback
lang: en
section: "Guides and API references > Guides > System > Network > Network Boost Kit > Network Quality"
updated: "2026-12-02 11:53:06"
---
# Network Scenario Identification

#### Use Case

Your app can subscribe to network scenario changes. When the real-time or predicted scenario information changes, the device will send information to your app, including the link type, network scenario type, data transmission policy suggestions, and weak signal information.

#### API Description

For details about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/networkboost-netquality#netqualityonnetscenechange).

| API | Description |
| --- | --- |
| on(type: 'netSceneChange', callback: Callback<Array<NetworkScene>>): void | Subscribes to network scenario changes. |
| off(type: 'netSceneChange', callback?: Callback<Array<NetworkScene>>): void | Unsubscribes from network scenario changes. |

#### Development Procedure

1. Import the Network Boost Kit module.
  ```
  import { netQuality } from '@kit.NetworkBoostKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Subscribe to network scenario identification information.
  ```
  try {
    netQuality.on('netSceneChange', (list: Array<netQuality.NetworkScene>) => {
      if (list.length > 0) {
        list.forEach((sceneInfo) => {
          // Process the network scenario identification callback information.
          console.info('Scene type:', sceneInfo.scene);
          console.info('PathType:', sceneInfo.pathType);
          console.info('RecommendedAction:', sceneInfo.recommendedAction);
          if (sceneInfo.scene == 'congestion') {
            // Process the network congestion.
          }
          if (sceneInfo.weakSignalPrediction) {
            // Process the predicted weak signal information.
          }
        });
      }
    });
  } catch (err) {
    console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
  }
  ```
3. Unsubscribe from network scenario identification information after your app process ends.
  ```
  try {
    netQuality.off('netSceneChange');
  } catch (err) {
    console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
  }
  ```
