---
title: "Badge"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-badge
fileName: ts-container-badge
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Information Display"
updated: "2026-12-02 11:56:48"
---
# Badge

A badge container component that can be attached to a single component for information reminders. It supports three badge formats: number, string, and dot. You can customize the badge style (text color, size, badge color, and size) and display position. It is suitable for scenarios where users need to be reminded of new or unread messages, such as unread message counts and new feature prompts, helping users quickly identify and focus on important information and improving user experience.

This component is supported since API version 7. Updates will be marked with a superscript to indicate their earliest API version.

#### Child Components

This component supports only one child component.

- Child component types: system components and custom components, with support for rendering control types ([if/else](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-ifelse), [ForEach](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-foreach), and [LazyForEach](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-lazyforeach)).
- The width and height of a custom component are 0 by default. You need to set the width and height for it; otherwise, the badge component will not display.
- When there are multiple child components, only the last child component is displayed on the UI, but state updates of the remaining child components still trigger the re-layout and re-rendering of the **Badge** and all child components it includes.
- The Badge does not affect the layout of child components, that is, it does not actively avoid the component content.

#### APIs

#### Badge

Badge(value: BadgeParamWithNumber)

Creates a badge with the given numerical value.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [BadgeParamWithNumber](#badgeparamwithnumber) | Yes | Parameter of the number badge component, used to configure the Badge component created based on a number, including attributes such as message count, display position, and style. |

#### Badge

Badge(value: BadgeParamWithString)

Creates a badge with the given string.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [BadgeParamWithString](#badgeparamwithstring) | Yes | Options of the string-type badge. |

#### BadgeParam

Provides basic parameters for creating a badge.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| position | [BadgePosition](#badgeposition)\|[Position10+](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#position) | No | Yes | Badge display position. Default value: **BadgePosition.RightTop** **Note:** **Position**, as an input parameter, does not support setting percentage; when set to an invalid value, it is handled as **(0,0)**, where **(0,0)** is the upper-left corner of the component. When **BadgePosition** is used as an input parameter, it follows the [Direction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#direction) attribute to control the mirrored display. |
| style | [BadgeStyle](#badgestyle) | No | No | The **Badge** component can set styles, supporting setting the text color, size, badge color, and badge size. |

#### BadgeParamWithNumber

Inherits from [BadgeParam](#badgeparam) and has all attributes of **BadgeParam**.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| count | number | No | No | Number of reminder messages. **NOTE** When the value is less than or equal to 0 and less than **maxCount**, the badge is not displayed. Value range: [-2147483648, 2147483647]. If the value is out of range, 4294967296 is added to or subtracted from it to keep it within the range. If the value is not an integer, the decimal part is discarded, for example, 5.5 becomes 5. |
| maxCount | number | No | Yes | Maximum number of messages. When the number exceeds the maximum, only **maxCount+** is displayed. For example, when **maxCount** is 99, 99+ is displayed. Default value: **99** Value range: [-2147483648, 2147483647]. If the value is out of range, 4294967296 is added to or subtracted from it to keep it within the range. If the value is not an integer, the decimal part is discarded, for example, 5.5 becomes 5. |

#### BadgeParamWithString

Inherits from [BadgeParam](#badgeparam) and has all attributes of **BadgeParam**.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| value | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | No | Text string of the prompt content. **Note:** When value is an empty string, the text is not displayed and only the dot badge is displayed. Since API version 20, the ResourceStr type is supported. |

#### BadgePosition

Enumerates the badge display positions.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Value | Description |
| --- | --- | --- |
| RightTop | - | The badge is displayed in the upper right corner. |
| Right | - | The badge is displayed in the vertical center on the right. |
| Left | - | The badge is displayed in the vertical center on the left. |

#### BadgeStyle

Defines the style of a badge, including the text color, size, font weight, badge color, and badge size.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| color | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Text color. Default value: **Color.White** **Widget capability**: This API can be used in ArkTS widgets since API version 9. **Atomic service API**: This API can be used in atomic services since API version 11. |
| fontSize | number \| [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Text size. The string type supports only the string form of a number value, which can carry a unit. The supported units are "px", "vp", "fp", and "lpx", for example, "10" and "10fp". When no unit is carried, the default unit is "fp". Default value: 10vp Default unit: fp Value range: greater than 0; when the value is 0, the text is not displayed; when the value is less than 0, the default value is used. **NOTE** 1. This parameter does not support setting percentage. When set to a percentage, the default value is used. 2. The ResourceStr type is supported since API version 20. **Widget capability**: This API can be used in ArkTS widgets since API version 9. **Atomic service API**: This API can be used in atomic services since API version 11. |
| badgeSize | number \| [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Badge size. The string type supports only the string form of a number value, which can carry a unit. The supported units are "px", "vp", "fp", and "lpx", for example, "16" and "16fp". When no unit is carried, the default unit is "fp". Default value: 16vp Default unit: fp Value range: greater than 0; when the value is 0, the **Badge** is not displayed; when the value is less than 0, the default value is used. **NOTE** 1. This parameter does not support setting percentage. When set to a percentage, the default value is used. 2. The **ResourceStr** type is supported since API version 20. 3. When **fontSize** is set and **badgeSize** is less than **fontSize**, **badgeSize** takes effect as **fontSize**. **Widget capability**: This API can be used in ArkTS widgets since API version 9. **Atomic service API**: This API can be used in atomic services since API version 11. |
| badgeColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Badge color. Default value: **Color.Red** **Widget capability**: This API can be used in ArkTS widgets since API version 9. **Atomic service API**: This API can be used in atomic services since API version 11. |
| fontWeight10+ | number \| [FontWeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#fontweight) \| [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | Yes | Font weight of the text. The value range of the number type is [100, 900], with an interval of 100. The larger the value, the bolder the font. When the number type is set to a value outside the value range, the default value 400 is used. The string type supports only the string form of a number value, for example, "400", as well as "bold", "bolder", "lighter", "regular", and "medium", which correspond to the respective enum values in **FontWeight**. Default value: **FontWeight.Normal** **NOTE** This parameter does not support setting percentage. When set to a percentage, the default value is used. The ResourceStr type is supported since API version 20. **Atomic service API**: This API can be used in atomic services since API version 11. **Model restriction:** This API can be used only under the stage model. |
| borderColor10+ | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Board stroke color. Default value: **Color.Red** **Atomic service API**: This API can be used in atomic services since API version 11. **Model restriction:** This API can be used only under the stage model. |
| borderWidth10+ | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | No | Yes | Board stroke width. Default value: **1** Unit: vp **NOTE** This parameter does not support setting percentage. When set to a percentage, the default value is used. **Atomic service API**: This API can be used in atomic services since API version 11. **Model restriction:** This API can be used only under the stage model. |
| outerBorderColor22+ | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Board outer stroke color. Default value: **Color.White** **Atomic service API**: This API can be used in atomic services since API version 22. **Model restriction:** This API can be used only under the stage model. |
| outerBorderWidth22+ | [LengthMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#lengthmetrics12) | No | Yes | Board outer stroke width. Default value: **0** Unit: vp This parameter does not support setting percentage. When set to a percentage, the default value is used. **Atomic service API**: This API can be used in atomic services since API version 22. **Model restriction:** This API can be used only under the stage model. |
| enableAutoAvoidance22+ | boolean | No | Yes | Whether to avoid the badge text when it extends. **true** indicates avoidance, and **false** indicates no avoidance. Default value: **false** **NOTE** 1. The avoidance effect is that the badge text extends and is displayed within the component. 2. When the width of the outer stroke is greater than 0, the extension start point of the badge is the inner side of the outer stroke. 3. When **position** is set to a specific coordinate value, the badge does not perform avoidance. **Atomic service API**: This API can be used in atomic services since API version 22. **Model restriction:** This API can be used only under the stage model. |

When borderWidth is greater than 0 and the colors of borderColor and badgeColor are different, the badge is drawn first and then the border. Because edge pixels are anti-aliased, semi-transparent pixels are generated, and border lines in the badgeColor color appear at the four corners. To implement such a scenario, you are advised to use the [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text) component and set [outline](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-outline#outline) instead of the Badge component.

#### Attributes

The [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes) are supported.

#### Events

The [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-events) are supported.

#### Examples

#### Example 1: Setting the Badge Content

This example uses the input parameter **count** of [BadgeParamWithNumber](#badgeparamwithnumber) and the input parameter **value** of [BadgeParamWithString](#badgeparamwithstring) to display different effects of the badge component when null, a character, or a number is passed in.

```
// xxx.ets
@Entry
@Component
struct BadgeExample {
  @Builder
  tabBuilder(index: number) {
    Column() {
      if (index === 2) {
        Badge({
          value: '',
          style: { badgeSize: 6, badgeColor: '#FA2A2D' }
        }) {
          Image('/common/public_icon_off.svg')
            .width(24)
            .height(24)
        }
        .width(24)
        .height(24)
        .margin({ bottom: 4 })
      } else {
        Image('/common/public_icon_off.svg')
          .width(24)
          .height(24)
          .margin({ bottom: 4 })
      }
      Text('Tab')
        .fontColor('#182431')
        .fontSize(10)
        .fontWeight(500)
        .lineHeight(14)
    }.width('100%').height('100%').justifyContent(FlexAlign.Center)
  }

  @Builder
  itemBuilder(value: string) {
    Row() {
      Image('common/public_icon.svg').width(32).height(32).opacity(0.6)
      Text(value)
        .width(177)
        .height(21)
        .margin({ left: 15, right: 76 })
        .textAlign(TextAlign.Start)
        .fontColor('#182431')
        .fontWeight(500)
        .fontSize(16)
        .opacity(0.9)
      Image('common/public_icon_arrow_right.svg').width(12).height(24).opacity(0.6)
    }.width('100%').padding({ left: 12, right: 12 }).height(56)
  }

  build() {
    Column() {
      // Badge of the red dot type
      Text('dotsBadge').fontSize(18).fontColor('#182431').fontWeight(500).margin(24)
      Tabs() {
        TabContent()
          .tabBar(this.tabBuilder(0))
        TabContent()
          .tabBar(this.tabBuilder(1))
        TabContent()
          .tabBar(this.tabBuilder(2))
        TabContent()
          .tabBar(this.tabBuilder(3))
      }
      .width(360)
      .height(56)
      .backgroundColor('#F1F3F5')

      // Create a badge with the given string.
      Column() {
        Text('stringBadge').fontSize(18).fontColor('#182431').fontWeight(500).margin(24)
        List({ space: 12 }) {
          ListItem() {
            Text('list1').fontSize(14).fontColor('#182431').margin({ left: 12 })
          }
          .width('100%')
          .height(56)
          .backgroundColor('#FFFFFF')
          .borderRadius(24)
          .align(Alignment.Start)

          ListItem() {
            Badge({
              value: 'New',
              position: BadgePosition.Right,
              style: { badgeSize: 16, badgeColor: '#FA2A2D' }
            }) {
              Text('list2').width(27).height(19).fontSize(14).fontColor('#182431')
            }.width(49.5).height(19)
            .margin({ left: 12 })
          }
          .width('100%')
          .height(56)
          .backgroundColor('#FFFFFF')
          .borderRadius(24)
          .align(Alignment.Start)
        }.width(336)

        // Create a badge with the given numerical value.
        Text('numberBadge').fontSize(18).fontColor('#182431').fontWeight(500).margin(24)
        List() {
          ListItem() {
            this.itemBuilder('list1')
          }

          ListItem() {
            Row() {
              Image('common/public_icon.svg').width(32).height(32).opacity(0.6)
              Badge({
                count: 1,
                position: BadgePosition.Right,
                style: { badgeSize: 16, badgeColor: '#FA2A2D' }
              }) {
                Text('list2')
                  .width(177)
                  .height(21)
                  .textAlign(TextAlign.Start)
                  .fontColor('#182431')
                  .fontWeight(500)
                  .fontSize(16)
                  .opacity(0.9)
              }.width(240).height(21).margin({ left: 15, right: 11 })

              Image('common/public_icon_arrow_right.svg').width(12).height(24).opacity(0.6)
            }.width('100%').padding({ left: 12, right: 12 }).height(56)
          }

          ListItem() {
            this.itemBuilder('list3')
          }

          ListItem() {
            this.itemBuilder('list4')
          }
        }
        .width(336)
        .height(232)
        .backgroundColor('#FFFFFF')
        .borderRadius(24)
        .padding({ top: 4, bottom: 4 })
        .divider({
          strokeWidth: 0.5,
          color: 'rgba(0,0,0,0.1)',
          startMargin: 60,
          endMargin: 12
        })
      }.width('100%').backgroundColor('#F1F3F5').padding({ bottom: 12 })
    }.width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/nDrTRuS_R52xQvUknXsTqA/en-us_image_0000002800271296.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=CB703CF220BC44ED349D96630A90AD92435E4FC8DE61BA37C31E6271B5A8E812)

#### Example 2: Controlling the Badge Visibility with Numbers

This example shows how to use the **count** property to toggle the visibility of the **Badge** component. Specifically, when the **count** property is set to **0**, the badge is hidden; when it is set to **1**, the badge becomes visible.

```
@Entry
@Component
struct Index {
  @State badgeCount: number = 1;

  build() {
    Column({ space: 40 }) {
      Badge({
        count: this.badgeCount,
        style: {},
        position: BadgePosition.RightTop,
      }) {
        Image($r('app.media.startIcon'))
          .width(50)
          .height(50)
      }
      .width(55)

      Button('count 0').onClick(() => {
        this.badgeCount = 0;
      })
      Button('count 1').onClick(() => {
        this.badgeCount = 1;
      })
    }
    .margin({ top: 20 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/VgSez7YlRSOUChyoM8zbeA/en-us_image_0000002800111360.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=18DFA8271255DFBE4F8BBE8727E35C879B8E159F3E799E1D705FB4EFA9104769)

#### Example 3: Setting the Outer Border and Text Extension Mode

Since API version 22, this example uses the **outerBorderColor** and **outerBorderWidth** attributes to set the outer border, and uses the **enableAutoAvoidance** attribute to set whether to avoid the badge text extension.

```
// This example implements the custom outer border and text extension direction of the Badge component.
import { LengthMetrics } from '@kit.ArkUI';

@Entry
@Component
struct Index {
  @State badgeValue: string = '1234';
  @State textAvoid: boolean[] = [false, true];
  @State textAvoidIndex: number = 0;
  @State textAvoidString: string [] = ['false', 'true'];
  build() {
    Column() {
      Badge({
        value: this.badgeValue,
        style: {
          badgeSize: 30,
          fontSize: 20,
          outerBorderColor : Color.Pink,
          outerBorderWidth : LengthMetrics.vp(5),
          enableAutoAvoidance : this.textAvoid[this.textAvoidIndex]
        },
        position: BadgePosition.RightTop
      }) {
        // Replace $r('app.media.startIcon') with the image resource file you use.
        Image($r('app.media.startIcon'))
          .width(80)
          .height(80)
      }
      .direction(Direction.Ltr)
      .margin({ top: 20, bottom: 20 })
      Button('enableAutoAvoidance : ' + this.textAvoidString[this.textAvoidIndex])
        .onClick(() => {
          this.textAvoidIndex = (this.textAvoidIndex + 1) % this.textAvoidString.length;
        })
    }
    .width('100%')
    .height('80%')
    .alignItems(HorizontalAlign.Center)
    .justifyContent(FlexAlign.Center)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/d6U9o88KStq6hH27uEzy9A/en-us_image_0000002828551251.png?HW-CC-KV=V1&HW-CC-Date=20261205T130529Z&HW-CC-Expire=31536000000&HW-CC-Sign=1E0F51B35590463DA752FC4DFCD96B77DA7E6F469F770442E0AF3F2D8D7158B9)
