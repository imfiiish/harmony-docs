---
title: "FAQs About Buttons and Selection Components"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-select-component-faq
fileName: arkts-select-component-faq
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Debugging and Optimization > UI Development FAQs"
updated: "2026-12-02 11:50:46"
---
# FAQs About Buttons and Selection Components

This topic addresses frequently asked questions regarding buttons and selection components.

#### How Are the Slider Thumb and Track of the Slider Component Aligned?

The **Slider** component supports three display styles defined by [SliderStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-slider#sliderstyle). Both **SliderStyle.OutSet** and **SliderStyle.InSet** include visible slider thumbs. When the slider progress is at the minimum value, the alignment behavior differs between these two styles:

**SliderStyle.OutSet**: The thumb center aligns with the track endpoint.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/Z5LIf_WJRHGf-drt1_kT7g/en-us_image_0000002828669365.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=E5EC98B674A37D45FD68A1CCA24C9C164F3A43670BCDD4110679A153221594B9)

**SliderStyle.InSet**: The slider thumb aligns with the track centerline (midpoint of the track endpoint height).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/rqHv17X0TNGgMzT0-2A2eQ/en-us_image_0000002800269484.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE58EA8054234A686A3B698937214F1F3452C1FBE31C9EC09482C1C91B81E006)

**Example**

```
@Entry
@Component
struct Index {
  build() {
    Column() {
      Slider({
        style: SliderStyle.OutSet
      })
        .blockSize({
          width: 20,
          height: 20
        })
        .trackThickness(50)
      Slider({
        style: SliderStyle.InSet
      })
        .blockSize({
          width: 20,
          height: 20
        })
        .trackThickness(50)
    }
    .height('100%')
    .width('100%')
  }
}
```

#### Inconsistent Default Font Weight When AttributeModifier Is Used to Set LabelStyle of a Button

**Symptom**

When **LabelStyle** is set for the **Button** component, the default font weight of the label text is inconsistent in different setting modes.

**Possible Causes**

There are two ways to set **LabelStyle**:

- Set [LabelStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#labelstyle10) directly. In this case, the default value of the **weight** attribute in **font** is **FontWeight.Medium**, which corresponds to the value **500**.
- Set **LabelStyle** through the [AttributeModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier) API. In this case, the default value of the **weight** attribute in **font** is **400**, which is different from the default value described in the **LabelStyle** description.

**Solution**

To avoid display differences caused by different setting ways, you are advised to explicitly specify the **weight** value when setting **LabelStyle** through the **AttributeModifier** API to ensure that the text style meets the expectation. The following is an example:

```
// pages/ButtonModifierFAQ.ets
class MyButtonModifier1 implements AttributeModifier<ButtonAttribute> {
  applyNormalAttribute(instance: ButtonAttribute): void {
    instance.labelStyle({});
  }
}

class MyButtonModifier2 implements AttributeModifier<ButtonAttribute> {
  applyNormalAttribute(instance: ButtonAttribute): void {
    instance.labelStyle({
      font: {
        weight: FontWeight.Medium
      }
    });
  }
}

@Entry
@Component
struct Index {
  @State modifier1: MyButtonModifier1 = new MyButtonModifier1();
  @State modifier2: MyButtonModifier2 = new MyButtonModifier2();

  build() {
    Column() {
      Text('normal')
      // Set labelStyle for the Button component. The default value of weight in the font attribute is 500.
      Button('DemoButtonTest')
        .width(100)
        .labelStyle({})
      Divider()
      // Set labelStyle via AttributeModifier. The default value of weight in the font attribute is 400.
      Text('modifier1')
      Button('DemoButtonTest')
        .width(100)
        .attributeModifier(this.modifier1)

      Text('modifier2')
      Button('DemoButtonTest')
        .width(100)
        .attributeModifier(this.modifier2)
    }.height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/p3jcug3MTOGLaxVsokoMDg/en-us_image_0000002800109548.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=B4C52BA37E9C5891F6C288AC7ED5D1FEBC05A69F765CD28558DB9CF0C2548D1F)

#### Inconsistency Between ButtonType Enum Values and Numeric Values When Setting the Button Component Type

**Symptom**

The type attribute of the Button component supports setting via the [ButtonType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#buttontype) enum or a numeric value. However, the enum values defined in the SDK do not match the actual numeric values accepted by type. For example, the ButtonType.ROUNDED_RECTANGLE enum value is 3, but type(ButtonType.ROUNDED_RECTANGLE) and type(3) produce different effects.

**Possible Causes**

The numeric values defined in the [ButtonType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#buttontype) enum only represent the indices of the enum items and differ from the actual numeric values accepted by the type attribute. The mapping is as follows:

| ButtonType Enum | Enum Value | Actual type Value |
| --- | --- | --- |
| Normal | 2 | 0 |
| Capsule | 0 | 1 |
| Circle | 1 | 2 |
| ROUNDED_RECTANGLE | 3 | 8 |

Therefore, type(8) produces the same effect as type(ButtonType.ROUNDED_RECTANGLE), while type(3) does not correspond to any valid type. Before API version 18, the default value ButtonType.Capsule is used; in API version 18 and later, the default value ButtonType.ROUNDED_RECTANGLE is used.

**Solution**

You are advised to use the [ButtonType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#buttontype) enum for configuration to avoid potential confusion caused by using numeric values directly. If you must use a numeric value, refer to the "Actual type Value" column in the table above.

**Example**

```
// pages/ButtonTypeFAQ.ets
@Entry
@Component
struct ButtonTypeDemo {
  build() {
    Column({ space: 20 }) {
      // Use enum settings (recommended).
      Text('Use enum settings:')
      Button('Capsule')
        .type(ButtonType.Capsule)
      Button('Circle')
        .type(ButtonType.Circle)
      Button('Normal')
        .type(ButtonType.Normal)
      Button('ROUNDED_RECTANGLE')
        .type(ButtonType.ROUNDED_RECTANGLE)

      // Use numeric settings (the actual type value is required).
      Text('Use numeric settings:')
      Button('type(1)')
        .type(1) // Equivalent to ButtonType.Capsule.
      Button('type(2)')
        .type(2) // Equivalent to ButtonType.Circle.
      Button('type(0)')
        .type(0) // Equivalent to ButtonType.Normal.
      Button('type(8)')
        .type(8) // Equivalent to ButtonType.ROUNDED_RECTANGLE.

      // Incorrect example: using SDK enum values as the type number.
      Text('Incorrect example (using SDK enum values):')
      Button('type(3)')
        .type(3) // Does not correspond to any type; the default style is used.
    }
    .width('100%')
    .height('100%')
    .backgroundColor(Color.White)
    .justifyContent(FlexAlign.Center)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/6Ot4169cSKm_8OYyiBYufQ/en-us_image_0000002828549441.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=6FDC4C5F50D0F3604B1D3A5DD2DB85B36FBA714DD720831711BBA263D7FFDBB9)
