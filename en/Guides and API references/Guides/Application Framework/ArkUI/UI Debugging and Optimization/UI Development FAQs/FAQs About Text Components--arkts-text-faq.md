---
title: "FAQs About Text Components"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-text-faq
fileName: arkts-text-faq
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Debugging and Optimization > UI Development FAQs"
updated: "2026-12-02 11:51:03"
---
# FAQs About Text Components

This topic addresses common issues related to text components.

#### FAQs About Text Display (Text/Span)

This section describes FAQs about text display using the [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text) and [Span](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-span) components, including text truncation, tag addition, and emoji display.

#### Why Does the Text Component Show Empty Space After the Ellipsis?

**Symptom**

When the **Text** component's width is not explicitly set and the content overflows, significant empty space appears between the ellipsis and the component edge. In addition, the ellipsis position shifts when content updates.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/014AKoY3R1mo5AygbvAHSg/en-us_image_0000002800269486.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=F45ED254BA62C68A7D1E259DC16075A0007C635AD1C0CE52B461832B28A155A0)

**Possible Causes**

Without an explicit width setting, the **Text** component expands to the maximum width allowed by its parent's layout constraints. Different content and word break modes produce varying typesetting results, causing inconsistent ellipsis positions.

**Solution**

Set the [wordBreak](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#wordbreak11) attribute to **WordBreak.BREAK_ALL** to maximize text utilization within the component area.

The sample code is as follows:

```
import { common } from '@kit.AbilityKit';
@Entry
@Component
struct WordBreakExample {
  private context = this.getUIContext().getHostContext() as common.UIAbilityContext;
  private manager = this.context.resourceManager;

  // The value in the 'Text_WordBreak' resource file is 'Mixed Hello World! honorificabilitudinitatibus.'
  @State message: string = this.manager.getStringByNameSync('Text_WordBreak');
  build() {
    NavDestination() {
    Column() {
      Text(this.message)
        .id('HelloWorld')
        .fontSize('25fp')
        .maxLines(1)
        .textOverflow({ overflow: TextOverflow.Ellipsis})
        .onClick(() => {
          this.message = 'Welcome try try try 1235628327434348';
        })
        .border({ width: 1})
        .wordBreak(WordBreak.BREAK_ALL) // Set the word breaking mode.
    }
    .width(300)
    .border({ width: 1, color: Color.Blue})
    .margin({left: 30, top: 50})
    }
    // ...
  }
}
```

#### How Do I Trigger a Custom Menu via selection and Set Its Font Size?

**Question**

**TextResponseType** in the [bindSelectionMenu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#bindselectionmenu11) attribute specifies the response type of the text selection menu. How can I trigger the menu via the [selection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#selection11) attribute and control the menu's font size?

**Solution**

Set **TextResponseType** to **DEFAULT**. Use the **font** attribute of the [Menu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menu) component inside your custom builder to set the desired text size.

```
@Entry
@Component
export struct HowToSetCustomSelectionMenuExample {
  @State selectStart: number = 0;
  @State selectEnd: number = 0;

  build() {
    NavDestination() {
      Column() {
        Column() {
          // Replace $r('app.string.Set_Custom_Selection_Menu_Example_String') with the actual resource file. In this example, the value in the resource file is "TextTextTextText."
          Text($r('app.string.Set_Custom_Selection_Menu_Example_String'))
            .fontSize(14)
            .selection(this.selectStart, this.selectEnd)
            .copyOption(CopyOptions.InApp)
            .bindSelectionMenu(TextSpanType.TEXT, this.CustomMenu, TextResponseType.DEFAULT, {
              onDisappear: () => {
                this.selectStart = -1;
                this.selectEnd = -1;
              },
            })
            .textAlign(TextAlign.Center)
            .borderWidth(1)
            .borderColor(Color.Red)
          Button('Set selection')
            .onClick(() => {
              this.selectStart = 0;
              this.selectEnd = 10;
            })
            .fontSize(14)
            .margin({ top: 20 })
        }
        .width('100%')
        .padding({ top: 300 })
      }
      .height('100%')
    }
  }

  @Builder
  CustomMenu() {
    Column() {
      Menu() {
        // Replace $r('app.string.Menu_Item_String') with the actual resource file. In this example, the value in the resource file is "Item Content."
        MenuItem({ content: $r('app.string.Menu_Item_String') })
        MenuItem({ content: $r('app.string.Menu_Item_String') })
        MenuItem({ content: $r('app.string.Menu_Item_String') })
      }
      .font({ size: 14 })
      .radius($r('sys.float.ohos_id_corner_radius_card'))
      .clip(true)
      .backgroundColor('#F0F0F0')
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/86NLiAsuRPq-hw0b2byh_w/en-us_image_0000002800109550.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=87FE5F8B85B6F0126E019B3C902F9C87292D62A58B13D73212F4D973500EBCF4)

#### How do I Disable the Long Press Gesture on Text?

**Question**

When [CopyOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#copyoptions9) is set, a long press on the text selects the content and triggers the system menu. How can I prevent this default long press behavior?

**Solution**

Attach a custom long press gesture with a duration shorter than the system's 500 ms threshold.

```
@Entry
@Component
export struct HowToDisableTextLongPressExample {
  build() {
    NavDestination() {
      Column() {
        Text('TextTextTextText')
          .copyOption(CopyOptions.InApp)
          .gesture(LongPressGesture({ repeat: false, duration: 400 })
            .onAction(() => {
            }))
          .margin({
            top: 100,
            bottom: 100,
            left: 100,
            right: 100
          })
      }
      .height('100%')
    }
    .backgroundColor('#f1f2f3')
    .title($r('app.string.How_To_Disable_Text_Long_Press'))
  }
}
```

#### Font Weight Fails to Adjust with System Settings After enableVariableFontWeight Is Set to true

**Issues**

When the **Text** component calls the [fontWeight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#fontweight12) API and the input parameter **options** of the [FontSettingOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-text-common#fontsettingoptions12) type is set to **true**, the font weight of the **Text** component does not respond to changes on the **Text & display size** screen under **Settings**.

**Solution**

1. To enable the font weight of the **Text** component to change with the system settings, set **followSystem** in the [configuration tag](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-configuration-file#configuration).
2. Set the font configuration item **options** to determine whether to enable variable weight adjustment.

- When the value of the **enableVariableFontWeight** parameter in **options** is set to **true**, variable weight adjustment is enabled. If the **weight** value is an integer within the [100, 900] range, it is applied as the font weight. In this case, if you adjust the font weight in the settings, the font weight remains the value you set for **weight**, and the font weight does not change.
- When the value of the **enableVariableFontWeight** parameter in **options** is set to **false**, variable weight adjustment is disabled. If the **weight** value is set to a multiple of 100 within the [100, 900] range, it is applied as the font weight. If **weight** is set to a value that is not a multiple of 100, the default value **400** is used. In this case, if you change the font weight in the settings, the font weight will change accordingly. In this case, if you adjust the font weight in the settings, the font weight will change accordingly.

#### FAQs about Text Input (TextInput/TextArea/Search)

This section describes FAQs about text input using the [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput), [TextArea](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textarea), and [Search](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-search) components.

#### TextInput Handle Does Not Disappear When Obscured

**Symptom**

Multiple components are stacked in the **Stack** component, including an input box (**TextInput**). When the **TextInput** component is covered, a handle with small circles occasionally appears on other components.

**Solution**

When the **TextInput** component is selected, and a handle is displayed, the selected area and the handle may not be rendered on the same layer. That is, the selected area and **TextInput** are on the same layer, while the handle is on a higher layer. Therefore, when **TextInput** is covered by other elements, the selected area is also covered, but the handle remains visible.

When **TextInput** is covered, if the focus and selected area are set through [TextInputController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#textinputcontroller8), the preceding issue occurs. The involved APIs for setting the selected area include [selectAll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#selectall11) and [setTextSelection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#settextselection10). You are advised to check the calling time of the following APIs in the code to avoid setting the selected area after **TextInput** is covered.

| Component | API |
| --- | --- |
| Search | [setTextSelection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-search#settextselection12) |
| TextArea | [setTextSelection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textarea#settextselection10) |
| TextInput | [selectAll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#selectall11) |
| TextInput | [setTextSelection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput#settextselection10) |

The following example shows a typical issue where a **TextInput** with the content "Invisible TextInput" is hidden. However, after you click the **Show Handles** button, a handle appears on the image. In this case, you need to ensure that the selected area is not set in the code when the **TextInput** is covered. If it is set, removing the related code logic can solve the problem.

```
@Entry
@Component
export struct CursorPersistsWhenTextInputIsCoveredExample {
  controller: TextInputController = new TextInputController();
  @State message1: string = 'Invisible TextInput'

  build() {
    NavDestination() {
      Column({ space: 50 }) {
        Stack() {
          TextInput({ text: this.message1, controller: this.controller })
            .copyOption(CopyOptions.LocalDevice)
            .backgroundColor(Color.Green)
            .width(200)
            .id('textInput_1')

          // Replace $r('app.media.foreground') with the image resource file you use.
          Image($r('app.media.foreground'))
            .width(200)
            .height(200)
            .backgroundColor('rgb(213,213,213)')
        }

        Button('Show Handles')
          .onClick(() => {
            this.getUIContext().getFocusController().requestFocus('textInput_1')
            this.controller.setTextSelection(0, 5, { menuPolicy: MenuPolicy.HIDE })
          })
      }
      .padding('10%')
      .alignItems(HorizontalAlign.Center)
      .height('100%')
      .width('90%')
    }
    .backgroundColor('#f1f2f3')
    .title($r('app.string.Cursor_Persists_When_TextInput_Is_Covered'))
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/gBtlyPJ0ShGX_hC0N5YJlw/en-us_image_0000002828549443.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=7734CE932306735EE04F09AAC2FC7163A7D1CEEAD2EBAC95050FA980EEBE52EE)
