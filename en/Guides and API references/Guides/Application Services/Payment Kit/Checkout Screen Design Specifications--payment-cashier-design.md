---
title: "Checkout Screen Design Specifications"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-cashier-design
fileName: payment-cashier-design
lang: en
section: "Guides and API references > Guides > Application Services > Payment Kit"
updated: "2026-12-02 11:48:19"
---
# Checkout Screen Design Specifications

#### Function Requirements

You can implement the checkout screen in your app project. An app project consists of the configuration file (**module.json5**), screen code (ETS file), and resource files (such as images and strings). The implemented checkout screen displays the merchant information, amount, list of payment methods (with the selected payment method highlighted), and the payment button.

The implementation effect is as follows. For details about the implementation, please refer to the [sample code](https://gitcode.com/HarmonyOS_Samples/paymentkit-samplecode-uxcodeproject-arkts).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/9KWbjpcoQJ64s7dClBZuVw/en-us_image_0000002828550443.png?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=44E8CB6810668EA18DEAD334579D3963D4475BA17395C73039954FF1455EE883)

#### Defining the Checkout Screen Container

Define the checkout screen container to display the checkout screen. According to the UX specifications, the checkout screen should be displayed in a sheet pop-up. For details, please refer to [Sheet Transition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#example-1-setting-sheets-with-different-heights).

The sample code for the sheet container **CashierBindSheetContainer.ets** is as follows:

```
import { CashierComponent } from './CashierComponent';

@Component
export struct CashierBindSheetContainer {
  @Builder
  cashierBuilder() {
    Column() {
      CashierComponent();
    }
  }

  build() {
    Column() {
      Column() {
      }.bindSheet(true, this.cashierBuilder(), {
        title: () => {},
        height: SheetSize.FIT_CONTENT,
        showClose: true,
        enableOutsideInteractive: false,
        backgroundColor: '#E5FFFFFF',
        blurStyle: BlurStyle.COMPONENT_THICK,
        onWillDismiss: ((action: DismissSheetAction) => {
          // Exit event listener processing.
        }),
      });
    }.width('100%');
  }
}
```

#### Building the Checkout Screen

The home checkout screen **CashierComponent.ets** can be divided into three parts: the header part for displaying the merchant information, the middle part for displaying the list of payment methods, and the bottom part for displaying the payment button.

**The sample code is as follows:**

```
import { LengthMetrics } from '@ohos.arkui.node';
import { getBorderRadius, isNewCardPaymentType } from '../util/PaymentUtil';
import { PaymentOrderComp } from './PaymentOrderComp';
import { PaymentItemComp } from './PaymentItemComp';
import { ConfirmButton } from './ConfirmButton';
import { PaymentType } from '../data/PaymentType';
import { paymentTypeList, paymentTypes3PayShow } from '../data/TestData';

@Preview
@Component
export struct CashierComponent {
  // Merchant name
  private mercShortName: string = 'Huawei Pay test merchant';
  // Payment Amount
  private paymentAmount: string = '0.01';
  @State selectedPaymentType: PaymentType = new PaymentType();
  @State selectedPayTypeSerialNo: string = '';

  // Merchant order information
  @Builder
  orderDetail() {
    // ...
  }

  // Payment method list
  @Builder
  displayHeader() {
    // ...
  }

  // Other payment methods
  @Builder
  moreBankFooter() {
    // ...
  }

  // Payment method selection event
  select(paymentType: PaymentType) {
    // ...
  }

  // Payment method list
  @Builder
  paymentListBuilder() {
    // ...
  }

  // Payment method list container
  @Builder
  paymentListContent() {
    Column() {
      this.paymentListBuilder();
    }
    .margin({
      bottom: 12,
    })
  }

  // Button area
  @Builder
  buttonArea() {
    // ...
  }

  // Home checkout screen
  @Builder
  cashierUI() {
    // Order information area and payment method area
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center }) {
      this.orderDetail();
      this.paymentListContent();
    }
    .align(Alignment.Top)
    .padding({
      left: $r('sys.float.ohos_id_elements_margin_horizontal_l'),
      right: $r('sys.float.ohos_id_elements_margin_horizontal_l'),
    })

    // Button area
    Column() {
      this.buttonArea();
      Row()
        .width('100%')
        .height(28)
        .margin({ top: $r('sys.float.ohos_id_elements_margin_vertical_l') })
    }
    .flexShrink(0)
    .padding({
      left: $r('sys.float.ohos_id_elements_margin_horizontal_l'),
      right: $r('sys.float.ohos_id_elements_margin_horizontal_l'),
    })
  }

  // Screen container
  build() {
    Column() {
      this.cashierUI();
    }
  }
}
```

**Execution result:**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/3by5XQCvSyeV0oK2Nrolkw/en-us_image_0000002828550443.png?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=22B7A48C8BF36AC3946D9A3E21E95D1F59BC7EFD951A2308B028D95490D98E9C)

#### Displaying the Merchant Information

The **orderDetail** component on the home checkout screen **CashierComponent.ets** displays the merchant information. The merchant information is vertically centered and includes the merchant name and order amount.

**The sample code is as follows:**

```
@Builder
orderDetail() {
  Column() {
    PaymentOrderComp({
      mercShortName: this.mercShortName,
      paymentAmount: this.paymentAmount,
    })
      .margin({ bottom: 24 });
  }
  .width('100%')
  .padding({
    top: $r('sys.float.ohos_id_elements_margin_vertical_m'),
  })
}
```

The implementation of the merchant order information class **PaymentOrderComp.ets** is as follows:

```
import { Amount } from './Amount';

@Component
export struct PaymentOrderComp {
  @Prop mercShortName: ResourceStr = '';
  @Prop paymentAmount: string = '';

  build() {
    Column() {
      Text(this.mercShortName)
        .fontFamily('HarmonyHeiTi')
        .fontSize($r('sys.float.ohos_id_text_size_body2'))
        .fontColor($r('sys.color.ohos_id_color_text_secondary'))
        .textAlign(TextAlign.Center)
        .fontWeight(FontWeight.Normal)

      Amount({
        amount: this.paymentAmount,
      }).margin({ top: 2 })
    }
  }
}
```

The implementation of the amount class **Amount.ets** is as follows:

```
const FONT_FAMILY_HEITI = 'HarmonyHeiTi';

@Component
@Preview
export struct Amount {
  @Prop amount: string = '';
  private currency: string = '¥';
  private color: ResourceStr = $r('sys.color.ohos_id_color_text_primary');

  build() {
    Row() {
      Text() {
        Span(this.currency)
          .fontSize(24)
          .fontFamily(FONT_FAMILY_HEITI)
          .fontWeight(FontWeight.Bold)
          .fontColor(this.color)
          .alignSelf(ItemAlign.Baseline)
        Span(this.amount)
          .fontSize(36)
          .fontFamily(FONT_FAMILY_HEITI)
          .fontWeight(FontWeight.Bold)
          .fontColor(this.color)
      }
    }.justifyContent(FlexAlign.Center)
    .alignItems(VerticalAlign.Bottom)
  }
}
```

**Execution result:**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/GEhPdeRjS2ah0M469BSacw/en-us_image_0000002828670375.png?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=F15AB573BBEB092832A196F8A9F25C1EAD425E73E407287768337281207D4233)

