---
title: "Rich Text Editing (RichEditor)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-components-richeditor
fileName: arkts-common-components-richeditor
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Using Text"
updated: "2026-12-02 11:50:52"
---
# Rich Text Editing (RichEditor)

**RichEditor** is a component that supports rich media content and interactive text editing. It is typically used to respond to user input operations on mixed text and image content, such as a comment section that accepts rich media input. For detailed usage, refer to the API documentation of the [RichEditor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor) component.

If you only need to display images and text without editing, the [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text) component is recommended.

If you need to display a large amount of HTML content, the [RichText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richtext) component is recommended.

#### Component Composition

The following figure illustrates the component's elements.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/rHD5L_QlTlKiseTUlvyGFA/en-us_image_0000002800109140.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D6EA0A1AFF073EB9E57052565EC6ABAE8049A3F38E5B5E03B3DBB80E9F050EC)

The component's elements are described as follows.

| Element | Description |
| --- | --- |
| Content area | Area where content is displayed. |
| Caret | Indicates the current insertion position. |
| Handles | Left and right handles that can be dragged separately to adjust the text selection range. |
| Menu | Appears after content is selected, containing operation buttons such as copy and paste. |

#### Creating a RichEditor Component

You can create a **RichEditor** component either from a styled string or from spans. For details, see [Creating a RichEditor Component from a Styled String](#creating-a-richeditor-component-from-a-styled-string) or [Creating a RichEditor Component from Spans](#creating-a-richeditor-component-from-spans).

#### Creating a RichEditor Component from a Styled String

Use the RichEditor(options: [RichEditorStyledStringOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#richeditorstyledstringoptions12)) API to create a **RichEditor** component that manages content through styled strings ([StyledString/MutableStyledString](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-styled-string)). This approach allows you to manage data by holding styled string objects on the application side, modify the content and style of those objects, and then pass the updated objects to the component to refresh the rich text content.

Compared with using controller APIs for content style updates, this approach offers greater flexibility and convenience. In addition, styled string objects can be assigned to various text components that support styled strings, enabling quick content migration.

```
@Entry
@Component
struct CreateRichEditor {
  // ...
  fontStyle: TextStyle = new TextStyle({
    fontColor: Color.Pink
  })
  // Define a text style object.
  mutableStyledString: MutableStyledString =
    // Replace $r('app.string.CreateRichEditor_Text_1') with the actual resource file. In this example, the value in the resource file is "Create a RichEditor component using a styled string."
    new MutableStyledString(this.getUIContext().getHostContext()!.resourceManager.getStringSync($r('app.string.CreateRichEditor_Text_1').id),
    [{
      start: 0,
      length: 5,
      styledKey: StyledStringKey.FONT,
      styledValue: this.fontStyle
    }])
  // Create a styled string.

  controller: RichEditorStyledStringController = new RichEditorStyledStringController();
  options: RichEditorStyledStringOptions = { controller: this.controller };
  build() {
    NavDestination() {
      Column({ space: 12 }) {
        Column({ space: 3 }) {
          // ...
          RichEditor(this.options)
            .onReady(() => {
              this.controller.setStyledString(this.mutableStyledString);
            })
        }
        // ...
      }
      .width('100%')
      .height('100%')
      .padding({ left: 12, right: 12 })
    }
    .backgroundColor('#f1f2f3')
    // Replace $r('app.string.Create_RichEditor_Component_title') with the actual resource file. In this example, the value in the resource file is "Create a RichEditor component."
    .title($r('app.string.Create_RichEditor_Component_title'))
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/wiSGCjhIQiusf8LTKYot5A/en-us_image_0000002828549035.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=76BBE1A8727C4539C77C8A0ACA6D71A02587892BA39BF95F5714646CEDBFFD58)

#### Creating a RichEditor Component from Spans

Use the RichEditor(value: [RichEditorOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#richeditoroptions)) API to create a **RichEditor** component that manages content via spans. This component is typically used in complex content scenarios. You can use the APIs provided by **RichEditorController** to manage content and styles.

```
@Entry
@Component
struct CreateRichEditor {
  controllerNoStyledString: RichEditorController = new RichEditorController();
  optionsNoStyledString: RichEditorOptions = { controller: this.controllerNoStyledString };
  // ...
  build() {
    NavDestination() {
      Column({ space: 12 }) {
        // ...
        Column({ space: 3 }) {
          // ...
          RichEditor(this.optionsNoStyledString)
            .onReady(() => {
              this.controllerNoStyledString.addTextSpan(
                /**
                 * Replace $r('app.string.CreateRichEditor_Text_2') with the actual resource file.
                 * In this example, the value in the resource file is "Create a RichEditor component without using a styled string."
                 */
                $r('app.string.CreateRichEditor_Text_2'), {
                style: {
                  fontColor: Color.Black,
                  fontSize: 15
                }
              })
            })
        }
        // ...
      }
      .width('100%')
      .height('100%')
      .padding({ left: 12, right: 12 })
    }
    .backgroundColor('#f1f2f3')
    // Replace $r('app.string.Create_RichEditor_Component_title') with the actual resource file. In this example, the value in the resource file is "Create a RichEditor component."
    .title($r('app.string.Create_RichEditor_Component_title'))
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/GLyGWqYZR0CyHHoXRETiPw/en-us_image_0000002828668963.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB5BE405149B74118439590C4836C44239CD2129B2C04E53E49520035FB192D2)

#### Adding Content

The **RichEditor** component supports adding content in different forms through various APIs.

#### Adding a Text Span

In addition to directly entering content into the component, you can add a text span using the [addTextSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#addtextspan) API.

This API enables diverse text styling, such as creating mixed-style text.

If the component is focused and the cursor is blinking, adding text via **addTextSpan** updates the cursor position, and the cursor blinks to the right of the newly added text.

```
controller: RichEditorController = new RichEditorController();
options: RichEditorOptions = { controller: this.controller };

build() {
  // ...
    Column({ space: 3 }) {
      RichEditor(this.options)
        .onReady(() => {
          // Replace $r('app.string.AddTextContent_Text_1') with the actual resource file. In this example, the value of the resource file is "Click the button to add text here."
          this.controller.addTextSpan($r('app.string.AddTextContent_Text_1'), {
            style: {
              fontColor: Color.Black,
              fontSize: 15
            }
          })
        })
        .border({ width: 1, color: Color.Gray })
        .constraintSize({
          maxHeight: 100
        })
        .width(300)
        .margin(10)
      Row() {
        // Replace $r('app.string.AddTextContent_Button_1') with the actual resource file. In this example, the value of the resource file is "addTextSpan".
        Button($r('app.string.AddTextContent_Button_1'), {
          buttonStyle: ButtonStyleMode.NORMAL
        })
        .height(30)
        .fontSize(13)
        .onClick(() => {
          // Replace $r('app.string.AddTextContent_Text_2') with the actual resource file. In this example, the value of the resource file is "Add a new paragraph of text."
          this.controller.addTextSpan($r('app.string.AddTextContent_Text_2'))
        })
      }.justifyContent(FlexAlign.Center).width('100%')
    }
  // ...
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/Fu7YGiJJRQ-U4Hk9zTZnng/en-us_image_0000002800269080.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=44B1D60B8BAA2CC6AE1A088F2107ACDA4D080D7EF22A2221FABE47CFB45BEDDB)

#### Adding an Image Span

Use the [addImageSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#addimagespan) API to add an image span.

This API is useful in enriching and visualizing content. For example, you can use it to add images to news or data visualization graphics to documents.

If the component is focused and the cursor is blinking, adding image content via **addImageSpan** updates the cursor position, and the cursor blinks to the right of the newly added image.

```
controller: RichEditorController = new RichEditorController();
options: RichEditorOptions = { controller: this.controller };
build() {
  // ...
    Column({ space: 12 }) {
      RichEditor(this.options)
        .onReady(() => {
          // Replace $r('app.string.AddImageContent_Text_1') with the actual resource file. In this example, the value of the resource file is "Click the button to add an image here."
          this.controller.addTextSpan($r('app.string.AddImageContent_Text_1'), {
            style: {
              fontColor: Color.Black,
              fontSize: 15
            }
          })
        })
        .width(300)
        .height(100)
      Row() {
        // Replace $r('app.string.AddImageContent_Button_1') with the actual resource file. In this example, the value of the resource file is "addImageSpan".
        Button($r('app.string.AddImageContent_Button_1'), {
          buttonStyle: ButtonStyleMode.NORMAL
        })
          .height(30)
          .fontSize(13)
          .onClick(() => {
            // Replace $r('app.media.xxx') with the actual resource file.
            this.controller.addImageSpan($r('app.media.startIcon'), {
              imageStyle: {
                size: ['57px', '57px']
              }
            })
          })
      }.justifyContent(FlexAlign.Center).width('100%')
    }
  // ...
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/E4mnc7bGQyqVWk73eaWGPw/en-us_image_0000002800109142.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=CF0C16F3A6D343BB2913E679081D975CA23B4B45F6EBE19BC8C94529D6C753F3)

#### Adding @Builder Decorated Content

Use [addBuilderSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#addbuilderspan11) to add the content decorated by the @Builder decorator.

This approach applies when you need to integrate custom complex components, such as custom charts.

With this API, you can specify the addition position using [RichEditorBuilderSpanOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#richeditorbuilderspanoptions11). If no position is specified or an invalid value is provided, the builder content is appended to the end.

```
controller: RichEditorController = new RichEditorController();
options: RichEditorOptions = { controller: this.controller };
private myBuilder: CustomBuilder = undefined;

@Builder
TextBuilder() {
  Row() {
    Image($r('app.media.startIcon')).width(50).height(50).margin(16)
    Column() {
      // Replace $r('app.string.AddBuilderDecoratorContent_Text_1') with the actual resource file. In this example, the value in the resource file is "Text.txt."
      Text($r('app.string.AddBuilderDecoratorContent_Text_1')).fontWeight(FontWeight.Bold).fontSize(16)
      // Replace $r('app.string.AddBuilderDecoratorContent_Text_2') with the actual resource file. In this example, the value in the resource file is "123.45 KB."
      Text($r('app.string.AddBuilderDecoratorContent_Text_2')).fontColor('#8a8a8a').fontSize(12)
    }.alignItems(HorizontalAlign.Start)
  }.backgroundColor('#f4f4f4')
  .borderRadius('20')
  .width(220)
}
build() {
  // ...
    Column({ space: 12 }) {
      RichEditor(this.options)
        .onReady(() => {
          this.controller.addTextSpan(
            /*
             * Replace $r('app.string.AddBuilderDecoratorContent_Text_3') with the actual resource file.
             * In this example, the value in the resource file is "Click the button to add builderspan here."
             */
            $r('app.string.AddBuilderDecoratorContent_Text_3'), {
            style: {
              fontColor: Color.Black,
              fontSize: 15
            }
          })
        })
      Row() {
        /*
         * Replace $r('app.string.AddBuilderDecoratorContent_Button_1') with the actual resource file.
         * In this example, the value in the resource file is "addBuilderSpan."
         */
        Button($r('app.string.AddBuilderDecoratorContent_Button_1'), {
          buttonStyle: ButtonStyleMode.NORMAL
        })
          .height(30)
          .fontSize(13)
          .onClick(() => {
            this.myBuilder = () => {
              this.TextBuilder()
            }
            this.controller.addBuilderSpan(this.myBuilder)
          })
      }.justifyContent(FlexAlign.Center).width('100%')
    }
  // ...
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/FYys1sgASNysbLfGh_0gZA/en-us_image_0000002828549037.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=198BBC193FCC77183565C7926EC8F1DCC1ED084EB3D2577857208482202C98EB)

#### Adding a Symbol Span

Use the [addSymbolSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#addsymbolspan11) API to add symbol content. This API enables addition of Symbol vector icons, such as inserting icons, signs, and other visual symbolic elements into text.

When a symbol is added while the component is focused and the cursor is blinking, the cursor moves to the right of the newly inserted symbol.

Currently, gestures, copying, and dragging are not supported for the symbol content.

```
controller: RichEditorController = new RichEditorController();
options: RichEditorOptions = { controller: this.controller };

build() {
  // ...
    Column({ space: 12 }) {
      RichEditor(this.options)
        .onReady(() => {
          // Replace $r('app.string.AddSymbolSpanContent_Text_1') with the actual resource file. In this example, the value of the resource file is "Tap the button to add a symbol here".
          this.controller.addTextSpan($r('app.string.AddSymbolSpanContent_Text_1'), {
            style: {
              fontColor: Color.Black,
              fontSize: 15
            }
          })
        })
        .width(300)
        .height(100)
      Row() {
        // Replace $r('app.string.AddSymbolSpanContent_Button_1') with the actual resource file. In this example, the value of the resource file is "addSymbolSpan".
        Button($r('app.string.AddSymbolSpanContent_Button_1'), {
          buttonStyle: ButtonStyleMode.NORMAL
        })
          .height(30)
          .fontSize(13)
          .onClick(() => {
            // Replace $r('sys.symbol.basketball_fill') with the resource file you need.
            this.controller.addSymbolSpan($r('sys.symbol.basketball_fill'), {
              style: {
                fontSize: 30
              }
            })
          })
      }.justifyContent(FlexAlign.Center).width('100%')
    }
  // ...
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/5_l8ZVzLSpGjU2CK22po-A/en-us_image_0000002828668965.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=14787C8D344F12949619823F6F3DA5B5BB3E477C429F833C4EA3E84A5E5C7AE6)

#### Managing Content

The **RichEditor** component provides APIs for content management, for example, [obtaining image and text information within the component](#obtaining-the-image-and-text-information), [setting placeholder text when no input is present](#setting-placeholder-text), or [limiting the maximum character](#setting-the-maximum-length).

#### Obtaining the Image and Text Information

Use the [getSpans](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#getspans) API to obtain information about all images and text in the component, including content, ID, style, and position. After obtaining the position information, you can update the style of the content in the specified range.

This API is useful for obtaining and checking existing content styles, such as in template use cases, and for content parsing and processing, such as in text analysis applications.

```
@Entry
@Component
struct GetGraphicInfoInComponent {
  controller: RichEditorController = new RichEditorController();
  options: RichEditorOptions = { controller: this.controller };
  infoShowController: RichEditorController = new RichEditorController();
  infoShowOptions: RichEditorOptions = { controller: this.infoShowController };
  // Create two rich text components.
  build() {
    // ...
      Column({ space: 3 }) {
        RichEditor(this.options)
          .onReady(() => {
            this.controller.addTextSpan(
              // Replace $r('app.string.GetGraphicInfoInComponent_Text_1') with the actual resource file. In this example, the value of this resource file is "Click the button to obtain the span information here."
              $r('app.string.GetGraphicInfoInComponent_Text_1'), {
              style: {
                fontColor: Color.Black,
                fontSize: 15
              }
            })
          })
          .width(300)
          .height(50)
        // Replace $r('app.string.GetGraphicInfoInComponent_Text_1') with the actual resource file. In this example, the value of this resource file is "Click the button to obtain the span information here."
        Text($r('app.string.GetGraphicInfoInComponent_Text_1')).fontSize(10).fontColor(Color.Gray).width(300);
        RichEditor(this.infoShowOptions)
          .width(300)
          .height(50)
        Row() {
          // Replace $r('app.string.GetGraphicInfoInComponent_Button_1') with the actual resource file. In this example, the value in the resource file is "getSpans."
          Button($r('app.string.GetGraphicInfoInComponent_Button_1'), {
            buttonStyle: ButtonStyleMode.NORMAL
          })
            .height(30)
            .fontSize(13)
            .onClick(() => {
              this.infoShowController.addTextSpan(JSON.stringify(this.controller.getSpans()), {
                style: {
                  fontColor: Color.Gray,
                  fontSize: 10
                }
              })
            })
        }.justifyContent(FlexAlign.Center).width('100%')
      }
      // ...
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/TqjPneWrTBGUOfDNEZjJYA/en-us_image_0000002800269082.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=6752EBA4BB6694E2343BFB2F4A81BF8BBB2A06C84D111E8FF46A99788A0BFFF5)

#### Setting Placeholder Text

You can set the placeholder text, which is displayed when there is no input, using the [placeholder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#placeholder12) API.

Placeholder text provides useful guidance, helping users navigate the application UI, especially in scenarios requiring specific input, such as login screens. For example, in a text editing box, placeholder text can specify input requirements, such as "Enter up to 100 characters."

```
controller: RichEditorController = new RichEditorController();
options: RichEditorOptions = { controller: this.controller };

build() {
  Column() {
    // ...
    RichEditor(this.options)
      // Replace $r('app.string.SetAttributes_Text_6') with the actual resource file. In this example, the value of the resource file is "This is the placeholder text..."
      .placeholder(resource.resourceToString($r('app.string.SetAttributes_Text_6')), {
        fontColor: Color.Gray,
        font: {
          size: 15,
          weight: FontWeight.Normal,
          family: 'HarmonyOS Sans',
          style: FontStyle.Normal
        }
      })
      .width(300)
      .height(50)
    // ...
  }.alignItems(HorizontalAlign.Start)
  .backgroundColor('#fff')
  .borderRadius(12)
  .padding(12)
  .width('100%')
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/vlDt35U0T2ipf43-C9XtJA/en-us_image_0000002800109144.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=95CCFFC9D5700F16397C62581DAA2E6202F75F8D92AE41E5AF992EDB1D53C070)

#### Setting the Maximum Length

You can set the maximum number of characters allowed in the **RichEditor** component using [maxLength](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#maxlength18).

```
controller: RichEditorController = new RichEditorController();
options: RichEditorOptions = { controller: this.controller };

build() {
  Column() {
    // ...
    RichEditor(this.options)
      // Replace $r('app.string.SetAttributes_Text_8') with the actual resource file. In this example, the value of the resource file is "The component has a maximum character count of 7".
      .placeholder(resource.resourceToString($r('app.string.SetAttributes_Text_8')))
      .maxLength(7)
    // ...
  }.alignItems(HorizontalAlign.Start)
  .backgroundColor('#fff')
  .borderRadius(12)
  .padding(12)
  .width('100%')
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/02/v3/AkxEcL6eT5OpwZIgQpLlvg/en-us_image_0000002828549039.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=374C7A02596B69D8926D7D1847790D1BF5FAF5E92BFB181DB1029BFCD9C54FC0)

#### Adding Event Callbacks

You can register callbacks to listen for component events.

#### Adding Callbacks for Before and After Text and Image Changes

Use the [onWillChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#onwillchange12) API to add a callback invoked before text or image changes. This callback is applicable to real-time data verification and notification. For example, it can be used to enable features such as detecting sensitive words and displaying an alert dialog box immediately, as well as real-time character count statistics and limitation.

Use the [onDidChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#ondidchange12) API to add a callback invoked after text or image changes. This callback applies to content saving and synchronization. For example, it can be used to automatically save the latest content to the local host or synchronizing it to the server. The callback can also be used to update and re-render content status. For example, in a to‑do list application, after a user edits a task description in rich‑text format, the callback can update the display style of that task in the list.

Note: The **RichEditor** component constructed with [RichEditorStyledStringOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#richeditorstyledstringoptions12) does not support these two types of callbacks.

```
controller: RichEditorController = new RichEditorController();
options: RichEditorOptions = { controller: this.controller };

infoShowController: RichEditorController = new RichEditorController();
infoShowOptions: RichEditorOptions = { controller: this.infoShowController };

build() {
  Column() {
    // ...
    Column({ space: 3 }) {
      RichEditor(this.options)
        .onReady(() => {
          // Replace $r('app.string.AddEvent_Text_5') with the actual resource file. In this example, the value of the resource file is "Before the text and image in the component change, the callback is triggered.\nAfter the text and image change, the callback is triggered."
          this.controller.addTextSpan(resource.resourceToString($r('app.string.AddEvent_Text_5')), {
            style: {
              fontColor: Color.Black,
              fontSize: 15
            }
          })
        })
        .onWillChange((value: RichEditorChangeValue) => {
          // Replace $r('app.string.AddEvent_Text_6') with the actual resource file. In this example, the value of the resource file is "Before the text and image in the component change, the callback is triggered: \"
          this.infoShowController.addTextSpan(resource.resourceToString($r('app.string.AddEvent_Text_6')) +
          JSON.stringify(value), {
            style: {
              fontColor: Color.Gray,
              fontSize: 10
            }
          })
          return true;
        })
        .onDidChange((rangeBefore: TextRange, rangeAfter: TextRange) => {
          // Replace $r('app.string.AddEvent_Text_7') with the actual resource file. In this example, the value of the resource file is "\nAfter the text and image change, the callback is triggered:\n rangeBefore"
          this.infoShowController.addTextSpan(resource.resourceToString($r('app.string.AddEvent_Text_7')) +
          JSON.stringify(rangeBefore) + '\nrangeAfter: ' + JSON.stringify(rangeAfter), {
            style: {
              fontColor: Color.Gray,
              fontSize: 10
            }
          })
        })
        .width(300)
        .height(50);
      // Replace $r('app.string.AddEvent_Text_4') with the actual resource file. In this example, the value of the resource file is "View the callback content:"
      Text(resource.resourceToString($r('app.string.AddEvent_Text_4'))).fontSize(10).fontColor(Color.Gray).width(300);
      RichEditor(this.infoShowOptions)
        .width(300)
        .height(70);
    }
    // ...
  }.alignItems(HorizontalAlign.Start)
  .backgroundColor('#fff')
  .borderRadius(12)
  .padding(12)
  .width('100%')
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/FUu8N8n2SbGrmM21F016zw/en-us_image_0000002828668967.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E307F5A0E03479E74D22DE7375070CC89F78E564F31A51EA6DA8CD59D36581C)

#### Adding Callbacks Triggered Before and After Content Input in the Input Method

Callbacks can be triggered before and after input method content is added.

To facilitate intelligent input assistance, use [aboutToIMEInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#abouttoimeinput) to trigger a callback before adding input content, and [onDidIMEInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#ondidimeinput12) to trigger a callback after the input is complete.

These two callbacks are useful for handling service logic during text display, for example, providing word suggestions or predictive text before display and performing auto‑correction or format conversion after input completes. The callbacks are triggered in this order: **aboutToIMEInput** -> **onDidIMEInput**.

Components constructed with [RichEditorStyledStringOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#richeditorstyledstringoptions12) do not support these two callbacks.

```
controller: RichEditorController = new RichEditorController();
options: RichEditorOptions = { controller: this.controller };

infoShowController: RichEditorController = new RichEditorController();
infoShowOptions: RichEditorOptions = { controller: this.infoShowController };

build() {
  Column() {
    // ...
    Column({ space: 3 }) {
      // Replace $r('app.string.xxx') with the resource file required by the developer.
      RichEditor(this.options)
        .onReady(() => {
          this.controller.addTextSpan(resource.resourceToString($r('app.string.AddEvent_Text_8')), {
            style: {
              fontColor: Color.Black,
              fontSize: 15
            }
          })
        })
        .aboutToIMEInput((value: RichEditorInsertValue) => {
          this.infoShowController.addTextSpan(resource.resourceToString($r('app.string.AddEvent_Text_9')) +
          JSON.stringify(value), {
            style: {
              fontColor: Color.Gray,
              fontSize: 10
            }
          })
          return true;
        })
        .onDidIMEInput((value: TextRange) => {
          this.infoShowController.addTextSpan(resource.resourceToString($r('app.string.AddEvent_Text_10')) +
          JSON.stringify(value), {
            style: {
              fontColor: Color.Gray,
              fontSize: 10
            }
          })
        })
        .width(300)
        .height(50)
      Text(resource.resourceToString($r('app.string.AddEvent_Text_4'))).fontSize(10).fontColor(Color.Gray).width(300)
      RichEditor(this.infoShowOptions)
        .width(300)
        .height(70)

    }
    // ...
  }
  .alignItems(HorizontalAlign.Start)
  .backgroundColor('#fff')
  .borderRadius(12)
  .padding(12)
  .width('100%')
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/d_RXy_slQsKFO1v5NDjuiA/en-us_image_0000002800269084.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=116395CC35445C9201E5B9ACCAA29ED0E1D07A708CA503FA4AD322825AE9290C)

#### Adding a Callback Triggered Before Paste Completion

The [onPaste](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#onpaste11) callback is used to add custom processing before pasting completes.

This is useful for content format handling, such as converting HTML-tagged text to a format supported by the **RichEditor** component and removing unnecessary tags or retaining only plain text content.

You can use this API to override the default paste behavior, which is limited to plain text, so that both images and text can be pasted.

```
import { pasteboard } from '@kit.BasicServicesKit';
// ...
@Component
struct on_cut_copy_paste {
  controller: RichEditorController = new RichEditorController();
  options: RichEditorOptions = { controller: this.controller };
  infoShowController: RichEditorController = new RichEditorController();
  infoShowOptions: RichEditorOptions = { controller: this.infoShowController };

  PopDataFromPasteboard() {
    let selection = this.controller.getSelection();
    let start = selection.selection[0];
    let end = selection.selection[1];
    if (start == end) {
      start = this.controller.getCaretOffset();
      end = this.controller.getCaretOffset();
    }
    let moveOffset = 0;
    let sysBoard = pasteboard.getSystemPasteboard();
    sysBoard.getData((err, data) => {
      if (err) {
        return;
      }
      if (start != end) {
        this.controller.deleteSpans({ start: start, end: end });
      }
      let count = data.getRecordCount();
      for (let i = 0; i < count; i++) {
        const element = data.getRecord(i);
        if (element && element.plainText && element.mimeType === pasteboard.MIMETYPE_TEXT_PLAIN) {
          this.controller.addTextSpan(element.plainText,
            {
              style: { fontSize: 26, fontColor: Color.Red },
              offset: start + moveOffset
            }
          )
          moveOffset += element.plainText.length;
        }
      }
      this.controller.setCaretOffset(start + moveOffset);
    });
  }

  build() {
    Column() {
      // ...
      Column({ space: 3 }) {
        RichEditor(this.options)
          .onReady(() => {
            // Replace $r('app.string.AddEvent_Text_11') with the actual resource file. In this example, the value of the resource file is "Copying and pasting the text here triggers the corresponding callback."
            this.controller.addTextSpan(resource.resourceToString($r('app.string.AddEvent_Text_11')),
              { style: { fontColor: Color.Black, fontSize: 15 } })
          })
          .onPaste((event) => {
            // Replace $r('app.string.AddEvent_Text_12') with the actual resource file. In this example, the value of the resource file is "Triggers the onPaste callback\n"
            this.infoShowController.addTextSpan(resource.resourceToString($r('app.string.AddEvent_Text_12')),
              { style: { fontColor: Color.Gray, fontSize: 10 } })
            if (event != undefined && event.preventDefault) {
              event.preventDefault();
            }
            this.PopDataFromPasteboard()
          })
          .width(300)
          .height(50);
        // Replace $r('app.string.AddEvent_Text_4') with the actual resource file. In this example, the value of the resource file is "View the callback content:"
        Text(resource.resourceToString($r('app.string.AddEvent_Text_4'))).fontSize(10).fontColor(Color.Gray).width(300);
        RichEditor(this.infoShowOptions)
          .width(300)
          .height(70);
      }.width('100%').alignItems(HorizontalAlign.Start);
      // ...
    }.alignItems(HorizontalAlign.Start)
    .backgroundColor('#fff')
    .borderRadius(12)
    .padding(12)
    .width('100%')
  }
}
```

#### Adding a Callback Triggered Before Cut Completion

The [onCut](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#oncut12) callback is used to add custom processing before a cut operation completes.

This callback is useful for data processing and storage. For example, when a user cuts content from the **RichEditor** component, the callback can temporarily store the cut content to ensure it can be accurately restored during a subsequent paste.

You can use this API to override the default cut behavior, which is limited to plain text, so that both images and text can be cut.

```
controller: RichEditorController = new RichEditorController();
options: RichEditorOptions = { controller: this.controller };

infoShowController: RichEditorController = new RichEditorController();
infoShowOptions: RichEditorOptions = { controller: this.infoShowController };

build() {
  Column() {
    // ...
    Column({ space: 3 }) {
      RichEditor(this.options)
        .onReady(() => {
          // Replace $r('app.string.AddEvent_Text_13') with the actual resource file. In this example, the value of the resource file is "Copying and pasting the text here triggers the corresponding callback."
          this.controller.addTextSpan(resource.resourceToString($r('app.string.AddEvent_Text_13')), {
            style: {
              fontColor: Color.Black,
              fontSize: 15
            }
          })
        })
        .onCut(() => {
          // Replace $r('app.string.AddEvent_Text_14') with the actual resource file. In this example, the value of the resource file is "Triggers the onCut callback\n"
          this.infoShowController.addTextSpan(resource.resourceToString($r('app.string.AddEvent_Text_14')), {
            style: {
              fontColor: Color.Gray,
              fontSize: 10
            }
          })
        })
        .width(300)
        .height(70)
      RichEditor(this.infoShowOptions)
        .width(300)
        .height(70)
    }
    // ...
  }.alignItems(HorizontalAlign.Start)
  .backgroundColor('#fff')
  .borderRadius(12)
  .padding(12)
  .width('100%')
}
```

#### Adding a Callback Triggered Before Copy Completion

Use the [onCopy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#oncopy12) callback to add processing logic before copying.

This callback applies to content backup and sharing. For example, the following operations can be performed in the callback: saving the copied content and its format information to a local backup folder, or automatically generating copywriting that includes the copied content and a product purchase link for users to paste and share.

The component's default copy behavior is limited to plain text and cannot handle images. You can use this callback to implement a custom copy feature that supports both images and text, replacing the component's default behavior.

```
controller: RichEditorController = new RichEditorController();
options: RichEditorOptions = { controller: this.controller };

infoShowController: RichEditorController = new RichEditorController();
infoShowOptions: RichEditorOptions = { controller: this.infoShowController };

build() {
  Column() {
    // ...
    Column({ space: 3 }) {
      RichEditor(this.options)
        .onReady(() => {
          // Replace $r('app.string.AddEvent_Text_15') with the actual resource file. In this example, the value of the resource file is "Copying and pasting the text here triggers the corresponding callback."
          this.controller.addTextSpan(resource.resourceToString($r('app.string.AddEvent_Text_15')), {
            style: {
              fontColor: Color.Black,
              fontSize: 15
            }
          })
        })
        .onCopy(() => {
          // Replace $r('app.string.AddEvent_Text_16') with the actual resource file. In this example, the value of the resource file is "Triggers the onCopy callback\n"
          this.infoShowController.addTextSpan(resource.resourceToString($r('app.string.AddEvent_Text_16')), {
            style: {
              fontColor: Color.Gray,
              fontSize: 10
            }
          })
        })
        .width(300)
        .height(50)
      RichEditor(this.infoShowOptions)
        .width(300)
        .height(70)
    }
    // ...
  }.alignItems(HorizontalAlign.Start)
  .backgroundColor('#fff')
  .borderRadius(12)
  .padding(12)
  .width('100%')
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/zqvvEQWvSxeeP1OZCt9xVA/en-us_image_0000002800109146.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=D527446876345DD2B87AA3489336F224720012C5D0C88FEB646819CFB1736DF9)

For details about all available events, see [RichEditor Events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#events).

#### Implementing Component Interaction

You can configure interaction element attributes through APIs to respond to changes in those elements.

#### Setting the Caret and Selection Handle Colors

You can set the caret and selection handle colors in the text box using the [caretColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#caretcolor12) API.

This feature allows for a more distinct visual representation of the caret and text selection, which can significantly aid users in navigating through complex UI that incorporate various input fields. It also improves user experience by allowing the caret color to match the overall style of the application page.

```
controller: RichEditorController = new RichEditorController();
options: RichEditorOptions = { controller: this.controller };

build() {
  Column() {
    // ...
    RichEditor(this.options)
      .onReady(() => {
        // Replace $r('app.string.SetAttributes_Text_5') with the actual resource file. In this example, the value of the resource file is "The component has set the cursor handle color."
        this.controller.addTextSpan(resource.resourceToString($r('app.string.SetAttributes_Text_5')), {
          style: {
            fontColor: Color.Black,
            fontSize: 15
          }
        })
      })
      .caretColor(Color.Orange)
      .width(300)
      .height(300)
    // ...
  }.alignItems(HorizontalAlign.Start)
  .backgroundColor('#fff')
  .borderRadius(12)
  .padding(12)
  .width('100%')
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/G71X2DnaTXSQP7N-l2kzSw/en-us_image_0000002828549041.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=B1F759BF656463B483BBEF48FCA9F3529844BDD4504D7BAA7549002F9836479E)

#### Adding a Callback for Caret Position and Selection Changes

The [onSelectionChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#onselectionchange12) callback is triggered whenever the caret position or text selection range changes in the component's content area during editing.

This callback enables real‑time listening of selection changes. Typical use cases include: updating toolbar state dynamically (for example, reflecting the font and paragraph formatting of the currently selected text), measuring length of the selected content, and generating a summary of the selected content. By responding immediately to selection changes and dynamically linking interactive elements, this callback enhances the feedback experience and functional flexibility of rich text editing.

```
controller: RichEditorController = new RichEditorController();
options: RichEditorOptions = { controller: this.controller };

infoShowController: RichEditorController = new RichEditorController();
infoShowOptions: RichEditorOptions = { controller: this.infoShowController };

build() {
  Column() {
    // ...
    Column({ space: 3 }) {
      // Replace $r('app.string.xxx') with the actual resource file.
      RichEditor(this.options)
        .onReady(() => {
          this.controller.addTextSpan(resource.resourceToString($r('app.string.AddEvent_Text_2')), {
            style: {
              fontColor: Color.Black,
              fontSize: 15
            }
          })
        })
        .onSelectionChange((value: RichEditorRange) => {
          this.infoShowController.addTextSpan('\n' + resource.resourceToString($r('app.string.AddEvent_Text_3')) +
          value.start + ',' + value.end + ')', {
            style: {
              fontColor: Color.Gray,
              fontSize: 10
            }
          })
        })
        .width(300)
        .height(50)
      Text(resource.resourceToString($r('app.string.AddEvent_Text_4'))).fontSize(10).fontColor(Color.Gray).width(300)
      RichEditor(this.infoShowOptions)
        .width(300)
        .height(70)
    }
    // ...
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/NfM-DnctTO6qTPCJzhMlzA/en-us_image_0000002828668969.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=D63517455E8F295838592A1EB138C78AF14639C48D286934A8381B34146FC790)

#### Setting the Text Selection Range

Use the [setSelection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#setselection11) API to configure the component to highlight the background of the selected portion.

This API is useful for implementing text focus effects. For example, when a user taps a paragraph title or summary, you can call this API to automatically select and highlight the corresponding text segment.

If this API is called when the text box is not focused, the selection effect is not displayed.

```
controller: RichEditorController = new RichEditorController();
options: RichEditorOptions = { controller: this.controller };

build() {
  // ...
    Column({ space: 12 }) {
      RichEditor(this.options)
        .onReady(() => {
          // Replace $r('app.string.BackplaneHighlighting_Text_1') with the actual resource file. In this example, the value of the resource file is "Click the button to select the text at positions 0-2 here."
          this.controller.addTextSpan($r('app.string.BackplaneHighlighting_Text_1'), {
            style: {
              fontColor: Color.Black,
              fontSize: 15
            }
          })
        })
        .width(300)
        .height(60)
      Row() {
        // Replace $r('app.string.BackplaneHighlighting_Button_1') with the actual resource file. In this example, the value of the resource file is "setSelection(0,2)".
        Button($r('app.string.BackplaneHighlighting_Button_1'), {
          buttonStyle: ButtonStyleMode.NORMAL
        })
          .height(30)
          .fontSize(13)
          .onClick(() => {
            this.controller.setSelection(0, 2)
          })
      }.justifyContent(FlexAlign.Center).width('100%')
    }
  // ...
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/pbEgUO82RRCOFRf7H-tsNw/en-us_image_0000002800269086.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=82FEB79A3A949A07FBF89B04D1B7D7E2434F5F568EB8D7C4E88CA0D2614DBC05)

#### Configuring the Menu

You can configure the text selection menu through APIs.

#### Managing Selected Menu Items

When the rich text selection range changes, the [onPrepareMenu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-text-common#properties-1) callback is triggered before the menu is displayed. You can configure menu data within this callback.

```
@Component
struct PrepareMenu {
  controller: RichEditorController = new RichEditorController();
  options: RichEditorOptions = { controller: this.controller };
  @State endIndex: number | undefined = 0;
  onCreateMenu = (menuItems: Array<TextMenuItem>) => {
    const idsToFilter = [
      TextMenuItemId.TRANSLATE,
      TextMenuItemId.SHARE,
      TextMenuItemId.SEARCH,
      TextMenuItemId.AI_WRITER
    ]
    const items = menuItems.filter(item => !idsToFilter.some(id => id.equals(item.id)));
    // Replace $r('app.media.xxx') with the actual resource file.
    let item1: TextMenuItem = {
      content: 'create1',
      icon: $r('app.media.startIcon'),
      id: TextMenuItemId.of('create1'),
    }
    let item2: TextMenuItem = {
      content: 'create2',
      id: TextMenuItemId.of('create2'),
      icon: $r('app.media.startIcon'),
    }
    items.push(item1);
    items.unshift(item2);
    return items;
  }

  onMenuItemClick = (menuItem: TextMenuItem, textRange: TextRange) => {
    if (menuItem.id.equals(TextMenuItemId.of('create2'))) {
      return true;
    }
    if (menuItem.id.equals(TextMenuItemId.of('prepare1'))) {
      return true;
    }
    if (menuItem.id.equals(TextMenuItemId.COPY)) {
      return true;
    }
    if (menuItem.id.equals(TextMenuItemId.SELECT_ALL)) {
      return false;
    }
    return false;
  }

  onPrepareMenu = (menuItems: Array<TextMenuItem>) => {
    // Replace $r('app.media.xxx') with the actual resource file.
    let item1: TextMenuItem = {
      content: 'prepare1_' + this.endIndex,
      icon: $r('app.media.startIcon'),
      id: TextMenuItemId.of('prepare1'),
    };
    menuItems.unshift(item1);
    return menuItems;
  }

  @State editMenuOptions: EditMenuOptions = {
    onCreateMenu: this.onCreateMenu,
    onMenuItemClick: this.onMenuItemClick,
    onPrepareMenu: this.onPrepareMenu
  };

  build() {
    Column() {
      // ...
      RichEditor(this.options)
        .onReady(() => {
          this.controller.addTextSpan('RichEditor editMenuOptions');
        })
        .editMenuOptions(this.editMenuOptions)
        .onSelectionChange((range: RichEditorRange) => {
          this.endIndex = range.end;
        })
        .height(50)
        .margin({ top: 100 })
        .borderWidth(1)
        .borderColor(Color.Red)
      // ...
    }.alignItems(HorizontalAlign.Start)
    .backgroundColor('#fff')
    .borderRadius(12)
    .padding(12)
    .width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/99sZpMbtQoSCL2TuoDS_hw/en-us_image_0000002800109148.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=27C23588AA7E5456C4D8F4BB78EBD65874437AEC7CD212562FEBA85E9E8BFF8C)

#### Disabling System Service Menu Items

Use [disableSystemServiceMenuItems](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-textmenucontroller#disablesystemservicemenuitems20) to hide all system-provided service menu items from the text selection menu.

This API protects content security and is suitable for scenarios with restricted text operations, for example, when displaying confidential content or copyrighted text that should not be copied. By disabling system menu items, you prevent users from copying or sharing text through the system menu, reducing content leakage risks.

```
import { TextMenuController } from '@kit.ArkUI';

@Entry
@Component
struct DisableSystemServiceMenu {
  controller: RichEditorController = new RichEditorController();
  options: RichEditorOptions = { controller: this.controller };

  aboutToAppear(): void {
    // Disable all system service menus.
    TextMenuController.disableSystemServiceMenuItems(true);
  }

  aboutToDisappear(): void {
    // Restore system service menu items when the page disappears.
    TextMenuController.disableSystemServiceMenuItems(false);
  }

  build() {
    // ...
      Column({ space: 12 }) {
        RichEditor(this.options).onReady(() => {
          // Replace $r('app.string.Demo_richEditor') with the actual resource file. In this example, the value of the resource file is "This is a RichEditor".
          this.controller.addTextSpan($r('app.string.Demo_richEditor'),
            {
              style:
              {
                fontSize: 30
              }
            })
        })
          .height(60)
          .editMenuOptions({
            onCreateMenu: (menuItems: Array<TextMenuItem>) => {
              // menuItems does not contain the blocked system menu items.
              return menuItems;
            },
            onMenuItemClick: (menuItem: TextMenuItem, textRange: TextRange) => {
              return false;
            }
          })
      }
    // ...
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/-hFBGif_Rri0D38FFyXIEg/en-us_image_0000002828549043.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=2029A271B19A42A3B93849B7FE911E5DE5EA89F83A17347B6256255E7BB1222C)

Use [disableMenuItems](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-textmenucontroller#disablemenuitems20) to hide specified system-provided service menu items from the text selection menu.

This API allows you to precisely disable only the system menu items you specify, while preserving other system menu functions needed by your application. This makes the menu better suited to your actual interaction design.

```
import { TextMenuController } from '@kit.ArkUI';

@Entry
@Component
struct DisableMenuItem {
  controller: RichEditorController = new RichEditorController();
  options: RichEditorOptions = { controller: this.controller };

  aboutToAppear(): void {
    // Disable search and translate menu items.
    TextMenuController.disableMenuItems([TextMenuItemId.SEARCH, TextMenuItemId.TRANSLATE]);
  }

  aboutToDisappear(): void {
    // Restore system service menu items.
    TextMenuController.disableMenuItems([]);
  }

  build() {
    // ...
      Column({ space: 12 }) {
        RichEditor(this.options)
          .onReady(() => {
            // Replace $r('app.string.Demo_richEditor') with the actual resource file. In this example, the value of the resource file is "This is a RichEditor".
            this.controller.addTextSpan($r('app.string.Demo_richEditor'), {
              style: {
                fontSize: 30
              }
            })
          })
          .height(60)
          .editMenuOptions({
            onCreateMenu: (menuItems: Array<TextMenuItem>) => {
              // menuItems does not include search and translation.
              return menuItems;
            },
            onMenuItemClick: (menuItem: TextMenuItem, textRange: TextRange) => {
              return false;
            }
          })
      }
    // ...
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/XjBKw4vlQb63OfL3fwMadg/en-us_image_0000002828668971.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=3490148A41D0E11EDEF19EC9D30AC7D3D300498D00DEC13F7707DF2EEAB0B36E)

#### Setting the Custom Context Menu on Text Selection

You can set custom context menu on text selection using the [bindSelectionMenu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#bindselectionmenu) API.

By default, the context menu on text selection includes copy, cut, and select-all options. You can add custom items to provide enhanced interactions, for example, a Translate option for multilingual support, or a Bold option to emphasize the selected text.

If the custom menu is too long, consider embedding a **Scroll** component to prevent the menu from being blocked by the keyboard.

```
controller: RichEditorController = new RichEditorController();
options: RichEditorOptions = { controller: this.controller };
sliderShow: boolean = false;
private theme: SelectionMenuTheme = defaultTheme;

build() {
  Column() {
    // ...
    RichEditor(this.options)
      .onReady(() => {
        // Replace $r('app.string.SetAttributes_Text_4') with the actual resource file. In this example, the value of the resource file is "A custom menu is set for the component. Long press to trigger it."
        this.controller.addTextSpan(resource.resourceToString($r('app.string.SetAttributes_Text_4')), {
          style: {
            fontColor: Color.Black,
            fontSize: 18
          }
        })
      })
      .bindSelectionMenu(RichEditorSpanType.TEXT, this.SystemMenu, ResponseType.LongPress, {
        onDisappear: () => {
          this.sliderShow = false
        }
      })
      // Bind the custom menu.
      .width(300)
      .height(300)
    // ...
  }.alignItems(HorizontalAlign.Start)
  .backgroundColor('#fff')
  .borderRadius(12)
  .padding(12)
  .width('100%')
}

@Builder
SystemMenu() {
  Column() {
    Menu() {
      if (this.controller) {
        MenuItemGroup() {
          MenuItem({
            startIcon: this.theme.cutIcon,
            // Replace $r('app.string.SetAttributes_Text_1') with the actual resource file. In this example, the value in the resource file is "Cut."
            content: resource.resourceToString($r('app.string.SetAttributes_Text_1')),
            labelInfo: 'Ctrl+X'
          })
          MenuItem({
            startIcon: this.theme.copyIcon,
            // Replace $r('app.string.SetAttributes_Text_2') with the actual resource file. In this example, the value in the resource file is "Copy."
            content: resource.resourceToString($r('app.string.SetAttributes_Text_2')),
            labelInfo: 'Ctrl+C'
          })
          MenuItem({
            startIcon: this.theme.pasteIcon,
            // Replace $r('app.string.SetAttributes_Text_3') with the actual resource file. In this example, the value in the resource file is "Paste."
            content: resource.resourceToString($r('app.string.SetAttributes_Text_3')),
            labelInfo: 'Ctrl+V'
          })
        }
      }
    }
    .radius(this.theme.containerBorderRadius)
    .clip(true)
    .backgroundColor(Color.White)
    .width(this.theme.defaultMenuWidth)
  }
  .width(this.theme.defaultMenuWidth)
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/wW2-SukCRnOxC8T43xYYRw/en-us_image_0000002800269088.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=1B45509FECA59AD9D1C4305C879CA4008AA653ADC32B30A9D2C43A71E62F9694)

#### Configuring Layout

You can configure layout rules for the component through APIs, customizing its behavior based on your application's requirements.

#### Setting the Maximum Number of Lines

Use [maxLines](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#maxlines18) to set the maximum number of lines that can be displayed in the **RichEditor** component.

This API controls the text display area to prevent overly long content from disrupting the page layout. It ensures a consistent text presentation across different devices and scenarios, improving UI compatibility and visual appeal.

```
controller: RichEditorController = new RichEditorController();
options: RichEditorOptions = { controller: this.controller };

build() {
  Column() {
    // ...
    /*
     *Replace $r('app.string.SetAttributes_Text_7') with the actual resource file. In this example,
     * the value in the resource file is "The maximum number of lines is set.\nExcess content will be displayed in scrolling mode.\nExceeds 1 line\nExceeds 2 lines\nExceeds 3 lines\nExceeds 4 lines."
     */
    RichEditor(this.options)
      .onReady(() => {
        this.controller.addTextSpan(resource.resourceToString($r('app.string.SetAttributes_Text_7')),
          {
            style: {
              fontColor: Color.Black,
              fontSize: 15
            }
          })
      })
      .maxLines(2)
    // ...
  }.alignItems(HorizontalAlign.Start)
  .backgroundColor('#fff')
  .borderRadius(12)
  .padding(12)
  .width('100%')
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/MgLPyL31SZWoajdKrk1SCQ/en-us_image_0000002800109150.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=89506D0A13542F28FE26E81020666DBD33F6679DD78DFC47CCAB5485527F7DAB)

#### Setting the Style

You can apply complex styles to content in the component.

#### Setting the Active Typing Style

Use the [setTypingStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#settypingstyle11) API to define the style that will be automatically applied to newly typed text.

This allows you to deliver a personalized writing experience. For example, you might want to use this API to automatically apply corresponding formats to different levels of headings (such as level-1 and level-2 headings) as users type.

```
@Entry
@Component
struct SetUserPresetTextStyles {

  controller: RichEditorController = new RichEditorController();
  options: RichEditorOptions = { controller: this.controller };

  build() {
    // ...
      Column({ space: 12 }) {
        RichEditor(this.options)
          .onReady(() => {
            // Replace $r('app.string.SetUserPresetTextStyles_Text_1') with the actual resource file. In this example, the value of the resource file is "Tap the button to change the preset text style."
            this.controller.addTextSpan($r('app.string.SetUserPresetTextStyles_Text_1'),
              {
                style: {
                  fontColor: Color.Black,
                  fontSize: 15
                }
              })
          })
          .width(300)
          .height(60)
        Row() {
          // Replace $r('app.string.SetUserPresetTextStyles_Button_1') with the actual resource file. In this example, the value in the resource file is "setTypingStyle."
          Button($r('app.string.SetUserPresetTextStyles_Button_1'), {
            buttonStyle: ButtonStyleMode.NORMAL
          })
            .height(30)
            .fontSize(13)
            .onClick(() => {
              this.controller.setTypingStyle({
                fontWeight: 'medium',
                fontColor: Color.Pink,
                fontSize: 15,
                fontStyle: FontStyle.Italic,
                decoration: {
                  type: TextDecorationType.Underline,
                  color: Color.Gray
                }
              })
            })
        }.justifyContent(FlexAlign.Center).width('100%')
      }
      // ...
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/jhN011qTTf2dKbkP5_wgIQ/en-us_image_0000002828549045.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=21F7455BDF24F5F2E66A66AA556F8D2311A58F094E6561D24A9DD9AEABD4CD8C)

#### Setting Text Decoration

Use [decoration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-span#decoration) to set the style, color, and thickness of text decoration lines.

Applying text decoration can highlight key information, indicate text status, and improve visual hierarchy. For example, you can add a decoration line to important titles or keywords to help users quickly locate essential content.

```
controller: RichEditorController = new RichEditorController();
options: RichEditorOptions = { controller: this.controller };

build() {
  Column() {
    // ...
    RichEditor(this.options)
      .onReady(() => {
        // Replace $r('app.string.Demo_oneText') with the actual resource file. In this example, the value of the resource file is "a preset text".
        this.controller.addTextSpan($r('app.string.Demo_oneText'), {
          style: {
            fontSize: 25,
            decoration: {
              type: TextDecorationType.LineThrough,
              color: Color.Blue,
              // Set the decoration line thickness ratio to 6.
              thicknessScale: 6
            }
          }
        })
      })
    // ...
  }.alignItems(HorizontalAlign.Start)
  .backgroundColor('#fff')
  .borderRadius(12)
  .padding(12)
  .width('100%')
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/WCJoh-gkT7WMjESq-_w9Jg/en-us_image_0000002828668973.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C5F8B588CD485DE74F33241E4B5712FCFEC34073AE91F3B4C74D827D895F41D)

Use the **enableMultiType** attribute in [DecorationOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-styled-string#decorationoptions20) to apply multiple decoration lines simultaneously, such as an underline and a strikethrough.

This API is useful in complex scenarios that require diverse text decoration. For example, in collaborative document editing, different combinations of decoration lines can be used to distinguish text states contributed by various users, improving collaboration efficiency.

```
RichEditor({ controller: this.styledStringController });
// Replace $r('app.string.Demo_SetStyledStringButton') with the actual resource file. In this example, the value in the resource file is "Multiple decoration lines."
Button($r('app.string.Demo_SetStyledStringButton'))
  .fontSize(20)
  .onClick(() => {
    let mutString: MutableStyledString = new MutableStyledString(
      // Replace $r('app.string.Demo_styledString') with the actual resource file. In this example, the value in the resource file is "Rich text with multiple decoration lines."
      resource.resourceToString($r('app.string.Demo_styledString')), [
      {
        start: 0,
        length: 9,
        styledKey: StyledStringKey.FONT,
        styledValue: new TextStyle({ fontSize: LengthMetrics.vp(25) })
      },
      {
        start: 0,
        length: 5,
        styledKey: StyledStringKey.DECORATION,
        styledValue: new DecorationStyle(
          {
            type: TextDecorationType.Underline,
          },
          {
            // Enable multiple decoration lines.
            enableMultiType: true
          })
      },
      {
        start: 2,
        length: 4,
        styledKey: StyledStringKey.DECORATION,
        styledValue: new DecorationStyle(
          {
            type: TextDecorationType.LineThrough,
          },
          {
            // Enable multiple decoration lines.
            enableMultiType: true
          })
      }
    ])
    this.styledStringController.setStyledString(mutString);
  })
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/7eESrXUJQcO81ni5M4RCRQ/en-us_image_0000002800269090.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=958940BDC2EBBC051671C84128BBFF482ABEEDAD162769F61AAB6EAE9DAF7CB4)

#### Setting Vertical Alignment

Use [textVerticalAlign](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text#textverticalalign20) to set the vertical alignment of text within a paragraph.

This API optimizes layouts containing multiple elements. When component content needs to be aligned vertically with images or icons, it ensures a more harmonious overall layout.

```
controller: RichEditorController = new RichEditorController();
options: RichEditorOptions = { controller: this.controller };

build() {
  Column() {
    // ...
    RichEditor(this.options)
      .onReady(() => {
        // Replace $r('app.media.startIcon') with the actual resource file.
        this.controller.addImageSpan($r('app.media.startIcon'), {
          imageStyle: {
            size: [100, 100]
          }
        })
        // Replace $r('app.string.Demo_verticalAlignString') with the actual resource file. In this example, the value of the resource file is "This is a piece of rich text that demonstrates the effect of vertically centering text."
        this.controller.addTextSpan($r('app.string.Demo_verticalAlignString'), {
          style: {
            fontColor: Color.Pink,
            fontSize: '32'
          },
          paragraphStyle: {
            textAlign: TextAlign.Start,
            textVerticalAlign: TextVerticalAlign.CENTER,
            leadingMargin: 16
          }
        })
      })
    // ...
  }.alignItems(HorizontalAlign.Start)
  .backgroundColor('#fff')
  .borderRadius(12)
  .padding(12)
  .width('100%')
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/L0pDOLAmSem-tF0feZR5GQ/en-us_image_0000002800109152.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=215E2E4F45AB83BF65A806A9B249230BA94B2440E090500012F296CF391589DD)

#### Enabling Automatic Spacing Between Chinese and Western Characters

Use [enableAutoSpacing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor#enableautospacing20) to control whether automatic spacing is inserted between Chinese and western characters.

This API optimizes text layout and improves the readability of text within the component. When auto spacing is enabled, appropriate gaps are created between Chinese and Western text, making it easier to distinguish different languages and reducing visual interference.

```
@Component
struct EnableAutoSpacing {
  controller: RichEditorController = new RichEditorController();
  options: RichEditorOptions = { controller: this.controller };
  @State enableAutoSpace: boolean = false;

  build() {
    Column() {
      // ...
      Column({ space: 3 }) {
        RichEditor(this.options)
          .onReady(() => {
            // Replace $r('app.string.Demo_autoSpacingString') with the actual resource file. In this example, the value in the resource file is "Automatic spacing between Chinese and western characters."
            this.controller.addTextSpan($r('app.string.Demo_autoSpacingString'),
              {
                style:
                {
                  fontColor: Color.Orange,
                  fontSize: 20
                }
              })
          })
          .enableAutoSpacing(this.enableAutoSpace)
        // Replace $r('app.string.Demo_autoSpacingButton') with the actual resource file. In this example, the value of the resource file is "Enable auto spacing between Chinese and Western characters".
        Button($r('app.string.Demo_autoSpacingButton'))
          .fontSize(20)
          .onClick(() => {
            this.enableAutoSpace = true;
          })
      }
      // ...
    }.alignItems(HorizontalAlign.Start)
    .backgroundColor('#fff')
    .borderRadius(12)
    .padding(12)
    .width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/mKW_CXTlQTiZrvXWif9Nag/en-us_image_0000002828549047.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=92701FBCCC157FCC1D6FD7E0CC545AF81D124D3076E900A9CD75E01C3F666F14)

#### Sample Code

- Content Publisher
