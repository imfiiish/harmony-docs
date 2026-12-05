---
title: "Render Fit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-renderfit
fileName: ts-universal-attributes-renderfit
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Universal Attributes > Visual Effects and Blur"
updated: "2026-12-02 12:00:17"
---
# Render Fit

The **renderFit** attribute sets how the final state of a component's content is rendered during its width and height animation process.

The initial APIs of this module are supported since API version 10. Updates will be marked with a superscript to indicate their earliest API version.

#### renderFit

renderFit(fitMode: RenderFit): T

Sets how the final state of the component's content is rendered during its width and height animation process. If it is not set via this API, the content size at the end of the animation is maintained, and the content always remains top-left aligned with the component.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Widget capability**: This API can be used in ArkTS widgets since API version 18.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fitMode | [RenderFit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#renderfit10) | Yes | Sets how the final state of the component's content is rendered during its width and height animation process. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### renderFit18+

renderFit(fitMode: Optional<RenderFit>): T

Sets how the final state of the component's content is rendered during its width and height animation process. If it is not set via this API, the content size at the end of the animation is maintained, and the content always remains top-left aligned with the component. Compared to [renderFit](#renderfit), this API supports the **undefined** type for the **fitMode** parameter.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Widget capability**: This API can be used in ArkTS widgets since API version 18.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fitMode | [Optional](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-custom-property#optionalt)<[RenderFit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#renderfit10)> | Yes | Sets how the final state of the component's content is rendered during its width and height animation process. If **fitMode** is set to **undefined**, the default value is used, which is equivalent to **RenderFit.TOP_LEFT**. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

For the [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent) component of the TEXTURE or SURFACE type, if the **renderFit** attribute is not set, it defaults to **RenderFit.RESIZE_FILL**.

For the [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent) component of the SURFACE type with an opaque black background color: In versions earlier than API version 18, the **renderFit** attribute only supports **RenderFit.RESIZE_FILL**; since API version 18, the **renderFit** attribute supports all its available enum values.

For the **XComponent** component created using the [ArkUI NDK API](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ndk-access-the-arkts-page), the [getAttribute](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-arkui-nativemodule-arkui-nativenodeapi-1#getattribute) function is not supported for obtaining the **renderFit** attribute value.

#### Example

This example demonstrates how to set different content fill modes for a component during width and height animations through the **renderFit** attribute.

```
// xxx.ets
@Entry
@Component
struct RenderFitExample {
  @State width1: number = 100;
  @State height1: number = 30;
  flag: boolean = true;

  build() {
    Column() {
      Text("Hello")
        .width(this.width1)
        .height(this.height1)
        .borderWidth(1)
        .textAlign(TextAlign.Start)
        .renderFit(RenderFit.LEFT)// The component's content stays at the final size and always aligned with the left of the component.
        .margin(20)

      Text("Hello")
        .width(this.width1)
        .height(this.height1)
        .textAlign(TextAlign.Center)
        .borderWidth(1)
        .renderFit(RenderFit.CENTER)// The component's content stays at the final size and always aligned with the center of the component.
        .margin(20)

      Button("animate")
        .onClick(() => {
          this.getUIContext()?.animateTo({ curve: Curve.Ease }, () => {
            if (this.flag) {
              this.width1 = 150;
              this.height1 = 50;
            } else {
              this.width1 = 100;
              this.height1 = 30;
            }
            this.flag = !this.flag;
          })
        })
    }.width("100%").height("100%").alignItems(HorizontalAlign.Center)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/IErl_Q_aRf2NRZz62EtDvw/en-us_image_0000002828550867.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D974E636250E0198F620636F09BA0CC97BD515F46ECBD64EADF799E15F8EF13)