#### Constructing the Payment Method List

The **paymentListBuilder** component on the home checkout screen **CashierComponent.ets** displays the information in the middle of checkout screen, including the payment method list. Users can tap a payment method to select it.

**The sample code is as follows:**

```
@Builder
paymentListBuilder() {
  Column() {
    List() {
      ListItemGroup({
        header: this.displayHeader(),
        style: ListItemGroupStyle.CARD,
      }) {
        ForEach(paymentTypeList, (paymentType: PaymentType) => {
          ListItem({ style: ListItemStyle.CARD }) {
            PaymentItemComp({
              paymentType: paymentType,
              canChecked: !isNewCardPaymentType(paymentType),
              isChecked: this.selectedPayTypeSerialNo === paymentType.payTypeSerialNo,
              onSelect: () => {
                if (paymentType.isAvailable) {
                  this.select(paymentType);
                }
              },
            })
          }
          .height(undefined)
          .constraintSize({ minHeight: 48 })
          .backgroundColor(Color.Transparent)
        })

        // Other payment methods
        ListItem({ style: ListItemStyle.CARD }) {
          this.moreBankFooter();
        }
        .height(undefined)
        .constraintSize({ minHeight: 48 })
        .backgroundColor(Color.Transparent)
      }.divider({
        strokeWidth: 0.5,
        color: $r('sys.color.ohos_id_color_list_separator'),
        startMargin: 48,
        endMargin: 12,
      }).margin({
        left: 0,
        right: 0,
      }).backgroundColor($r('sys.color.comp_background_list_card'))
    }.width('100%')

    // Third-party payment methods
    List() {
      ListItemGroup({ style: ListItemGroupStyle.CARD }) {
        ForEach(paymentTypes3PayShow, (paymentType: PaymentType) => {
          ListItem({ style: ListItemStyle.CARD }) {
            PaymentItemComp({
              paymentType: paymentType,
              canChecked: true,
              isChecked: this.selectedPayTypeSerialNo === paymentType.payTypeSerialNo,
              onSelect: () => {
                if (paymentType.isAvailable) {
                  this.select(paymentType);
                }
              },
            })
          }
          .height(undefined)
          .constraintSize({ minHeight: 48 })
          .backgroundColor(Color.Transparent)
        })
      }.divider({
        strokeWidth: 0.5,
        color: $r('sys.color.ohos_id_color_list_separator'),
        startMargin: 48,
        endMargin: 12,
      })
      .margin({
        left: 0,
        right: 0,
      }).backgroundColor($r('sys.color.comp_background_list_card'))
    }
    .width('100%')
    .margin({
      top: 12,
    })
  }
}
```

