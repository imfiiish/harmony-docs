---
title: "stateStyles: Applying Polymorphic Styles"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-statestyles
fileName: arkts-statestyles
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Basic Syntax of UI Paradigms > Component Extension"
updated: "2026-12-02 11:52:08"
---
# stateStyles: Applying Polymorphic Styles

Unlike @Styles, which are used to reuse styles only on static pages, stateStyles enables you to set dynamic, state-specific styles. This topic explores the implementation of polymorphic styles through stateStyles.

Polymorphic styles support only universal attributes. If a polymorphic style does not take effect, the attribute may be a private attribute of the component, such as [fontColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button#fontcolor) and the [backgroundColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-background#backgroundcolor) attribute of the [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput) component. In such cases, you can use [attributeModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier) to dynamically set component attributes as a workaround.

#### Overview

**stateStyles** is an attribute method that sets styles based on the internal state of the UI, similar to CSS pseudo-classes but with different syntax. ArkUI provides the following seven states:

- focused
- normal
- pressed
- disabled
- clicked
- selected10+
- hovered: hovered state. **Since:** 26.0.0

Currently, the focused state can be triggered only by pressing the **Tab** or arrow keys on an external keyboard. Triggering through key presses in nested scrollable components is not supported.

#### Use Scenarios

#### Common Scenarios

The following example demonstrates the most basic usage of **stateStyles**. **Button1** is the first component, and **Button2** is the second. When pressed, a button is displayed in the gray color specified for the pressed state. When the **Tab** key is used to navigate focus, **Button1** gains focus and is displayed in the pink color specified for the **focused** state. When **Button2** gains focus, it is displayed in the pink color specified for the **focused** state, while **Button1** loses focus and is displayed in the blue color specified for the **normal** state.

```
@Entry
@Component
struct StateStylesSample {
  build() {
    Column() {
      Button('Button1')
        .stateStyles({
          focused: {
            .backgroundColor('#ffffeef0')
          },
          pressed: {
            .backgroundColor('#ff707070')
          },
          normal: {
            .backgroundColor('#ff2787d9')
          }
        })
        .margin(20)
      Button('Button2')
        .stateStyles({
          focused: {
            .backgroundColor('#ffffeef0')
          },
          pressed: {
            .backgroundColor('#ff707070')
          },
          normal: {
            .backgroundColor('#ff2787d9')
          }
        })
    }.margin('30%')
  }
}
```

**Figure 1** Focused and pressed states

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/43s_S8IQSB2JwgWrc87cGQ/en-us_image_0000002828668579.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130417Z&HW-CC-Expire=31536000000&HW-CC-Sign=2EB61DCC8E791E9566C6B8205992DF6D9A6F1E5EDB3179488191AF3D4C83EAFC)

#### Combined Use of @Styles and stateStyles

The following example uses @Styles to specify different states of stateStyles.

```
@Entry
@Component
struct MyComponent {
  @Styles normalStyle() {
    .backgroundColor(Color.Gray)
  }

  @Styles pressedStyle() {
    .backgroundColor(Color.Red)
  }
  build() {
    Column() {
      Text('Text1')
        .fontSize(50)
        .fontColor(Color.White)
        .stateStyles({
          normal: this.normalStyle,
          pressed: this.pressedStyle,
        })
    }
  }
}
```

**Figure 2** Normal and pressed states

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/XyhjZTwcRYmNJJDSEJYwTA/en-us_image_0000002800268696.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130417Z&HW-CC-Expire=31536000000&HW-CC-Sign=9FD9A50CDC90D06373A69852F9700E75066E38E2817ED0C0599379F62FF9C57B)

#### Using Regular Variables and State Variables in stateStyles

stateStyles can use **this** to bind regular variables and state variables in a component.

```
@Entry
@Component
struct CompWithInlineStateStyles {
  @State focusedColor: Color = 0xD5D5D5;
  normalColor: Color = 0x004AAF;

  build() {
    Column() {
      Button('clickMe')
        .height(100)
        .width(100)
        .stateStyles({
          normal: {
            .backgroundColor(this.normalColor)
          },
          focused: {
            .backgroundColor(this.focusedColor)
          }
        })
        .onClick(() => {
          this.focusedColor = 0x707070;
        })
        .margin('30%')
    }
  }
}
```

By default, the button is displayed in blue in the normal state. When you press the **Tab** key for the first time, the button obtains focus and is displayed in the light gray style specified for **focused**. After a click event occurs and you press the **Tab** key again, the button obtains focus and changes to dark gray.

**Figure 3** Change of the styles in focused state by a click

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/QsUscqPUQtWuEh21YFbGyw/en-us_image_0000002800108758.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130417Z&HW-CC-Expire=31536000000&HW-CC-Sign=833F52540E46BBEEA71D16A51CD71D17E2250D53934E22C7D36913DB82A778BE)
