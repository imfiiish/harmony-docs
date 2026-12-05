---
title: "Coupon Claiming Scenario"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-promotion-claim-coupon
fileName: payment-promotion-claim-coupon
lang: en
section: "Guides and API references > Guides > Application Services > Payment Kit > Operations Tools > Platform Coupon"
updated: "2026-12-02 11:49:26"
---
# Coupon Claiming Scenario

#### Use Cases

Since version 6.1.0(23), the coupon claiming scenario is supported.

As shown in figure 1, when there is a coupon claiming activity and the user can participate in it, the claiming button is displayed at the bottom of the app. The user can also close the coupon claiming entry. After the user taps the claiming button, the coupon claiming component shown in figure 2 is displayed.

As shown in figure 2, in the coupon claiming component, the user can tap the claiming button to claim a coupon. When the coupon is claimed successfully, the button is change to the coupon use button.

As shown in figure 3, after the user taps the coupon use button, the merchant can redirect the user to the product selection screen.

Supported merchant models: direct merchant, platform merchant, and service provider

The following figure shows the display effect of the coupon claiming scenario.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/iF0X1utWTFSiWp0Wmtt_OA/en-us_image_0000002828550465.png?HW-CC-KV=V1&HW-CC-Date=20261205T130503Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4F741A90F1E6C8E65CC7E0D009062A76D444BCB85FB630EDC0028A3EB305F0B)

#### Integration Process

| Step | Description |
| --- | --- |
| Prepare for the development | Prepare for the development by referring to [On-Device App Configuration](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-config-app-identity-info). |
| Integrate the activity entry component | Complete the integration according to the [development procedure](#development-procedure) for coupon claiming. |

#### Service Process

The following figure shows the service process for coupon claiming.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/XYs-m7jFT9achJKpqOPUdg/en-us_image_0000002828670397.png?HW-CC-KV=V1&HW-CC-Date=20261205T130503Z&HW-CC-Expire=31536000000&HW-CC-Sign=C5E835BE94EFD233FAA508F51FE6D3E96A0D2420552EAA118BA4E878EB2DABD1)

1. A user accesses the merchant service.
2. The merchant client calls the [startPromotionEntryDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-promotionservice#startpromotionentrydialog) API of the Payment Kit client to launch the activity entry component.
3. The Payment Kit client checks whether the user has signed the Huawei Pay privacy agreement. If not, the subsequent process ends, and the user needs to sign the Huawei Pay privacy agreement by themself.
4. The Payment Kit client queries the activity information from the server.
5. The Payment Kit server queries the activities that the user can participate in based on the user information and returns the activity information to the Payment Kit client.
6. The Payment Kit client displays the activity entry component based on the activity information.
7. The user taps the claiming button in the activity entry component.
8. The Payment Kit client queries the marketing information from the server.
9. The Payment Kit server returns the marketing information.
10. The Payment Kit client displays the coupon claiming component based on the marketing information.
11. The user taps the claiming button in the coupon claiming component.
12. The Payment Kit client calls the server API to send a coupon to the user.
13. The Payment Kit server returns the coupon sending result to the client.
14. The Payment Kit client updates the coupon claiming component based on the coupon sending result.
15. The user taps the coupon use button in the coupon claiming component.
16. The product selection screen is displayed.

#### API Description

In the coupon claiming scenario, the activity entry component needs to be started. The following APIs are involved. For details, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-promotionservice#startpromotionentrydialog).

| API Name | Description |
| --- | --- |
| startPromotionEntryDialog(mercNo: string, offset?: number): Promise<UserAction>; | Starts the activity entry component. |

#### Development Procedure

#### Starting the Activity Entry Component (On-Device Development)

In the coupon claiming scenario, the merchant service needs to start the activity entry component to guide users to claim coupons. The sample code is as follows:

```
import { promotionService } from '@kit.PaymentKit';

@Component
struct StartPromotionEntryDialogDemo {
  controller: promotionService.PromotionComponentController =
    new promotionService.PromotionComponentController(this.getUIContext());
  build() {
    Column() {
      Button('Start the activity entry component')
        .type(ButtonType.Capsule)
        .width('50%')
        .margin(20)
        .onClick(async () => {
          try {
            // Start the activity entry component.
            let userAction = await this.controller.startPromotionEntryDialog('100000000000', 10);
            // After you disable the component or click the coupon use button, the returned value of doNothing or useButtonClicked is true.
            console.info(`userAction ${JSON.stringify(userAction)}`);
          } catch (e) {
            console.error(`startUserSelectCouponsPopup error ${JSON.stringify(e)}`);
          }
        })
    }
  }
}
```