The sample code of the **displayHeader** component for the list title is as follows:

```
@Builder
displayHeader() {
  Column() {
    Flex({ justifyContent: FlexAlign.Start, alignItems: ItemAlign.Center }) {
      Image($r('app.media.kit_hwpay_wallet'))
        .borderRadius(getBorderRadius(24))
        .width(24)
        .height(24)
        .margin({ end: LengthMetrics.vp(16) })

      Text($r('app.string.kit_hwpay_desc'))
        .fontSize(16)
        .fontWeight(FontWeight.Medium)
        .fontFamily('HarmonyHeiTi-Medium')
        .fontColor($r('sys.color.ohos_id_color_text_primary'))
    }
    .width('100%')
    .constraintSize({ minHeight: 48 })
    .padding({
      left: 8,
      right: 8,
      top: 12,
      bottom: 12,
    })

    Divider()
      .color($r('sys.color.ohos_id_color_list_separator'))
      .width('100%')
      .margin({
        start: LengthMetrics.vp(48),
        end: LengthMetrics.vp(12),
      })
  }
}
```

The sample code of the **moreBankFooter** component for other payment methods is as follows:

```
@Builder
moreBankFooter() {
  Flex({ justifyContent: FlexAlign.SpaceBetween, alignItems: ItemAlign.Center }) {
    Text($r('app.string.kit_hwpay_change_other_pay_type'))
      .fontSize(16)
      .fontWeight(FontWeight.Medium)
      .fontFamily('HarmonyHeiTi-Medium')
      .fontColor($r('sys.color.ohos_id_color_text_primary'))

    Image($r('app.media.kit_hwpay_right_v2'))
      .matchTextDirection(true)
      .width(12)
      .height(24)
      .fillColor($r('sys.color.ohos_id_color_fourth'))
  }
  .padding({
    top: 12,
    bottom: 12,
  })
  .margin({ start: LengthMetrics.vp(40) })
}
```

The payment method component class **PaymentItemComp.ets** implements the display of available and unavailable payment methods, bank card addition, and effect for displaying the selected payment method. The sample code is as follows:

