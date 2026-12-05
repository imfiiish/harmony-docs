---
title: "FAQs About Immersive Lighting"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-immersive-light-sense-faq
fileName: arkts-immersive-light-sense-faq
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Immersive Light Sense"
updated: "2026-12-02 11:50:52"
---
# FAQs About Immersive Lighting

This document provides common issues and solutions encountered during the development of immersive light sense. For a complete introduction and development guide to immersive light sense, see [Immersive Light Sense Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-immersive-light-sense-overview).

#### Differences in Material Levels and Styles Between uiMaterial and hdsMaterial

Both [uiMaterial](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial) and [hdsMaterial](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hdsmaterial) provide immersive system material capabilities, but they differ in the material levels and styles they offer.

1. Differences in immersive material levels
  To ensure smooth use of immersive light effects on devices with different computing power, both **uiMaterial** and **hdsMaterial** define different material levels through **MaterialLevel**. The usage of the two materials differs.
  - uiMaterial.MaterialLevel: includes three enumerations: EXQUISITE, GENTLE, and SMOOTH, which correspond to the material levels of devices with high, medium, and low computing power, respectively. The material level is determined by the device, meaning it is adaptive. It can only be obtained through uiMaterial.getGlobalMaterialLevel and cannot be set.
  - hdsMaterial.MaterialLevel: includes four levels: EXQUISITE, GENTLE, SMOOTH, and ADAPTIVE, corresponding to exquisite, gentle, smooth, and adaptive material effects, respectively. You can set the material level in components, for example, via materialLevel in the SystemMaterialParams of the HdsNavigation component. The ADAPTIVE material level in MaterialLevel indicates that the system automatically adapts the material level based on the device performance. If EXQUISITE or GENTLE is used on a device with low computing power, frame freezing and overheating may occur. Therefore, when using hdsMaterial to set the immersive system material level, you are advised to set the level to ADAPTIVE to achieve the same material level adaptation effect as uiMaterial.
2. Differences in immersive material styles
  - uiMaterial: provides ImmersiveStyle to set the immersive material style. Different material styles correspond to different material thicknesses, which mainly include the blur degree, highlight effects, and other visual properties of the material. On devices with high and medium computing power, you can use ImmersiveStyle to further adjust the material thickness at the same material level. On devices with low computing power, only one material style is supported, and the ImmersiveStyle enumeration does not take effect. For details about the material style effect, see Example 1: Configuring the Immersive System Material.
  - hdsMaterial: does not provide the material thickness style equivalent to uiMaterial.ImmersiveStyle. The final material effect of a component is determined by materialType and materialLevel attributes in the SystemMaterialParams, as well as the component's differentiated implementation. The HdsNavigation component is used as an example. For details about the material style effect, see Using Custom Immersive Light Effects.

#### No Material Effect Is Visible After Setting Immersive System Material for a Component

#### Component Outside the Immersive Light Sense Effective Scope

**Symptom**

- After immersive light sense is enabled, the component does not display the immersive light sense effect.
- The log contains the following message: Material inactive: out of scope. Use component in navigation title bar or Tabbar.

**Possible Causes**

After immersive light sense is enabled,

- The immersive light sense effect of specified popup components (AlertDialog, ActionSheet, CustomDialog, CalendarPickerDialog, DatePickerDialog, TimePickerDialog, TextPickerDialog, SelectionMenu, AlphabetIndexer popup, and the text menu triggered by long press or double tap after setting copyOption for Text) can take effect on the full page.
- The immersive light sense effect of specified popup APIs (PromptAction, ArkUI_NativeDialog, @ohos.promptAction (popup), Popup control, Tips control, Menu control, Sheet transition) can take effect on the full page.
- The immersive light sense effect of Slider, Toggle, and Select can take effect on the full page.
- Other components take effect only in the Navigation/NavDestination title bar or in the bottom TabBar of horizontal Tabs where barPosition is BarPosition.End. Setting the immersive light sense effect in other areas does not take effect.

**Solution**

