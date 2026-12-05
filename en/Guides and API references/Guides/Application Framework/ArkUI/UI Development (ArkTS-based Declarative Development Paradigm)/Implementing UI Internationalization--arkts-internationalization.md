---
title: "Implementing UI Internationalization"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-internationalization
fileName: arkts-internationalization
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm)"
updated: "2026-12-02 11:50:08"
---
# Implementing UI Internationalization

This topic explains how to implement UI internationalization in an application, including resource configuration and mirroring. For details about internationalization guidance, see [Localization Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/i18n-l10n).

#### Configuring Internationalization Resources with Resource Qualifiers

To support multiple languages and regions, you can configure localized resources using resource qualifiers in DevEco Studio. For details, see [Resource Categories and Access](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/resource-categories-and-access).

#### Using the Mirroring Capability

Different text alignment modes and reading sequences may be used for different languages. For example, English uses a left-to-right (LTR) order, and Arabic and Greek use right-to-left (RTL) order. To accommodate diverse user reading habits, ArkUI provides a mirroring capability that can reverse the display content along the x-axis, switching the layout from left-to-right to right-to-left.

| Before Mirroring | After Mirroring |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/yG3Sy3lESxyBz3-CE6AjTQ/en-us_image_0000002828669227.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=070EC21825E761124CEE61CCC1DC2C9F5E07F28B68685358F3ABA0DCEB216EE0) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/MZen32d6RH-B6oQ3btF0_Q/en-us_image_0000002800269344.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=EF2CE88D1BF04DDC0B73834C7AFE6E6F0FB1F01A1EAC687663FD96FBC5336779) |

The mirroring capability is activated on a component under either of these conditions:

1. The component's **direction** attribute is set to **Direction.Rtl**.
2. The component's **direction** attribute is set to **Direction.Auto**, and the system language in use (such as Uyghur) is read from right to left.

#### Basic Concepts

- LTR: left-to-right reading direction
- RTL: right-to-left reading direction

#### Constraints

ArkUI provides built-in mirroring support for the following capabilities.