```
import { LengthMetrics } from '@ohos.arkui.node';
import { PaymentType } from '../data/PaymentType';
import { getBorderRadius } from '../util/PaymentUtil';

export enum ButtonOpacity {
  // Default opacity
  PRIMARY = 1,
  // Set the opacity of the button to gray.
  DISABLED = 0.6,
  // Payment method opacity.
  PAYMENT_UNAVAILABLE = 0.38
}

@Component
export struct PaymentItemComp {
  @Prop paymentType: PaymentType;
  @Prop canChecked: boolean = false;
  @Prop isChecked?: boolean = false;
  onSelect: () => void = () => {
  };

  build() {
    Row() {
      Image($r('app.media.payment_logo'))
        .borderRadius(getBorderRadius(24))
        .width(24)
        .height(24)
        .margin({ end: LengthMetrics.vp(16) })

      Flex({ direction: FlexDirection.Column, justifyContent: FlexAlign.Center }) {
        Flex({
          direction: FlexDirection.Row,
          justifyContent: FlexAlign.Start,
          alignItems: ItemAlign.Center,
        }) {
          Text(this.paymentType?.payTypeDesc)
            .fontSize(16)
            .fontWeight(FontWeight.Medium)
            .fontFamily('HarmonyHeiTi-Medium')
            .fontColor($r('sys.color.ohos_id_color_text_primary'))
        }
        .padding({
          top: (this.paymentType?.paymentTypeTip) ? 4 : 0,
        })

        if (this.paymentType?.paymentTypeTip) {
          Row() {
            Text(this.paymentType?.paymentTypeTip)
              .fontSize($r('sys.float.ohos_id_text_size_body3'))
              .fontColor($r('sys.color.comp_focused_secondary'))
              .fontFamily('HarmonyHeiTi')
              .fontWeight(FontWeight.Normal)
              .width('90%')
              .padding({ top: 4, bottom: 4 })
          }
        }
      }
      .layoutWeight(1)

      if (this.canChecked) {
        Radio({ value: this.paymentType?.payTypeSerialNo as string, group: 'aggrPaymentRadioGroup' })
          .visibility(this.isChecked ? Visibility.Visible : Visibility.Hidden)
          .checked(this.isChecked)
          .height(20)
          .width(20)
          .margin(2)
      } else {
        Image($r('app.media.kit_hwpay_right_v2'))
          .width(12)
          .height(24)
          .fillColor($r('sys.color.ohos_id_color_fourth'))
          .visibility(this.paymentType?.isAvailable ? Visibility.Visible : Visibility.None)
      }
    }
    .padding({
      top: 12,
      bottom: 12,
    })
    .opacity(this.paymentType?.isAvailable ? ButtonOpacity.PRIMARY : ButtonOpacity.PAYMENT_UNAVAILABLE)
    .alignItems(VerticalAlign.Center)
    .onClick(() => {
      if (!this.paymentType?.isAvailable) {
        return;
      }
      this.onSelect();
    })
  }
}
```

The sample code for the payment method selection event on the home checkout screen **CashierComponent.ets** is as follows:

```
select(paymentType: PaymentType) {
  this.selectedPaymentType = paymentType;
  this.selectedPayTypeSerialNo = paymentType.payTypeSerialNo || '';
}
```

**Execution result:**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/MHdPTBU5QzOnFg8V83fQ8Q/en-us_image_0000002800270486.png?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=D2B664BABD6B7AA0400CD2A3CA531241F03E1A60CD788BEE662CDC0545A03640)

#### Adding a Payment Button

The **buttonArea** component on the home checkout screen **CashierComponent.ets** displays information at the bottom of the checkout screen, including the payment button. You can implement the payment processing logic through the button tapping event.

**The sample code is as follows:**

```
@Builder
buttonArea() {
  ConfirmButton({
    text: $r('app.string.kit_hwpay_checkout_confirm_pay'),
  })
    .margin({
      top: $r('sys.float.ohos_id_elements_margin_vertical_l'),
    });
}
```