Place the component that requires the immersive light sense effect in the Navigation/NavDestination title bar, or in the bottom TabBar of horizontal Tabs where barPosition is BarPosition.End.

If the effective scope requirement cannot be met, use universal attributes such as [backgroundColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundcolor) instead of the material effect.

**Example**

The following example shows the display effect of enabling immersive light sense in the Navigation title bar and in the Navigation content area, respectively. The Column in the Navigation title bar takes effect normally when immersive light sense is enabled. The Column component in the Navigation content area does not take effect because it is not located in the Navigation title bar or the bottom TabBar.

The illustration in this example shows the strong effect on a high computing power device. The component's immersive light sense effect is automatically adjusted based on the device computing power and the immersive light sense effect set by the user in the system, so no additional adaptation is required.

```
import { CircleShape, TitleBarType, uiMaterial } from '@kit.ArkUI';

@Entry
@Component
struct MaterialScopeAdaptExample {
  private arr: number[] = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9];
  @State titleHeight: number = 140;

  @Builder
  NavigationTitle() {
    Row() {
      // Replace $r('app.string.title_bar') with the actual resource file. In this example, the value of the resource file is "Title Bar".
      Text($r('app.string.title_bar'))
        .fontColor('#182431')
        .fontSize(30)
        .lineHeight(41)
        .fontWeight(700)
      Blank()
      Column() {
        SymbolGlyph($r('sys.symbol.a_3d_square_fill'))
      }
      .width(50)
      .height(50)
      .clipShape(new CircleShape({
        width: 50,
        height: 50
      }))
      .justifyContent(FlexAlign.Center)
      .backgroundColor(Color.Transparent)
      // Enable immersive light sense in the Navigation title bar. Within the effective range, the immersive light sense effect takes effect.
      .systemMaterial(new uiMaterial.ImmersiveMaterial({
        style: uiMaterial.ImmersiveStyle.THIN,
      }))
    }
    .alignItems(VerticalAlign.Center)
    .width('100%')
    .padding(16)
    .height(this.titleHeight)
  }

  build() {
    Column() {
      Navigation() {
        Column() {
          Row() {
            // Replace $r('app.string.content_area') with the actual resource file. In this example, the value of the resource file is "Content Area".
            Text($r('app.string.content_area'))
                .fontColor('#182431')
                .fontSize(30)
                .lineHeight(41)
                .fontWeight(700)
                
            Blank()

            Column() {
              SymbolGlyph($r('sys.symbol.a_3d_square_fill'))
            }
            .width(50)
            .height(50)
            .clipShape(new CircleShape({
              width: 50,
              height: 50
            }))
            .justifyContent(FlexAlign.Center)
            .backgroundColor(Color.Transparent)
            // Enable immersive light sense in the Navigation content. Outside the effective range, the immersive light sense effect does not take effect.
            .systemMaterial(new uiMaterial.ImmersiveMaterial({
              style: uiMaterial.ImmersiveStyle.THIN,
            }))
          }
          .width('100%')
          .borderRadius(16)
        }
        .width('100%')
        .height('100%')
        .padding(16)
        .backgroundColor('#FFFFFF')
        .linearGradient({
          angle: 0,
          colors: [
            ['#004AAF', 0.0],
            ['#2787D9', 0.5],
            ['#F0FAFF', 1.0]
          ]
        })
        .justifyContent(FlexAlign.Center)
        .alignItems(HorizontalAlign.Center)
      }
      .title({ builder: this.NavigationTitle, height: this.titleHeight }, { barStyle: BarStyle.STACK })
    }.width('100%').height('100%').backgroundColor('#F1F3F5')
  }
}
```

#### Background Color or Background Blur Obscures the Material Effect

**Symptom**

