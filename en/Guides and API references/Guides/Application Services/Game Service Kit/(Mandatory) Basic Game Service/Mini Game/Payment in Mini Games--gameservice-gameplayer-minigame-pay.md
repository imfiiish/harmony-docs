---
title: "Payment in Mini Games"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gameservice-gameplayer-minigame-pay
fileName: gameservice-gameplayer-minigame-pay
lang: en
section: "Guides and API references > Guides > Application Services > Game Service Kit > (Mandatory) Basic Game Service > Mini Game"
updated: "2026-12-02 11:49:37"
---
# Payment in Mini Games

After integrating the mini game payment API of the basic game service, your mini game can offer paid products, enabling in-game purchases for players.

#### Prerequisites

- You have completed the [preparations](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gameservice-gameplayer-minigame-preparation).
- You have enabled the [Merchant Service](https://developer.huawei.com/consumer/en/doc/start/merchant-service-0000001053025967).
- You have [added a digital product](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-minigame-goods-0000002424923350) to your game in AppGallery Connect.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/7fGYSzD5Q-mEJV4s-LZ9aw/en-us_image_0000002828550271.png?HW-CC-KV=V1&HW-CC-Date=20261205T130458Z&HW-CC-Expire=31536000000&HW-CC-Sign=7764C0CE0137E653D11EFF8A77DD4A74C1C13EEDCD2E27CE8B811B88AF5EC2A9)

1. A player purchases a product in the mini game.
2. The mini game calls [miniGamePay()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerminigamepay) to send a payment request to Game Service Kit.
3. Game Service Kit sends a request to IAP Kit to launch the payment screen, and IAP Kit processes the payment request. For details, please refer to [Implementing the Purchase Process](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-integrate-purchase).
4. After completing the processing, IAP Kit returns the purchase result to Game Service Kit.
5. Game Service Kit returns the purchase result. You will receive a [CreatePurchaseResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#createpurchaseresult) object, in which the **purchaseData** field contains the purchase result.

#### API Description

For details about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer).

| API | Description |
| --- | --- |
| [init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerinit-1)(context: common.UIAbilityContext, callback: AsyncCallback<void>): void | Initializes Game Service Kit using the default context. This API uses a callback to return the result. |
| [miniGamePay](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerminigamepay)(context: common.Context, parameter: PurchaseParameter): Promise<CreatePurchaseResult> | Mini game payment API. This API uses a promise to return the result. |

#### Development Procedure

#### Importing Modules

Import Game Service Kit and common modules.

```
import { gamePlayer } from '@kit.GameServiceKit';
import { common } from '@kit.AbilityKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { window } from '@kit.ArkUI';
```

#### Performing Initialization

Call the [init()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerinit-1) API to initialize Game Service Kit.

```
onWindowStageCreate(windowStage: window.WindowStage) {
  windowStage.loadContent('pages/index', (err, data) => {
    try {
      gamePlayer.init(this.context,()=>{
        hilog.info(0x0000, 'testTag', `Succeeded in initializing.`);
      });
    } catch (error) {
      let err = error as BusinessError;
      hilog.error(0x0000, 'testTag', `Failed to init. Code: ${err.code}, message: ${err.message}`);
    }
  });
}
```

#### Initiating a Payment Request

Call [miniGamePay()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#gameplayerminigamepay) to send a payment request to Game Service Kit. Then Game Service Kit requests IAP Kit to launch the payment screen and process the payment request. After processing the payment request, IAP Kit sends information including the purchase result to Game Service Kit. Then Game Service Kit returns the information to you using the [CreatePurchaseResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/gameservice-gameplayer#createpurchaseresult) object.

```
let context = this.getUIContext()?.getHostContext() as common.UIAbilityContext;
let request: gamePlayer.PurchaseParameter = {
  productId: 'testProduct01', // ID of the product to be paid for.
  productType: 0, // Product type to be queried.
  developerPayload: 'test developer payload string.', // Information that you can retain, which contains 0 to 256 characters. If this parameter contains a value, it will be returned to the app unchanged in the payment success callback result.
  reservedInfo: '{"key1":"value1","key2":"value2"}' // Additional product information in JSON string format passed in key-value pairs.
};
try {
  gamePlayer.miniGamePay(context, request).then((result: gamePlayer.CreatePurchaseResult) => {
    if (JSON.parse(result?.purchaseData).resultCode == 0) {
      hilog.info(0x0000, 'testTag', `Succeeded in paying`);
    } else {
      hilog.error(0x0000, 'testTag', `Failed to pay. resultCode: ${JSON.parse(result?.purchaseData).resultCode}`);
    }
  }).catch((error: BusinessError) => {
    hilog.error(0x0000, 'testTag', `Failed to pay. Code: ${error.code}, message: ${error.message}`);
  });
} catch (error) {
  let err = error as BusinessError;
  hilog.error(0x0000, 'testTag', `Failed to pay. Code: ${err.code}, message: ${err.message}`);
}
```
