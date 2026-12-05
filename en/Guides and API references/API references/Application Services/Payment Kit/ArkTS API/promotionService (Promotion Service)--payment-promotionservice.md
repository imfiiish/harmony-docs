---
title: "promotionService (Promotion Service)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-promotionservice
fileName: payment-promotionservice
lang: en
section: "Guides and API references > API references > Application Services > Payment Kit > ArkTS API"
updated: "2026-12-02 11:55:04"
---
# promotionService (Promotion Service)

This module supports starting components for the promotion service, including the activity entry component and coupon selection component.

**Model restriction:** APIs of this module can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 6.1.0(23).

**System capability:** SystemCapability.Payment.Promotion

**Since:** 6.1.0(23)

#### Modules to Import

```
import { promotionService } from '@kit.PaymentKit';
```

#### UserAction

Describes user actions, including disabling a component, clicking the **Receive** button, and clicking the **Use** button.

**Model restriction:** APIs of this module can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 6.1.0(23).

**System capability:** SystemCapability.Payment.Promotion

**Since:** 6.1.0(23)

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| doNothing | boolean | No | No | Whether to disable the component: - **true**: yes - **false**: no (default) |
| useButtonClicked | boolean | No | No | Whether to click the **Use** button. - **true**: yes - **false**: no (default) |
| receiveButtonClicked | boolean | No | No | Whether to click the **Receive** button. - **true**: yes - **false**: no (default) |

#### OrderContext

Describes the order context, which is used to start the coupon selection component.

**Model restriction:** APIs of this module can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 6.1.0(23).

**System capability:** SystemCapability.Payment.Promotion

