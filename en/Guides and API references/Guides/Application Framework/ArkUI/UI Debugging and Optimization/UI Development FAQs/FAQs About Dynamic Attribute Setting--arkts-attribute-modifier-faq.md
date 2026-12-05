---
title: "FAQs About Dynamic Attribute Setting"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-attribute-modifier-faq
fileName: arkts-attribute-modifier-faq
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Debugging and Optimization > UI Development FAQs"
updated: "2026-12-02 11:51:09"
---
# FAQs About Dynamic Attribute Setting

This topic addresses common issues related to dynamic attribute setting.

#### Using AttributeModifier to Set Component Dynamic Attributes Causes JS Crash

**Symptom**

A [JS crash](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/jscrash-guidelines) occurs after **AttributeModifier** is used to [set dynamic attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier) for a component.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/0P2__OP8ROWpt5ZGIaTzMA/en-us_image_0000002828669369.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=D58FC2A13EF518D1F6E6BFF92614A19576AC84AB818ADC4080DC9ACD0D350919)

**Solution**

Go to the error log as prompted, view the error cause, and rectify the fault. For details, see the code example below.

**Code Example**

This example binds **AttributeModifier** to a **Button** to demonstrate a scenario where **AttributeModifier** throws an exception when setting an unsupported attribute. After running the sample code, a JS Crash error occurs. Refer to the animation below to jump to the specific error scenario. In this example, deleting the **reuseId**-related code allows it to run normally.

```
// xxx.ets
// Set the custom AttributeModifier for the Button component attributes.
class MyButtonModifier implements AttributeModifier<ButtonAttribute> {

  applyNormalAttribute(instance: ButtonAttribute): void {
    instance.reuseId('String') // Deleting this line will allow the application to run normally.
    instance.backgroundColor(Color.Red)
  }
}

@Entry
@Component
struct AttributeDemo {
  @State modifier: MyButtonModifier = new MyButtonModifier();

  build() {
    Row() {
      Column() {
        Button('Button')
          .attributeModifier(this.modifier)
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/zSY61zlMT_uYJeEHzSHc_w/en-us_image_0000002800269488.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=9F16FBBD293BA0E8ACC123F6E9F1C970C608FCC2E8C080EFFA0E0C80D12A6ED6)
