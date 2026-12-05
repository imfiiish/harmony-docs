---
title: "What should I do if the XComponent component in surface mode displays abnormally after renderFit is set?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-383
fileName: faqs-arkui-383
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:08"
---
# What should I do if the XComponent component in surface mode displays abnormally after renderFit is set?

**Solution**

If the content of the **XComponent** component in surface mode does not match the component size, you can set the [renderFit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-renderfit#renderfit18) attribute to stretch, center, or scale the content to fit. For versions earlier than API version 18, the [renderFit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-renderfit#renderfit18) attribute of the **XComponent** component in surface mode can only be set to **RenderFit.RESIZE_FILL**. If other values are set, the display may be abnormal on some devices. If you need to set other attributes, upgrade to API version 18 or add the keyword **RenderFitSurface** to the **id** field of the **XComponent** component to correct the display effect. Upgrading to API version 18 is the recommended solution, applicable to newly developed projects; the **id** field modification solution is suitable for projects that need to be compatible with older API versions.

**Sample Code**

```
@Entry
@Component
struct XComponentSurfaceRenderFit {
  @State xcWidth: number = 500;
  @State xcHeight: number = 700;
  myXComponentController: XComponentController = new XComponentController();

  build() {
    Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Start }) {
      XComponent({
        id: 'myXComponent_RenderFitSurface', // When the string of the id contains "RenderFitSurface", RenderFit can be displayed correctly
        type: XComponentType.SURFACE,
        controller: this.myXComponentController
      })
        .width(this.xcWidth)
        .height(this.xcHeight)
        .renderFit(RenderFit.CENTER)
    }
    .width('100%')
  }
}
```
