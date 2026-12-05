---
title: "Popup"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-popup
fileName: ohos-arkui-advanced-popup
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > System Preset UI Component Library"
updated: "2026-12-02 11:58:42"
---
# Popup

The **Popup** component is used to display popups in a specific style. It supports flexible combinations of icons, text, and buttons, and is suitable for scenarios such as notification prompts, information confirmation, and warning prompts. With customizable style options, it enables consistent popup interaction experiences to be implemented quickly.

- This component is supported since API version 11. Updates will be marked with a superscript to indicate their earliest API version.
- The APIs of this module can be used only in the stage model.
- Use this component with the custom popup features in [popup control](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-popup) for best results.

#### Modules to Import

```
import { Popup, PopupOptions, PopupTextOptions, PopupButtonOptions, PopupIconOptions } from '@kit.ArkUI';
```

#### Child Components

Not supported

#### Popup

Popup(options: PopupOptions): void

**Decorator**: @Builder

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [PopupOptions](#popupoptions) | Yes | Parameters of the popup. |

#### PopupOptions

Defines the style parameters of the popup.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| icon | [PopupIconOptions](#popupiconoptions) | No | Yes | Icon of the popup. **NOTE** The icon is not displayed when **width** and **height** are set to an invalid value or **0**. **Atomic service API**: This API can be used in atomic services since API version 12. |
| title | [PopupTextOptions](#popuptextoptions) | No | Yes | Title of the popup. By default, no title is displayed. **Atomic service API**: This API can be used in atomic services since API version 12. |
| message | [PopupTextOptions](#popuptextoptions) | No | No | Content of the popup. By default, no content is displayed. **NOTE** **fontWeight** is not available for **message**. **Atomic service API**: This API can be used in atomic services since API version 12. |
| showClose | boolean \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | No | Yes | Whether to show the close button. **true**: Show the close button. **false**: Do not show the close button. **Resource**: Show the corresponding icon. Default value: **true** **Atomic service API**: This API can be used in atomic services since API version 12. |
| onClose | () => void | No | Yes | Callback for the popup close button. By default, no callback is set for the close button. **Atomic service API**: This API can be used in atomic services since API version 12. |
| buttons | [[PopupButtonOptions](#popupbuttonoptions)?,[PopupButtonOptions](#popupbuttonoptions)?] | No | Yes | Buttons of the popup. A maximum of two buttons can be set. By default, no buttons are displayed. **Atomic service API**: This API can be used in atomic services since API version 12. |
| direction12+ | [Direction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#direction) | No | Yes | Layout direction of the popup content. For details about the available enums, see [Direction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#direction). Default value: **Direction.Auto** **Atomic service API**: This API can be used in atomic services since API version 12. |
| maxWidth18+ | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) | No | Yes | Maximum width of the popup. Custom width display is supported. **NOTE** 1. When a resource type is used, the parameter type must be consistent with the type of the **maxWidth** attribute itself. 2. **maxWidth** is of the [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) type, which supports the number type and the percentage string type. The number type supports float and integer, for example, $r('app.float.maxWidth') and $r('app.integer.maxWidth'); the percentage string is, for example, '50%'. 3. When the type is **Resource** and no unit is set, the default unit is px. Default value: **400vp** **Atomic service API**: This API can be used in atomic services since API version 18. |

#### PopupTextOptions

Provides text style settings.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| text | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | No | Text content. |
| fontSize | number \| string \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | No | Yes | Font size of the text. Default value: $r('sys.float.ohos_id_text_size_body2') For the string type, the value can be a string that can be converted to a number (such as '10') or a string with a length unit (such as '10px'). Setting a percentage string is not supported. For the number type, the value range is (0, +∞). When the type is number, the unit is fp. |
| fontColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Text font color. Default value: **$r('sys.color.ohos_id_color_text_secondary')** |
| fontWeight | number \| [FontWeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#fontweight) \| string | No | Yes | Text font weight. For the number type, the value ranges from 100 to 900, at an interval of 100. A larger value indicates a heavier font weight. The default value is **400**. For the string type, only strings of the number type are supported, for example, **"400"**, **"bold"**, **"bolder"**, **"lighter"**, **"regular"**, and **"medium"**, which correspond to the enumerated values in **FontWeight**. Default value: **FontWeight.Regular** |

#### PopupButtonOptions

Defines the button attributes and events.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| text | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | No | Text of the button. |
| action | () => void | No | Yes | Click callback of the button. By default, no operation is performed. |
| fontSize | number \| string \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | No | Yes | Font size of the button text. Default value: $r('sys.float.ohos_id_text_size_button2') Optional values of the string type: a string that can be converted to a number (for example, '10') or a string with a length unit (for example, '10px'). Setting a percentage string is not supported. number: value range (0, +∞). When the type is number, the unit is fp. The default value is used when an abnormal value is set. |
| fontColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Font color of the button text. Default value: **$r('sys.color.ohos_id_color_text_primary_activated')** |

#### PopupIconOptions

Defines the icon options.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| image | [ResourceStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcestr) | No | No | Icon content. |
| width | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) | No | Yes | Icon width. Unit: vp. Default value: **32vp** |
| height | [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) | No | Yes | Icon height. Unit: vp. Default value: **32vp** |
| fillColor | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | No | Yes | Icon fill color. This property applies only to an SVG image. By default, the icon color is not changed. |
| borderRadius | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) \| [BorderRadiuses](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#borderradiuses9) | No | Yes | Rounded corner of the icon. Unit: vp. Default value: **$r('sys.float.ohos_id_corner_radius_default_s')** |

#### Example

#### Example 1: Setting the Popup Style

This example demonstrates how to customize the style of a popup by configuring **PopupIconOptions**, **PopupTextOptions**, and **PopupButtonOptions**.

```
// xxx.ets
import { Popup, PopupTextOptions, PopupButtonOptions, PopupIconOptions } from '@kit.ArkUI';

@Entry
@Component
struct PopupExample {
  build() {
    Row() {
      // Define a popup.
      Popup({
        // Set the icon through PopupIconOptions.
        icon: {
          // Replace $r('app.media.icon') with the image resource file you use.
          image: $r('app.media.icon'),
          width: 32,
          height: 32,
          fillColor: Color.White,
          borderRadius: 16
        } as PopupIconOptions,
        // Set the text content using the PopupTextOptions type.
        title: {
          text: 'This is a popup with PopupOptions',
          fontSize: 20,
          fontColor: Color.Black,
          fontWeight: FontWeight.Normal
        } as PopupTextOptions,
        // Set the text content using the PopupTextOptions type.
        message: {
          text: 'This is the message',
          fontSize: 15,
          fontColor: Color.Black
        } as PopupTextOptions,
        showClose: false,
        onClose: () => {
          console.info('close Button click');
        },
        // Set the button content using the PopupButtonOptions type.
        buttons: [{
          text: 'confirm',
          action: () => {
            console.info('confirm button click');
          },
          fontSize: 15,
          fontColor: Color.Black,
        },
          {
            text: 'cancel',
            action: () => {
              console.info('cancel button click');
            },
            fontSize: 15,
            fontColor: Color.Black
          },] as [PopupButtonOptions?, PopupButtonOptions?]
      })
    }
    .width(300)
    .height(200)
    .borderWidth(2)
    .justifyContent(FlexAlign.Center)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/gJ-gp17FSSShBO1JN8LB-A/en-us_image_0000002800271514.png?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=844E3F8128F89490D201FDE752998B9845FDC436EDE1A518193E230BF8FD9854)

#### Example 2: Implementing a Mirrored Layout

This example shows how to implement a mirrored layout for a popup by configuring **direction**.

```
// xxx.ets
import { Popup, PopupTextOptions, PopupButtonOptions, PopupIconOptions } from '@kit.ArkUI';

@Entry
@Component
struct PopupPage {
  @State currentDirection: Direction = Direction.Rtl;

  build() {
    Column() {
      // Define a popup.
      Popup({
        // Set the icon content using the PopupIconOptions type.
        direction: this.currentDirection,
        icon: {
          // Replace $r('app.media.icon') with the image resource file you use.
          image: $r('app.media.icon'),
          width: 32,
          height: 32,
          fillColor: Color.White,
          borderRadius: 16,
        } as PopupIconOptions,
        // Set the text through PopupTextOptions.
        title: {
          text: 'This is a popup with PopupOptions',
          fontSize: 20,
          fontColor: Color.Black,
          fontWeight: FontWeight.Normal,

        } as PopupTextOptions,
        // Set the text through PopupTextOptions.
        message: {
          text: 'This is the message',
          fontSize: 15,
          fontColor: Color.Black,
        } as PopupTextOptions,
        showClose: true,
        onClose: () => {
          console.info('close Button click');
        },
        // Set the button through PopupButtonOptions.
        buttons: [{
          text: 'confirm',
          action: () => {
            console.info('confirm button click');
          },
          fontSize: 15,
          fontColor: Color.Black,

        },
          {
            text: 'cancel',
            action: () => {
              console.info('cancel button click');
            },
            fontSize: 15,
            fontColor: Color.Black,
          },] as [PopupButtonOptions?, PopupButtonOptions?],
      })

    }
    .justifyContent(FlexAlign.Center)
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/VgSUlSJAT5igdel1fb6X7A/en-us_image_0000002800111580.png?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=860F8F378AF570FFB19FD7B22ABD315246F36BFB6F79250148EE0BB71E7409EA)

#### Example 3: Setting the Custom Width

This example demonstrates how to set the custom width for a popup using **maxWidth**.

```
// xxx.ets
import { Popup, PopupTextOptions, PopupButtonOptions, PopupIconOptions } from '@kit.ArkUI';

@Entry
@Component
struct PopupPage {

  build() {
    Row() {
      // Define a popup.
      Popup({
        // Set the custom width.
        maxWidth: '50%',
        // Set the icon content using the PopupIconOptions type.
        icon: {
          // Replace $r('app.media.startIcon') with the image resource file you use.
          image: $r('app.media.startIcon'),
          width: 32,
          height: 32,
          fillColor: Color.White,
          borderRadius: 16,
        } as PopupIconOptions,
        // Set the text content using the PopupTextOptions type.
        message: {
          text: 'This is the message. This is the message. This is the message. This is the message.',
          fontSize: 15,
          fontColor: Color.Black
        } as PopupTextOptions,
        showClose: false,
        onClose: () => {
          console.info('close Button click');
        },
        // Set the button content using the PopupButtonOptions type.
        buttons: [{
          text: 'OK',
          action: () => {
            console.info('confirm button click');
          },
          fontSize: 15,
          fontColor: Color.Black,
        },
          {
            text: 'Cancel',
            action: () => {
              console.info('cancel button click');
            },
            fontSize: 15,
            fontColor: Color.Black
          },] as [PopupButtonOptions?, PopupButtonOptions?]
      })
    }
    .width(400)
    .height(200)
    .borderWidth(2)
    .justifyContent(FlexAlign.Center)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/KIPVa-1pTWuAQXyNz9u3bA/en-us_image_0000002828551469.png?HW-CC-KV=V1&HW-CC-Date=20261205T130532Z&HW-CC-Expire=31536000000&HW-CC-Sign=390795CDE435C697EA02C19FE1909C1FEDADE13DE6AAEF14449467FC6BB05631)
