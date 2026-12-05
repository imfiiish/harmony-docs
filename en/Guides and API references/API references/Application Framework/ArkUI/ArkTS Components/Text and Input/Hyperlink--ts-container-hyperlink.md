---
title: "Hyperlink"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-hyperlink
fileName: ts-container-hyperlink
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Text and Input"
updated: "2026-12-02 11:58:15"
---
# Hyperlink

The **Hyperlink** component supports two display forms: text and image. Tapping within the component area redirects to a specified web page. It is suitable for scenarios where external web links are opened within an app. This component must be used with the system browser.

- This component is supported since API version 7. Updates will be marked with a superscript to indicate their earliest API version.
- This component can only be used with the system browser.

#### Required Permissions

When a network connection is required to redirect to the target web page, you need to apply for the **ohos.permission.INTERNET** permission. For details about how to apply, see [Declaring Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions).

#### Child Components

This component can contain the [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image) child component.

#### APIs

Hyperlink(address: string | Resource, content?: string | Resource)

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| address | string \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | Yes | Web page address of the jump of the Hyperlink component. |
| content | string \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | No | Text displayed by the **Hyperlink** component. Default value: ''. If this parameter is not set and the component has no child component, the value of the address parameter is displayed by default. **Note:** If the component has child components, the hyperlink text is not displayed. |

#### Attributes

In addition to the [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes), the following attributes are supported.

#### color

color(value: Color | number | string | Resource)

Sets the color of the hyperlink text.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [Color](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#color) \| number \| string \| [Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resource) | Yes | Color of the hyperlink text Default value of phone: #ff0a59f7 |

#### Example

This example shows how to create hyperlinks with both images and text that can be clicked to navigate to a specified URL.

```
@Entry
@Component
struct HyperlinkExample {
  build() {
    Column() {
      Column() {
        Hyperlink('https://example.com/') {
          // Replace $r('app.media.bg') with the image resource file you use.
          Image($r('app.media.bg'))
            .width(200)
            .height(100)
        }
      }

      Column() {
        Hyperlink('https://example.com/', 'Go to the developer website')
        .color(Color.Blue)
      }
    }.width('100%').height('100%').justifyContent(FlexAlign.Center)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/ESxN6BuhRpi0z8l1lACSjg/en-us_image_0000002828551169.png?HW-CC-KV=V1&HW-CC-Date=20261205T130528Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F0FB79667ECDBEB99353EC40738117A8F502B42A7960487C7A1AF47F49F443D)