The sample code of the payment confirmation button class **ConfirmButton.ets** is as follows:

```
@Component
@Preview
export struct ConfirmButton {
  @Prop text: ResourceStr = '';

  build() {
    Column() {
      Row() {
        Button(this.text) {
          Row() {
            Text(this.text)
              .fontSize($r('sys.float.Body_L'))
              .fontWeight(FontWeight.Medium)
              .fontFamily('HarmonyHeiTi-Medium')
              .fontColor($r('sys.color.ohos_fa_text_contrary'))
              .textAlign(TextAlign.Center)
              .textOverflow({
                overflow: TextOverflow.Ellipsis
              })
              .maxLines(1)
          }
          .alignItems(VerticalAlign.Center)
          .justifyContent(FlexAlign.Center)
        }
        .focusOnTouch(true)
        .type(ButtonType.Normal)
        .borderRadius(20)
        .backgroundColor($r('sys.color.ohos_id_color_floating_button_bg_normal'))
        .constraintSize({
          minWidth: '100%',
          maxWidth: '100%',
          minHeight: 40,
          maxHeight: 40,
        })
        .padding({
          top: 4,
          bottom: 4,
          left: 16,
          right: 16,
        })
        .opacity(1)
        .stateEffect(true)
      }
      .onClick(() => {
        // Button tapping event
      })
    }.width('100%')
    .alignItems(HorizontalAlign.Center)
  }
}
```

**Execution result:**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/mFuGr7glTRmykl-_99c53g/en-us_image_0000002800110550.png?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=4510C224891C5C1266496C35068A049629565BE914671D2689306B1C4AD48351)

#### Defining Screen Data

#### Strings, Images, and Other Resources

The files are stored in the corresponding directory under **src/main/resources**.

#### Payment Method and Payment Type Enumerations

The sample code of the payment method class **PaymentType.ets** and the payment type enumeration class **CustPayType.ets** is as follows:

```
export class PaymentType {
  public payTypeSerialNo?: string;
  public payTypeDesc?: string;
  public paymentTypeTip?: string;
  public isAvailable?: boolean;
  public custPayType: string = '';
}
```

```
export enum CustPayType {
  NewBankCard = 'NewBankCard',
}
```

#### Payment Method Test Data

The sample code for defining the **TestData.ets** class for the payment method data used in the test is as follows:

```
import { PaymentType } from './PaymentType';

export const paymentTypeList: PaymentType[] = [
  {
    payTypeSerialNo: '1',
    payTypeDesc: 'XX bank debit card (0606)',
    isAvailable: true,
    custPayType: 'BankFastPayment',
  },
  {
    payTypeSerialNo: '2',
    payTypeDesc: 'XX bank debit card (0909)',
    isAvailable: true,
    custPayType: 'BankFastPayment',
  }
];

export const paymentTypes3PayShow: PaymentType[] = [
  {
    payTypeSerialNo: '3',
    payTypeDesc: 'QuickPass',
    isAvailable: true,
    custPayType: 'CloudFlashPayment',
  },
  {
    payTypeSerialNo: '4',
    payTypeDesc: 'WeChat Pay',
    isAvailable: true,
    custPayType: 'WECHAT_MICROPAY',
  }
]
```

#### Utility Class

The sample code for defining the **PaymentUtil.ets** class is as follows:

```
import { CustPayType } from '../data/CustPayType';
import { PaymentType } from '../data/PaymentType';

/**
 * Whether the payment tool is a new card.
 * @param paymentType Payment method.
 * @returns Whether a new card is used for payment.
 */
export const isNewCardPaymentType = (paymentType: PaymentType): boolean => {
  if (!paymentType) {
    return false;
  }
  return paymentType.custPayType === CustPayType.NewBankCard;
};

/**
 * Obtains the rounded corner value of an icon.
 * @param length Rounded corner value.
 * @returns Rounded corner value of the icon.
 */
export const getBorderRadius = (length: number): number => {
  // Calculate the rounded corner value based on the icon side length.
  return 7 / 27 * length;
}
```