After calling the [systemMaterial](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#systemmaterial) API to enable immersive light sense for a component, the component's visual appearance does not change and still displays a solid-color background or no material effect at all.

**Possible Causes**

The visual layer of immersive light sense is positioned below the component's [backgroundColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundcolor), [backgroundBlurStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundblurstyle9), and other attributes. If an opaque background color or background blur style is set simultaneously, these properties will overlay the material layer, blocking the material effect from being visible.

**Solution**

- Set the component's background color to transparent (Color.Transparent) or remove the background color setting.
- Remove background blur styles such as backgroundBlurStyle to prevent the blur effect from covering the material layer.

**Code Example**

```
// Incorrect approach: an opaque background color overlays the material layer, making the material effect invisible
Column() {
  Text('Immersive light sense')
}
.width(328)
.height(56)
.borderRadius(28)
.systemMaterial(new uiMaterial.ImmersiveMaterial({
  style: uiMaterial.ImmersiveStyle.THIN,
}))
.backgroundColor(Color.White)
// Recommended approach: set the background color to transparent to ensure the material effect is visible
Column() {
  Text('Immersive light sense')
}
.width(328)
.height(56)
.borderRadius(28)
.backgroundColor(Color.Transparent)
.systemMaterial(new uiMaterial.ImmersiveMaterial({
  style: uiMaterial.ImmersiveStyle.THIN,
}))
```

#### CustomDialog Does Not Apply the Immersive System Material Effect

**Symptom**

- For custom popups created through openCustomDialog and openCustomDialogWithController, the immersive system material effect does not take effect after the systemMaterial attribute is passed.
- When customStyle of CustomDialog is set to true, the immersive system material effect does not take effect on the popup.

**Possible Causes**

If you create a custom popup using openCustomDialog or openCustomDialogWithController, or set the customStyle attribute of the popup to true, the popup backplate is customized by you, and adapting the immersive system material to this scenario is not currently supported.

**Solution**

Adapting the immersive system material to the custom popup backplate is not supported.

If you have such a requirement, use other similar APIs, such as [openCustomDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-promptaction#opencustomdialog12-1).

**Code Example**

The following code shows how to create a custom popup using the [openCustomDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-promptaction#opencustomdialog12-1) API and apply the immersive system material effect.

```
Button('Click Me')
  .fontSize(30)
  .onClick(() => {
    this.getUIContext()
      .getPromptAction()
      .openCustomDialog({
        builder: () => {
          this.customDialogComponent()
        },
        systemMaterial: new uiMaterial.ImmersiveMaterial({ style: uiMaterial.ImmersiveStyle.ULTRA_THICK })
      })
  })
```

#### Component Border Displays Colors from the Surrounding Background After Setting Immersive System Material

**Symptom**

After setting immersive system material for a component, the component's border area displays colors from the surrounding background image or background color, rather than the expected border effect.

**Possible Causes**

This is a normal optical behavior of immersive system materials. The immersive light sense visual effect has refractive properties that cause surrounding content to refract through the material layer into the component's border area. This refraction effect is an important part of the material's transparency and layering, and is particularly noticeable with thinner material styles such as ULTRA_THIN and THIN.

**Solution**

- Use thicker material styles (such as REGULAR, THICK, or ULTRA_THICK) to reduce material transparency and thereby minimize the refraction effect.
- Add a materialColor overlay to the material layer to reduce the visibility of refraction by blending in a semi‑transparent color.

**Code Example**

```
// Obvious refraction scenario: thin material has high transparency, and the border shows the color of the surrounding background.
Column() {
  Text('ULTRA_THIN')
}
.width(328)
.height(56)
.borderRadius(28)
.backgroundColor(Color.Transparent)
.systemMaterial(new uiMaterial.ImmersiveMaterial({
  style: uiMaterial.ImmersiveStyle.ULTRA_THIN,
}))

// Recommended approach 1: use a thicker material style to reduce material transparency and thus reduce the refraction effect.
Column() {
  Text('THICK')
}
.width(328)
.height(56)
.borderRadius(28)
.backgroundColor(Color.Transparent)
.systemMaterial(new uiMaterial.ImmersiveMaterial({
  style: uiMaterial.ImmersiveStyle.THICK,
}))

// Recommended approach 2: overlay a semi-transparent color through materialColor to reduce the visibility of refraction.
// Note that the color must have transparency; a fully opaque color will block the material effect.
Column() {
  Text('materialColor')
}
.width(328)
.height(56)
.borderRadius(28)
.backgroundColor(Color.Transparent)
.systemMaterial(new uiMaterial.ImmersiveMaterial({
  style: uiMaterial.ImmersiveStyle.ULTRA_THIN,
  materialColor: '#80FFFFFF', // White with 50% transparency.
}))
```

#### Material Effect Disappears After an Opaque Color Is Passed to materialColor

**Symptom**

After passing a color to the [materialColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#immersiveoptions) parameter of an immersive system material, the material effect completely disappears and only a solid‑color background is displayed.

**Possible Causes**

The [materialColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#immersiveoptions) parameter is used to blend an additional solid color layer on top of the material filter [materialFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-filter-effect#materialfilter23). This color needs to have a certain level of transparency. If a fully opaque color (such as Color.Red or '#FFFF0000') is passed, it will obscure the material filter effect.

**Solution**

Pass a color value with transparency to [materialColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#immersiveoptions).

The [materialColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#immersiveoptions) parameter takes effect on devices of all computing power tiers. On high‑ and medium‑tier devices, it blends an additional solid color layer over the material filter; on low‑tier devices, it serves as the [backgroundColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundcolor) attribute.

**Code Example**

```
// Incorrect usage: a solid opaque color blocks the material effect
new uiMaterial.ImmersiveMaterial({
  style: uiMaterial.ImmersiveStyle.THIN,
  materialColor: Color.Red, // Opaque, the material filter effect is completely blocked
})

// Recommended usage: use a color with transparency
new uiMaterial.ImmersiveMaterial({
  style: uiMaterial.ImmersiveStyle.THIN,
  materialColor: '#80FF0000', // Red with 50% transparency
})
```

#### Immersive Light Sense Effect Differs Significantly on Low‑Tier Devices Compared to High‑Tier Devices

**Symptom**

When running the application on low‑tier devices, the visual effect of immersive system materials differs significantly from high‑tier devices, and some material parameter settings do not take effect.

**Possible Causes**

The effect of immersive system material is automatically adapted based on the device's computing power tier. On high and medium computing power devices, it affects the [materialFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-filter-effect#materialfilter23) effect and shadow effect; on low computing power devices, it affects only the background color, border color, border width, and shadow effect. In addition, the material [style](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#immersiveoptions) and automatic color inversion [colorInvert](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#immersiveoptions) parameters take effect only on high and medium computing power devices. Setting these two parameters on low computing power devices does not produce any visual difference.

**Solution**

This is a system-level adaptive behavior. You do not need to write differentiated code for devices of different tiers; immersive light sense automatically ensures smooth operation on devices of all tiers.

#### Text Color Does Not Change After Enabling Automatic Color Inversion

**Symptom**

After enabling the [colorInvert](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#immersiveoptions) automatic color inversion feature for immersive system materials, the color of the text inside the component does not automatically adapt to the background color.

**Possible Causes**

For automatic color inversion to take effect, the following conditions must be met simultaneously:

- The device computing power tier must be high or medium. On low computing power devices, automatic color inversion does not produce a visual difference.
- The material style must be THIN or ULTRA_THIN. It does not take effect under REGULAR, THICK, or ULTRA_THICK styles.
- The system's immersive light sense intensity configuration affects the inversion trigger threshold. The thinner the immersive system material and the stronger the system's immersive light sense setting, the more likely automatic color inversion is triggered.
- Ensure that the material style is THIN or ULTRA_THIN.

**Solution**

1. Ensure that the material style is THIN or ULTRA_THIN.
2. Shadow Effect Does Not Behave as Expected When Both shadow Attribute and Immersive System Material Are Set
3. Increase the system's immersive light sense configuration and observe the effect.

**Code Example**

```
// Incorrect approach: automatic color inversion does not take effect in the REGULAR style, and a hard-coded color value does not trigger automatic color inversion.
Column() {
  Text('Automatic Color Inversion')
    .fontColor(Color.White) // Hard-coded color, which does not participate in automatic color inversion.
}
.width(328)
.height(56)
.borderRadius(28)
.backgroundColor(Color.Transparent)
.systemMaterial(new uiMaterial.ImmersiveMaterial({
  style: uiMaterial.ImmersiveStyle.REGULAR, // Automatic color inversion takes effect only in the THIN or ULTRA_THIN style.
  colorInvert: true,
}))

// Recommended approach: use the THIN material style and set the text color through the resource API.
Column() {
  Text('Automatic Color Inversion')
    // The text color must use a system color resource that supports automatic color inversion; custom resources and hard-coded colors do not take effect.
    .fontColor($r('sys.color.font_primary'))
}
.width(328)
.height(56)
.borderRadius(28)
.backgroundColor(Color.Transparent)
.systemMaterial(new uiMaterial.ImmersiveMaterial({
  style: uiMaterial.ImmersiveStyle.THIN,
  colorInvert: true,
}))
```

#### Shadow Effect Does Not Behave as Expected When Both shadow Attribute and Immersive System Material Are Set

**Symptom**

After setting both the [shadow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadow) universal attribute and immersive system material for a component, the shadow effect displays the immersive system material's built-in shadow style, and the custom shadow parameters do not take effect.

**Possible Causes**

When the [applyShadow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#immersiveoptions) parameter of the immersive system material is **true** (default value), the shadow effect in the material takes effect fixedly and takes precedence over the [shadow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadow) universal attribute. In this case, the custom shadow settings do not take effect. When this parameter is **false**, the [shadow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadow) universal attribute takes effect, and the material's shadow effect does not take effect.

**Solution**

- If you need to use the shadow effect that comes with the immersive system material, you do not need to set the shadow attribute additionally.
- If you need to use a custom shadow universal attribute, set applyShadow to false.

**Code Example**

```
// Disable the material shadow and use a custom shadow.
new uiMaterial.ImmersiveMaterial({
  style: uiMaterial.ImmersiveStyle.REGULAR,
  applyShadow: false,
})
```

#### Component Style Appears Abnormal After Setting the Immersive System Material via the systemMaterial Universal Attribute

**Symptom**

After setting the immersive system material through the universal attribute [systemMaterial](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#systemmaterial), the component's background color, border, and other styles do not display as expected.

**Possible Causes**

When setting the immersive system material through the universal attribute, if [systemMaterial](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#systemmaterial) is placed before other style attributes, the material effect priority may not match expectations.

**Solution**

Set [systemMaterial](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#systemmaterial) after other style attributes (such as background color, border, shadow, etc.). When setting the immersive system material through component options parameters (such as **Toast**'s [ShowToastOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction#showtoastoptions), **Popup**'s [PopupOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-popup#popupoptions), etc.), the order does not need to be considered.

**Code Example**

```
// Recommended: Set other attributes first, then set systemMaterial.
Column() {
  Text('Recommend')
}
.width(328)
.height(56)
.borderRadius(28)
.justifyContent(FlexAlign.Center)
.systemMaterial(new uiMaterial.ImmersiveMaterial({
  style: uiMaterial.ImmersiveStyle.REGULAR,
}))
```

#### Dialog or Toast Components Do Not Display Material Effects by Default

**Symptom**

In [DEFAULT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#materialstate) mode, components such as [Dialog](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-base-dialog-overview) and [Toast](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-toast) do not display the visual effect of immersive system material.

**Possible Causes**

[DEFAULT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uimaterial#materialstate) is the default enabling mode for immersive system materials. In this mode, components such as [Dialog](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-base-dialog-overview), [Toast](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-toast), and [AlphabetIndexer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-alphabet-indexer) will only enable immersive system materials by default when no background color, blur parameters, or shadow parameters are set. If you set attributes such as [backgroundColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundcolor), [backgroundBlurStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundblurstyle9), or [shadow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-image-effect#shadow) for these components, immersive system material will not be enabled by default.

**Solution**

- Remove conflicting property settings (such as backgroundColor, backgroundBlurStyle, and shadow) to allow the material effect to be enabled by default.
- In ENABLE mode, immersive system material styles have higher priority than the component's own background color, blur, shadow, and border styles, and more components enable the immersive system material by default.
- To use the immersive system material while retaining existing properties, actively set it via the systemMaterial attribute.

#### Inconsistency Between the Material Rendering Area and the Component Visibility Area

**Symptom**

After the immersive system material is set for a component, the material rendering area is inconsistent with the component visibility area.

- The visible area of Checkbox is a 40*40 circle, while the material rendering area is a 40*40 rectangle.
- The visible area of the Text component is the text content, while the material rendering area is a 100*40 rectangle.
- The visible area of the Progress component is capsule-shaped, while the material rendering area is a 100*40 rectangle.

**Possible Causes**

The material rendering area is determined by the component layout area, while the component visibility area is the area where content is actually rendered, which may differ from the layout area, causing the two to be inconsistent.

**Solution**

Use the [width](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#width), [height](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#height), and [borderRadius](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#borderradius) APIs to keep the component visibility area consistent with the material rendering area.

The **Text** component does not support applying immersive system materials to text content.

**Code Example**

```
// Example where the material rendering area is inconsistent with the component visibility area
Row() {
  Text('Checkbox component:')
    .fontColor(Color.Black)
  Checkbox()
    .width(40)
    .height(40)
    .borderWidth(1)
    .borderColor(Color.Blue)
    .systemMaterial(new uiMaterial.ImmersiveMaterial({
      style: uiMaterial.ImmersiveStyle.ULTRA_THIN,
      interactive: true
    }))
}
Row() {
  Text('Text component:')
    .fontColor(Color.Black)
  Text("hello")
    .width(100)
    .height(40)
    .systemMaterial(new uiMaterial.ImmersiveMaterial({
      style: uiMaterial.ImmersiveStyle.ULTRA_THIN,
      interactive: true
    }))
}

Row() {
  Text('Progress component:')
    .fontColor(Color.Black)
  Progress({value: 40, type: ProgressType.Capsule})
    .width(100)
    .height(40)
    .systemMaterial(new uiMaterial.ImmersiveMaterial({
      style: uiMaterial.ImmersiveStyle.ULTRA_THIN,
      interactive: true
    }))
}

// Example where the material rendering area is consistent with the component visibility area
Row() {
  Text('Progress component:')
    .fontColor(Color.Black)
  Progress({value: 40, type: ProgressType.Capsule})
    .width(100)
    .height(40)
    .borderRadius(20) // Set the borderRadius attribute to make the material rendering area consistent with the component visibility area.
    .systemMaterial(new uiMaterial.ImmersiveMaterial({
      style: uiMaterial.ImmersiveStyle.ULTRA_THIN,
      interactive: true
    }))
}
```

#### Display Layer Issue of Material Effects

**Symptom**

When both the immersive system material and a background color are set for a component, the material effect is covered. For example, after a background color is set for the TextArea component, it covers the material effect.

**Possible Causes**

The background color of a self-drawn component applies to the content layer, while the material effect applies to the backplate layer. Because the content layer is above the backplate layer, the material effect is covered by the content layer.

**Solution**

It is not recommended to use the immersive system material together with the background color [backgroundColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundcolor) API.

The immersive system material cannot be drawn on the content layer.

**Code Example**

```
// Example of the display layer issue of the material effect
Row() {
  Text('TextArea component:')
    .fontColor(Color.Black)
  TextArea()
    .width(100)
    .height(40)
    .backgroundColor('#cc999999') // It is not recommended to use the immersive system material and the background color API at the same time.
    .systemMaterial(new uiMaterial.ImmersiveMaterial({
      style: uiMaterial.ImmersiveStyle.ULTRA_THIN,
      interactive: true
    }))
}
```
