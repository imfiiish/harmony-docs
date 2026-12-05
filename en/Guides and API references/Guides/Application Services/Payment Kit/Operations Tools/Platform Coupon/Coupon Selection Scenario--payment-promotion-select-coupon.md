---
title: "Coupon Selection Scenario"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-promotion-select-coupon
fileName: payment-promotion-select-coupon
lang: en
section: "Guides and API references > Guides > Application Services > Payment Kit > Operations Tools > Platform Coupon"
updated: "2026-12-02 11:49:32"
---
# Coupon Selection Scenario

#### Use Cases

Since version 6.1.0(23), the coupon selection scenario is supported.

When a user selects a product in the merchant service and goes to the order checkout screen, the coupon selection component allows the user to switch coupons and select an available platform coupon to place the order.

As shown in the following figure, the merchant app calls the cloud API to select a coupon worth CNY10. Then, the user taps the coupon to display the coupon selection component and selects a coupon worth CNY6. Finally, the merchant app renders the coupon as a coupon worth CNY6.

Supported merchant models: direct merchant, platform merchant, and service provider

The following figure shows the coupon selection scenario effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/C9qg8XvGSWircwiyDTZGlw/en-us_image_0000002800270508.png?HW-CC-KV=V1&HW-CC-Date=20261205T130503Z&HW-CC-Expire=31536000000&HW-CC-Sign=AA254425545D72FAED3BD0F39DDB404E5C01721E94171A4EBD67E76F04F1A735)

#### Integration Process

| Step | Description |
| --- | --- |
| Prepare for the development | Prepare for the development by referring to [On-Device App Configuration](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-config-app-identity-info). |
| Integrate the coupon selection component | Complete the integration according to the [development procedure](#development-procedure) for coupon selection. |

#### Service Process

The following figure shows the service process for coupon selection.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/YaYImrWxTNi4J1gAR9OcTA/en-us_image_0000002800110572.png?HW-CC-KV=V1&HW-CC-Date=20261205T130503Z&HW-CC-Expire=31536000000&HW-CC-Sign=CE575F383F67E8AE819CF41214732A6F8542DD4985654F6B506B9E0B6B7D4887)