| Category | Name |
| --- | --- |
| Basic components | [Swiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper), [Tabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs), [TabContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabcontent), [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list), [Progress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-progress), [CalendarPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-calendarpicker), [CalendarPickerDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-calendarpicker-dialog), [TextPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textpicker), [TextPickerDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-textpicker-dialog), [DatePicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-datepicker), [DatePickerDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-datepicker-dialog), [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid), [WaterFlow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow), [Scroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll), [ScrollBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-scrollbar), [AlphabetIndexer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-alphabet-indexer), [Stepper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-stepper), [SideBarContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer), [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation), [NavDestination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination), [Rating](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-rating), [Slider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-slider), [Toggle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-toggle), [Badge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-badge), [Counter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-counter), [Chip](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chip), [SegmentButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-segmentbutton), [bindMenu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-menu#bindmenu), [bindContextMenu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-menu#bindcontextmenu8), [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput), [TextArea](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textarea), [Search](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-search), [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-stack), [GridRow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow), [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text), [Select](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-select), [Marquee](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-marquee), [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row), [Column](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-column), [Flex](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-flex), [RelativeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-relativecontainer), [ListItemGroup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-listitemgroup) |
| Advanced components | [SelectionMenu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-selectionmenu), [TreeView](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-treeview), [Filter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-filter), [SplitLayout](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-splitlayout), [ToolBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-toolbar), [ComposeListItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-composelistitem), [EditableTitleBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-editabletitlebar), [ProgressButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-progressbutton), [SubHeader](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-subheader), [Popup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-popup), [Dialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-dialog), [SwipeRefresher](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-swiperefresher) |
| Universal attributes | [position](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-location#position), [markAnchor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-location#markanchor), [offset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-location#offset), [alignRules](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-location#alignrules12), [borderWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#borderwidth), [borderColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#bordercolor), [borderRadius](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#borderradius), [padding](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#padding), [margin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#margin) |
| APIs | [AlertDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-alert-dialog-box), [ActionSheet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-action-sheet), [promptAction.showDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction#promptactionshowdialogdeprecated), [promptAction.showToast](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction#promptactionshowtoastdeprecated) |

However, adaptation is still required in the following three scenarios:

1. For layout and border settings, use the generalized direction terms **start** and **end** as parameter types instead of absolute terms such as **left**, **right**, **x**, and **y**, to accommodate mirroring.
2. The [Canvas](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-canvas) component supports mirroring in text drawing only.
3. The [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent) component does not support component mirroring.

#### Layout and Border Settings

To adapt to mirroring capabilities, update the following universal attributes with new parameter types:

Position settings: [position](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-location#position), [markAnchor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-location#markanchor), [offset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-location#offset), [alignRules](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-location#alignrules12)

Border settings: [borderWidth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#borderwidth), [borderColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#bordercolor), [borderRadius](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-border#borderradius)

Size settings: [padding](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#padding), [margin](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-size#margin)

For example, with **position**, change the absolute directional descriptions of **x** and **y** to the new parameter types of **start** and **end**.

```
import { LengthMetrics } from '@kit.ArkUI';

@Entry
@Component
struct InterfaceLayoutBorderSettings {
  build() {
    Stack({ alignContent: Alignment.TopStart }) {
      Stack({ alignContent: Alignment.TopStart }) {
        Column()
          .width(100)
          .height(100)
          .backgroundColor(Color.Red)
          .position({
            start: LengthMetrics.px(200),
            top: LengthMetrics.px(200)
          }) // When both LTR and RTL need to be supported, use the LocalizedEdges parameter type introduced in API 12.
        // When only LTR is supported, equivalent to .position({ x: '200px', y: '200px' }).

      }.backgroundColor(Color.Blue)
    }.width('100%').height('100%').border({ color: '#880606' })
  }
}
```

#### Custom Drawing with the Canvas Component

The drawings and coordinates of the **Canvas** component do not support mirroring. Content drawn on it does not automatically mirror when the system language changes.

[CanvasRenderingContext2D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-canvasrenderingcontext2d) supports mirroring for text rendering, which should be used with the **Canvas** component's **direction** attribute and the **direction** attribute of **CanvasRenderingContext2D**. The following table lists the specifications.

1. Priority: CanvasRenderingContext2D.direction > Canvas.direction > system language's horizontal display direction
2. The Canvas component does not automatically mirror with system language changes; applications must listen for system language changes and redraw the content on their own.
3. Only symbols follow the direction setting during text drawing with CanvasRenderingContext2D; Latin characters and numbers do not.

```
import { BusinessError, commonEventManager } from '@kit.BasicServicesKit';

@Entry
@Component
struct CustomizeCanvasComponentDrawing {
  @State message: string = 'Hello world';
  private settings: RenderingContextSettings = new RenderingContextSettings(true)
  private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings)

  aboutToAppear(): void {
    // Listen for the system language changes.
    let subscriber: commonEventManager.CommonEventSubscriber | null = null;
    let subscribeInfo2: commonEventManager.CommonEventSubscribeInfo = {
      events: ['usual.event.LOCALE_CHANGED'],
    }
    commonEventManager.createSubscriber(subscribeInfo2,
      (err: BusinessError, data: commonEventManager.CommonEventSubscriber) => {
        if (err) {
          console.error(`Failed to create subscriber. Code is ${err.code}, message is ${err.message}`);
          return;
        }

        subscriber = data;
        if (subscriber !== null) {
          commonEventManager.subscribe(subscriber, (err: BusinessError, data: commonEventManager.CommonEventData) => {
            if (err) {
              return;
            }
            // After detecting the language switch, redraw the content on the Canvas component.
            this.drawText();
          })
        } else {
            console.error(`Need create subscriber`);
        }
      })
  }

  drawText(): void {
    console.info('drawText')
    this.context.reset()
    this.context.direction = 'inherit'
    this.context.font = '30px sans-serif'
    this.context.fillText('ab%123&*@', 50, 50)
  }

  build() {
    Row() {
      Canvas(this.context)
        .direction(Direction.Auto)
        .width('100%')
        .height('100%')
        .onReady(() =>{
          this.drawText()
        })
    }
    .height('100%')
  }

}
```

| Before Mirroring | After Mirroring |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/cqIDwPbXQUyyaTPfKMoFFQ/en-us_image_0000002800109406.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=0303ADD15A888A9E7E4A8517DC8FF6BE54E235327233B3AC811470F5A3B525AA) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/SsUBgmmaRGi5Uym6Oy4L1Q/en-us_image_0000002828549303.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C4335BEF3D12474E4E0D26A891579CA9BE1D6181639CAFA2DB28410C954FA9B) |

#### Bidirectional Text Layout and Alignment

Text direction ([Direction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#direction)) defines the order of characters when text is presented on the screen. In left-to-right (LTR) scripts, the display order is from left to right; in right-to-left (RTL) scripts, the display order is from right to left.

Text alignment ([TextAlign](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#textalign)) affects the layout of text as a whole, with specific positioning influenced by **Direction**. For example, when **TextAlign** is set to **start**, the text is left-aligned if **Direction** is **LTR**, and is right-aligned if **Direction** is **RTL**.

When LTR and RTL scripts are mixed (for example, an English sentence containing Arabic words or phrases), the display order can become complex. The following figure shows the logical order of characters when numbers and Uyghur are mixed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/7bc6zSNgTZSOpCIS-QFRxg/en-us_image_0000002828669229.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=945387938EDDC2A84DB2AA635643AF8E2914D59948009F062D29DAD668713707)

In this case, the text rendering engine uses a method called the Unicode Bidirectional Algorithm to determine the character display order. The following figure illustrates the character display order for mixed LTR and RTL scripts. The basic principles for determining character direction are as follows:

1. Strong characters: Strong characters have a definite directionality. For example, Chinese characters are LTR, and Arabic characters are RTL. These characters influence the directionality of surrounding neutral characters.
2. Weak characters: Weak characters do not have a definite directionality. These characters do not affect the directionality of surrounding neutral characters.
3. Neutral characters: Neutral characters do not have a fixed directionality. They inherit the directionality of the nearest strong character. If there are no strong characters nearby, they adopt the global direction.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/g1TvdkE1TUWQJq7ZaRhfsg/en-us_image_0000002800269346.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=7AFEF9C9200E47C970A79C1BF3C84B887EE83947168FB190BED1310A5F59B7D1)