**Since:** 6.1.0(23)

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| mercNo | string | No | No | Merchant number. |
| tradeOrderAmount | number | No | No | Order transaction amount, in cents. The value must be greater than 0. If a value beyond the value range is passed, the request will be abnormal. |
| goodsCodes | string[] | No | Yes | Goods codes. |
| authId | string | No | No | Merchant certificate ID. A merchant can configure multiple certificates. Keep them secure. For details, see [Preparing Certificates](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-certificates-config). |
| sign | string | No | No | Signature. The value is calculated using all fields except the **sign** field. For details, see [Signing Rules](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-rest-overview#signing-rules). |

#### CouponCategory

Enumerates the coupon categories.

**Model restriction:** APIs of this module can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 6.1.0(23).

**System capability:** SystemCapability.Payment.Promotion

**Since:** 6.1.0(23)

| **Name** | **Value** | **Description** |
| --- | --- | --- |
| PLATFORM_COUPON | 0 | Platform coupon. |

#### CouponType

Enumerates the coupon types.

**Model restriction:** APIs of this module can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 6.1.0(23).

**System capability:** SystemCapability.Payment.Promotion

**Since:** 6.1.0(23)

| **Name** | **Value** | **Description** |
| --- | --- | --- |
| VOUCHER | 0 | Cash-off coupon. |

#### CouponDetail

Describes coupon details.

**Model restriction:** APIs of this module can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 6.1.0(23).

**System capability:** SystemCapability.Payment.Promotion

**Since:** 6.1.0(23)

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| couponCategory | [CouponCategory](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-promotionservice#couponcategory) | No | No | Coupon category. |
| couponCode | string | No | No | Coupon code. |
| batchNo | string | No | No | Batch number. |
| couponType | [CouponType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-promotionservice#coupontype) | No | No | Coupon type. |
| effectiveTime | number | No | No | Effective time. |
| expireTime | number | No | No | Expiration time. |
| amount | number | No | Yes | Coupon amount, in cents. |
| logoUrl | string | No | No | Coupon logo URL. |
| couponDesc | string | No | No | Coupon description. The value contains a maximum of 3096 characters. |

#### PromotionComponentController

Describes the promotion component controller.

**Model restriction:** APIs of this module can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 6.1.0(23).

**System capability:** SystemCapability.Payment.Promotion

**Since:** 6.1.0(23)

#### constructor

constructor(context: UIContext)

Instantiates a promotion component controller object. This API starts the activity entry component.

**Model restriction:** APIs of this module can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 6.1.0(23).

**System capability:** SystemCapability.Payment.Promotion

**Since:** 6.1.0(23)

**Parameters**

| **Parameter** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| context | [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) | Yes | UI context object. |

**Example**

```
import { promotionService } from '@kit.PaymentKit';

@Component
struct StartPromotionEntryDialogDemo {
    controller: promotionService.PromotionComponentController = new promotionService.PromotionComponentController(this.getUIContext());

    build() {}
}
```

#### startPromotionEntryDialog

startPromotionEntryDialog(mercNo: string, offset?: number): Promise<UserAction>

Starts the activity entry component. This API uses a promise to return the result.

**Model restriction:** APIs of this module can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 6.1.0(23).

**System capability:** SystemCapability.Payment.Promotion

**Since:** 6.1.0(23)

**Parameters**

| **Parameter** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| mercNo | string | Yes | Merchant number. |
| offset | number | No | Distance from the bottom of the activity entry component to the bottom of the screen. The default value is **100**, in physical pixels (px). |

**Returns**

| Type | **Description** |
| --- | --- |
| Promise<[UserAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-promotionservice#useraction)> | Promise used to return user actions. |

**Error codes**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-payment).

| ID | Error Message |
| --- | --- |
| 801 | Capability not supported. |
| 1019200001 | System internal error. |
| 1019200002 | Network connection error. |

**Example**

```
import { promotionService } from '@kit.PaymentKit';

@Component
struct StartPromotionEntryDialogDemo {
  controller: promotionService.PromotionComponentController = new promotionService.PromotionComponentController(this.getUIContext());
  
  build() {
    Column() {
      Button('Start the activity entry component')
        .type(ButtonType.Capsule)
        .width('50%')
        .margin(20)
        .onClick(async () => {
          try {
            // Start the activity entry component.
            let userAction = await this.controller.startPromotionEntryDialog('', 10);
            // After you disable the component or click the Use button, the return value of doNothing or useButtonClicked is true.
            console.info(`userAction ${JSON.stringify(userAction)}`);
          } catch (e) {
            console.error(`startUserSelectCouponsPopup error ${JSON.stringify(e)}`);
          }
        })
    }
  }
}
```

#### startUserChooseCouponsPopup

startUserChooseCouponsPopup(context: common.Context, orderContext: OrderContext): Promise<CouponDetail[]>

Starts the coupon selection component. This API uses a promise to return the result.

**Model restriction:** APIs of this module can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 6.1.0(23).

**System capability:** SystemCapability.Payment.Promotion

**Since:** 6.1.0(23)

**Parameters**

| **Parameter** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context) | Yes | Context. |
| orderContext | [OrderContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-promotionservice#ordercontext) | Yes | User order context. |

**Returns**

| Type | **Description** |
| --- | --- |
| Promise<[CouponDetail](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-promotionservice#coupondetail)[]> | Promise used to return coupon details. |

**Error codes**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-payment).

| ID | Error Message |
| --- | --- |
| 801 | Capability not supported. |
| 1019200001 | System internal error. |
| 1019200002 | Network connection error. |
| 1019200003 | Trade amount is invalid. |

**Example**

```
import { promotionService } from '@kit.PaymentKit';

@Entry
@Component
export struct StartUserChooseCouponsPopupDemo {
    build() {
        Column() {
            Button ('Coupon selection page')
                .type(ButtonType.Capsule)
                .width('50%')
                .margin(20)
                .onClick(() => {
                    let req: promotionService.OrderContext = {
                        // Merchant number
                        mercNo: '',
                        // Order amount, in cents
                        tradeOrderAmount: 15,
                        // Goods codes
                        goodsCodes: ['', ''],
                        // Merchant certificate ID
                        authId: '',
                        // Call the cloud API to obtain the signature content.
                        sign: 'MEQCIEIWzdpziRyTi8vhwWHFuDdxf********************CHljer0YAMabeCgTDG77e+2XJItvq/ZkIcCN5/B20pQ=='
                    }
                    console.info(`req ${JSON.stringify(req)}`);
                    promotionService.startUserChooseCouponsPopup(this.getUIContext().getHostContext()!, req).then(res => {
                        console.info(`startUserChooseCouponsPopup res ${JSON.stringify(res)}.`);
                    });
                })
        }
    }
}
```

#### startPromotionDetailPopup

startPromotionDetailPopup(context: common.Context, mercNo: string): Promise<UserAction>

Starts the promotion details popup. This API uses a promise to return the result.

**Model restriction:** APIs of this module can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 6.1.0(23).

**System capability:** SystemCapability.Payment.Promotion

**Since:** 6.1.0(23)

**Parameters**

| **Parameter** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context) | Yes | Context. |
| mercNo | string | Yes | Merchant number. |

**Returns**

| Type | **Description** |
| --- | --- |
| Promise<[UserAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-promotionservice#useraction)> | Promise used to return user actions. |

**Error codes**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-payment).

| ID | Error Message |
| --- | --- |
| 801 | Capability not supported. |
| 1019200001 | System internal error. |
| 1019200002 | Network connection error. |

**Example**

```
import { promotionService } from '@kit.PaymentKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
export struct StartPromotionDetailPopupDemo {
    build() {
        Column() {
            Button ('Start the promotion details popup')
                .type(ButtonType.Capsule)
                .width('50%')
                .margin(20)
                .onClick(() => {
                    console.info(`click enter`);
                    promotionService.startPromotionDetailPopup(this.getUIContext().getHostContext()!, 'mercNo123')
                        .then((val) => {
                            console.info(`receive resulr is ${JSON.stringify(val)}`);
                        }).catch((e: BusinessError) => {
                            console.error(`sendMessageRequest failed, message: ${JSON.stringify(e)}`)
                        });
                })
        }
    }
}
```

#### getOrderAvailableCoupons

getOrderAvailableCoupons(context: common.Context, orderContext: OrderContext): Promise<CouponDetail[]>

Queries available coupons of the order. This API uses a promise to return the result.

**Model restriction:** APIs of this module can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability:** SystemCapability.Payment.Promotion

**Since:** 6.1.1(24)

**Parameters**

| **Parameter** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| context | [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context) | Yes | Context. |
| orderContext | [OrderContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-promotionservice#ordercontext) | Yes | User order context. |

**Returns**

| Type | **Description** |
| --- | --- |
| Promise<[CouponDetail](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-promotionservice#coupondetail)[]> | Promise used to return coupon details. |

**Error codes**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-payment).

| ID | Error Message |
| --- | --- |
| 801 | Capability not supported. |
| 1019200001 | System internal error. |
| 1019200002 | Network connection error. |
| 1019200003 | Trade amount is invalid. |
| 1019200005 | AuthId is invalid. |
| 1019200006 | Sign is invalid. |
| 1019200007 | OrderContext is invalid. |
| 1019200008 | The HUAWEI ID is not signed in. |
| 1019200009 | The user did not accept the agreement. |
| 1019200010 | Merchant no is invalid. |

**Example**

```
import { promotionService } from '@kit.PaymentKit';
 
@Component
export struct GetOrderAvailableCouponsDemo {
  build() {
    Column() {
      Button ('Query available coupons')
        .type(ButtonType.Capsule)
        .width('50%')
        .margin(20)
        .onClick(() => {
          let req: promotionService.OrderContext = {
            // Merchant number
            mercNo: '',
            // Order amount, in cents
            tradeOrderAmount: 15,
            // Goods codes
            goodsCodes: ['', ''],
            // Merchant certificate ID
            authId: '',
            // Call the cloud API to obtain the signature content.
            sign: 'MEQCIEIWzdpziRyTi8vhwWHFuDdxf********************CHljer0YAMabeCgTDG77e+2XJItvq/ZkIcCN5/B20pQ=='
          }
          console.info(`req ${JSON.stringify(req)}`);
          promotionService.getOrderAvailableCoupons(this.getUIContext().getHostContext()!, req).then(res => {
            console.info(`getOrderAvailableCoupons res ${JSON.stringify(res)}.`);
          }).catch((e: BusinessError) => {
            console.error(`getOrderAvailableCoupons error ${JSON.stringify(e)}`);
          });
        })
    }
  }
}
```