1. The user selects a product and goes to the checkout screen of the merchant service.
2. The merchant client requests the Payment Kit client to query available coupons of the user.
3. The Payment Kit client requests the Payment Kit server to query available coupons of the user.
4. The Payment Kit server returns the available coupon information to the Payment Kit client.
5. The Payment Kit client returns the coupon information to the merchant client.
6. The merchant client displays the first coupon in the coupon list.
7. The user taps a coupon to select it.
8. The merchant client requests the server based on the order information. The server constructs the [OrderContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-promotionservice#ordercontext) signature information by referring to [Signing Rules](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-rest-overview#signing-rules).
9. The merchant server returns the signature information.
10. The client assembles the request body for launching the coupon selection component based on the signature information, and calls the [startUserChooseCouponsPopup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-promotionservice#startuserchoosecouponspopup) API of the Payment Kit client to launch the coupon selection component.
11. After receiving the request, the Payment Kit client checks whether the user has signed the Huawei Pay privacy agreement. If not, the subsequent process is not performed.
12. The client queries available coupons of the user from the server.
13. The Payment Kit server returns the available coupon information of the user.
14. The Payment Kit client displays the coupon selection component based on the available coupon information.
15. The user selects a coupon and taps the confirmation button.
16. The Payment Kit client returns the coupon information to the merchant client.
17. The merchant client requests the merchant server to create an order.
18. The merchant server calls the [pre-ordering API for direct merchants](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-prepay) or [pre-ordering API for platform merchants/service providers](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-agent-prepay) and passes the platform coupon information through the **selectPromotionInfo** parameter for redemption.

#### API Description

The following table describes APIs involved in the scenarios of querying available coupons for a user and selecting coupons. For details, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-promotionservice#startpromotionentrydialog).

| API Name | Description |
| --- | --- |
| getOrderAvailableCoupons(context: common.Context, orderContext: OrderContext): Promise<CouponDetail[]> | Queries available coupons of a user. |
| startUserChooseCouponsPopup(context: common.Context, orderContext: OrderContext): Promise<CouponDetail[]> | Launches the coupon selection component. |

#### Development Procedure

#### Querying Available Coupons of a User

In versions earlier than 6.1.1(24), before launching the coupon selection component, the merchant queries available coupons of a user through the [API for querying available coupons of a user](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-api-common-promotion-service-inquiry). If the user has no available coupons, the coupon selection component does not need to be launched. For details about the sample code of a service API request, please refer to [Service API Request](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-server-connect#service-api-request).

Since version 6.1.1(24), the client can call the [getOrderAvailableCoupons](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-promotionservice#getorderavailablecoupons) API to query available coupons of a user. The sample code is as follows:

```
import { promotionService } from '@kit.PaymentKit';

@Component
export struct StartUserChooseCouponsPopupDemo {
  build() {
    Column() {
      Button ('Coupon selection screen')
        .type(ButtonType.Capsule)
        .width('50%')
        .margin(20)
        .onClick(() => {
          let req: promotionService.OrderContext = {
            // Merchant ID
            mercNo: '100000000000',
            // Order amount, in cents
            tradeOrderAmount: 15,
            // Product codes
            goodsCodes: ['goodsCode0', 'goodsCode1'],
            // Merchant certificate ID
            authId: '123',
            // Call the cloud API to obtain the signature content.
            sign: 'MEQCIEIWzdpziRyTi8vhwWHFuDdxf********************CHljer0YAMabeCgTDG77e+2XJItvq/ZkIcCN5/B20pQ=='
          }
          console.error(`req ${JSON.stringify(req)}`);

          let hasCoupons: boolean = false;
          promotionService.getOrderAvailableCoupons(this.getUIContext().getHostContext()!, req).then(res => {
            console.error(`getOrderAvailableCoupons res ${JSON.stringify(res)}.`);
            hasCoupons = res.length > 0;
          }).catch((e: BusinessError) => {
            console.error(`getOrderAvailableCoupons error ${JSON.stringify(e)}`);
          });
          // ...
        });
    }
  }
}
```

#### Launching the Coupon Selection Component (On-Device Development)

In the coupon selection scenario, the merchant service needs to launch the coupon selection component to guide users to select coupons. The sample code is as follows:

```
import { promotionService } from '@kit.PaymentKit';

@Component
export struct StartUserChooseCouponsPopupDemo {
  build() {
    Column() {
      Button ('Coupon selection screen')
        .type(ButtonType.Capsule)
        .width('50%')
        .margin(20)
        .onClick(() => {
          let req: promotionService.OrderContext = {
            // Merchant ID
            mercNo: '100000000000',
            // Order amount, in cents
            tradeOrderAmount: 15,
            // Product codes
            goodsCodes: ['goodsCode0', 'goodsCode1'],
            // Merchant certificate ID
            authId: '123',
            // Call the cloud API to obtain the signature content.
            sign: 'MEQCIEIWzdpziRyTi8vhwWHFuDdxf********************CHljer0YAMabeCgTDG77e+2XJItvq/ZkIcCN5/B20pQ=='
          }
          console.error(`req ${JSON.stringify(req)}`);

          let hasCoupons: boolean = false;
          promotionService.getOrderAvailableCoupons(this.getUIContext().getHostContext()!, req).then(res => {
            console.error(`getOrderAvailableCoupons res ${JSON.stringify(res)}.`);
            hasCoupons = res.length > 0;
          }).catch((e: BusinessError) => {
            console.error(`getOrderAvailableCoupons error ${JSON.stringify(e)}`);
          });
          if (hasCoupons) {
            promotionService.startUserChooseCouponsPopup(this.getUIContext().getHostContext()!, req).then(res => {
              console.error(`startUserChooseCouponsPopup res ${JSON.stringify(res)}.`);
            }).catch((e: BusinessError) => {
              console.error(`startUserSelectCouponsPopup error ${JSON.stringify(e)}`);
            });
          }
        });
    }
  }
}
```

#### Using Platform Coupons (On-Server Development)

When creating an order, the merchant can call the [pre-ordering API for direct merchants](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-prepay) or [pre-ordering API for platform merchants/service providers](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-agent-prepay) and passes the platform coupon information through the **selectPromotionInfo** parameter for redemption.
