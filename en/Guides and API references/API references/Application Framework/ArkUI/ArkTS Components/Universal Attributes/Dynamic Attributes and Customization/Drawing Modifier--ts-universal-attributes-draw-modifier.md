---
title: "Drawing Modifier"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-draw-modifier
fileName: ts-universal-attributes-draw-modifier
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Universal Attributes > Dynamic Attributes and Customization"
updated: "2026-12-02 11:59:41"
---
# Drawing Modifier

If the drawn content of some components does not meet the requirements, you can use the custom drawing features to draw part or all of the components to achieve the expected effect. For example, you can create buttons in special shapes or icons that mix text and imagery. The drawing modifier offers higher flexibility in your custom drawing.

The initial APIs of this module are supported since API version 12. Updates will be marked with a superscript to indicate their earliest API version.

#### drawModifier

drawModifier(modifier: DrawModifier | undefined): T

Creates a drawing modifier.

This API cannot be called within [attributeModifier](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-attribute-modifier#attributemodifier).

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Supported components:**

[AlphabetIndexer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-alphabet-indexer), [Badge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-badge), [Blank](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-blank), [Button](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-button), [CalendarPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-calendarpicker), [Checkbox](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-checkbox), [CheckboxGroup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-checkboxgroup), [Circle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-circle), [Column](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-column), [ColumnSplit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-columnsplit), [Counter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-counter), [DataPanel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-datapanel), [DatePicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-datepicker), [Ellipse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-ellipse), [Flex](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-flex), [FlowItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-flowitem), [FolderStack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-folderstack), [FormLink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-formlink), [Gauge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-gauge), [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid), [GridCol](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridcol), [GridItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-griditem), [GridRow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-gridrow), [Hyperlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-hyperlink), [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-image), [ImageAnimator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-imageanimator), [ImageSpan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-imagespan), [Line](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-line), [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list), [ListItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-listitem), [ListItemGroup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-listitemgroup), [LoadingProgress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-loadingprogress), [Marquee](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-marquee), [Menu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menu), [MenuItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menuitem), [MenuItemGroup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menuitemgroup), [NavDestination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination), [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation), [Navigator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-navigator), [NavRouter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navrouter), [NodeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-nodecontainer), [Path](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-path), [PatternLock](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-patternlock), [Polygon](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-polygon), [Polyline](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-polyline), [Progress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-progress), [QRCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-qrcode), [Radio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-radio), [Rating](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-rating), [Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-rect), [Refresh](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-refresh), [RelativeContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-relativecontainer), [RichEditor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-richeditor), [Row](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-row), [RowSplit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-rowsplit), [Scroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll), [ScrollBar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-scrollbar), [Search](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-search), [Select](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-select), [Shape](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-shape), [SideBarContainer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-sidebarcontainer), [Slider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-slider), [Stack](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-stack), [Stepper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-stepper), [StepperItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-stepperitem), [Swiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper), [SymbolGlyph](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-symbolglyph), [TabContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabcontent), [Tabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs), [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text), [TextArea](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textarea), [TextClock](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textclock), [TextInput](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textinput), [TextPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-textpicker), [TextTimer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-texttimer), [TimePicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-timepicker), [Toggle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-toggle), [WaterFlow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow), [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent)

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| modifier | [DrawModifier](#drawmodifier-1) \| undefined | Yes | Custom drawing modifier, which defines the logic of custom drawing. Default value: **undefined** **NOTE** A custom modifier applies only to the [FrameNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode) of the currently bound component, not to its subnodes. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### DrawModifier

Implements a **DrawModifier** instance for using the **drawOverlay**, **drawForeground**, **drawFront**, **drawContent**, and **drawBehind** APIs for custom drawing as well as the [invalidate](#invalidate) API for redrawing. Each **DrawModifier** instance can be set for only one component. Repeated setting is not allowed.

The figure below shows the custom drawing layers.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/9BuopX3GQ_WDV8rny5AvUg/en-us_image_0000002828550921.png?HW-CC-KV=V1&HW-CC-Date=20261205T130526Z&HW-CC-Expire=31536000000&HW-CC-Sign=172E26A6BF345F37E94E7718C7CD118C1F5AB58005843821D50EFBFAB1BBA53A)

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### drawFront

drawFront?(drawContext: DrawContext): void

Draws the content foreground. Override this method to implement custom content foreground drawing.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| drawContext | [DrawContext](#drawcontext) | Yes | Graphics drawing context. |

**Example**

See [Example 1: Implementing Custom Drawing Through DrawModifier](#example-1-implementing-custom-drawing-through-drawmodifier).

#### drawContent

drawContent?(drawContext: DrawContext): void

Draws the content. Override this method to implement custom content drawing, which will replace the component's default content drawing function.

Note: The Canvas provided in the [DrawContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#drawcontext) parameter is a temporary command-recording canvas, not the actual rendering canvas of the node. For usage instructions, see [Adjusting the Transformation Matrix of the Custom Drawing Canvas](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-user-defined-extension-drawmodifier#adjusting-the-transformation-matrix-of-the-custom-drawing-canvas).

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| drawContext | [DrawContext](#drawcontext) | Yes | Graphics drawing context. |

**Example**

See [Example 1: Implementing Custom Drawing Through DrawModifier](#example-1-implementing-custom-drawing-through-drawmodifier).

#### drawBehind

drawBehind?(drawContext: DrawContext): void

Draws the background. Override this method to implement custom background drawing operations.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| drawContext | [DrawContext](#drawcontext) | Yes | Graphics drawing context. |

**Example**

See [Example 1: Implementing Custom Drawing Through DrawModifier](#example-1-implementing-custom-drawing-through-drawmodifier).

#### drawForeground20+

drawForeground(drawContext: DrawContext): void

Draws the foreground. Override this method to implement custom drawing operations on the foreground layer of the component.

**Atomic service API**: This API can be used in atomic services since API version 20.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| drawContext | [DrawContext](#drawcontext) | Yes | Graphics drawing context. |

**Example**

See [Example 2: Implementing Custom Foreground Drawing for a Container Through DrawModifier](#example-2-implementing-custom-foreground-drawing-for-a-container-through-drawmodifier).

#### drawOverlay23+

drawOverlay(drawContext: DrawContext): void

Draws the overlay. Override this method to implement custom overlay drawing operations in this component.

**Atomic service API**: This API can be used in atomic services since API version 23.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| drawContext | [DrawContext](#drawcontext) | Yes | Graphics drawing context. |

**Example**

```
// test.ets
import { drawing } from '@kit.ArkGraphics2D';

class MyForegroundDrawModifier extends DrawModifier {
  public scaleX: number = 3;
  public scaleY: number = 3;
  uiContext: UIContext;

  constructor(uiContext: UIContext) {
    super();
    this.uiContext = uiContext;
  }

  // Override the drawOverlay method to customize the foreground drawing of overlay.
  drawOverlay(context: DrawContext): void {
    const brush = new drawing.Brush();
    brush.setColor({
      alpha: 255,
      red: 0,
      green: 50,
      blue: 100
    });
    context.canvas.attachBrush(brush);
    const halfWidth = context.size.width / 2;
    const halfHeight = context.size.height / 2;
    context.canvas.drawRect({
      left: this.uiContext.vp2px(halfWidth - 30 * this.scaleX),
      top: this.uiContext.vp2px(halfHeight - 30 * this.scaleY),
      right: this.uiContext.vp2px(halfWidth + 30 * this.scaleX),
      bottom: this.uiContext.vp2px(halfHeight + 60 * this.scaleY)
    });
  }
}

@Entry
@Component
struct DrawModifierExample {
  // Instantiate the foreground drawing class of the overlay, passing the UIContext instance.
  private overlayModifier: MyForegroundDrawModifier = new MyForegroundDrawModifier(this.getUIContext());

  build() {
    Column() {
      Text('Here is a child node')
        .fontSize(36)
        .width('100%')
        .height('100%')
        .textAlign(TextAlign.Center)
    }
    .margin(50)
    .width(280)
    .height(300)
    .backgroundColor(0x87CEEB)
    // Apply custom foreground drawing by passing the DrawModifier instance.
    .drawModifier(this.overlayModifier)
  }
}
```

#### invalidate

invalidate(): void

Triggers redrawing of the bound component. No overloading is allowed or needed.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Example**

See [Example 1: Implementing Custom Drawing Through DrawModifier](#example-1-implementing-custom-drawing-through-drawmodifier).

#### DrawContext

type DrawContext = DrawContext

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Type | Description |
| --- | --- |
| [DrawContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-graphics#drawcontext) | Graphics drawing context. |

#### Example

#### Example 1: Implementing Custom Drawing Through DrawModifier

This example demonstrates how to implement custom drawing for the [Text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-text) component through **DrawModifier**.

```
// xxx.ets
import { drawing } from '@kit.ArkGraphics2D';
import { AnimatorResult } from '@kit.ArkUI';

// Implement a custom drawing controller by extending DrawModifier.
class MyFullDrawModifier extends DrawModifier {
  public scaleX: number = 1;
  public scaleY: number = 1;
  uiContext: UIContext;

  constructor(uiContext: UIContext) {
    super();
    this.uiContext = uiContext;
  }

  // Override the drawBehind API for custom background drawing.
  drawBehind(context: DrawContext): void {
    const brush = new drawing.Brush();
    brush.setColor({
      alpha: 255,
      red: 255,
      green: 0,
      blue: 0
    });
    context.canvas.attachBrush(brush);
    const halfWidth = context.size.width / 2;
    const halfHeight = context.size.height / 2;
    context.canvas.drawRect({
      left: this.uiContext.vp2px(halfWidth - 50 * this.scaleX),
      top: this.uiContext.vp2px(halfHeight - 50 * this.scaleY),
      right: this.uiContext.vp2px(halfWidth + 50 * this.scaleX),
      bottom: this.uiContext.vp2px(halfHeight + 50 * this.scaleY)
    });
  }

  // Override the drawContent API for custom content drawing.
  drawContent(context: DrawContext): void {
    const brush = new drawing.Brush();
    brush.setColor({
      alpha: 255,
      red: 0,
      green: 255,
      blue: 0
    });
    context.canvas.attachBrush(brush);
    const halfWidth = context.size.width / 2;
    const halfHeight = context.size.height / 2;
    context.canvas.drawRect({
      left: this.uiContext.vp2px(halfWidth - 30 * this.scaleX),
      top: this.uiContext.vp2px(halfHeight - 30 * this.scaleY),
      right: this.uiContext.vp2px(halfWidth + 30 * this.scaleX),
      bottom: this.uiContext.vp2px(halfHeight + 30 * this.scaleY)
    });
  }

  // Override the drawFront API for custom foreground drawing.
  drawFront(context: DrawContext): void {
    const brush = new drawing.Brush();
    brush.setColor({
      alpha: 255,
      red: 0,
      green: 0,
      blue: 255
    });
    context.canvas.attachBrush(brush);
    const halfWidth = context.size.width / 2;
    const halfHeight = context.size.height / 2;
    const radiusScale = (this.scaleX + this.scaleY) / 2;
    context.canvas.drawCircle(this.uiContext.vp2px(halfWidth), this.uiContext.vp2px(halfHeight),
      this.uiContext.vp2px(20 * radiusScale));
  }
}

// Implement a custom drawing controller by extending DrawModifier, supporting only custom foreground drawing.
class MyFrontDrawModifier extends DrawModifier {
  public scaleX: number = 1;
  public scaleY: number = 1;
  uiContext: UIContext;

  constructor(uiContext: UIContext) {
    super();
    this.uiContext = uiContext;
  }

  drawFront(context: DrawContext): void {
    const brush = new drawing.Brush();
    brush.setColor({
      alpha: 255,
      red: 0,
      green: 0,
      blue: 255
    });
    context.canvas.attachBrush(brush);
    const halfWidth = context.size.width / 2;
    const halfHeight = context.size.height / 2;
    const radiusScale = (this.scaleX + this.scaleY) / 2;
    context.canvas.drawCircle(this.uiContext.vp2px(halfWidth), this.uiContext.vp2px(halfHeight),
      this.uiContext.vp2px(20 * radiusScale));
  }
}

@Entry
@Component
struct DrawModifierExample {
  private fullModifier: MyFullDrawModifier = new MyFullDrawModifier(this.getUIContext());
  private frontModifier: MyFrontDrawModifier = new MyFrontDrawModifier(this.getUIContext());
  private drawAnimator: AnimatorResult | undefined = undefined;
  @State modifier: DrawModifier = new MyFrontDrawModifier(this.getUIContext());
  private count = 0;

  // Create an Animator object and set the animation.
  create() {
    let self = this;
    this.drawAnimator = this.getUIContext().createAnimator({
      duration: 1000,
      easing: 'ease',
      delay: 0,
      fill: 'forwards',
      direction: 'normal',
      iterations: 1,
      begin: 0,
      end: 2
    });
    this.drawAnimator.onFrame = (value: number) => {
      console.info('frame value =', value);
      const tempModifier = self.modifier as MyFullDrawModifier | MyFrontDrawModifier;
      tempModifier.scaleX = Math.abs(value - 1);
      tempModifier.scaleY = Math.abs(value - 1);
      // Manually trigger redraw.
      self.modifier.invalidate();
    };
  }

  build() {
    Column() {
      Row() {
        Text('test text')
          .width(100)
          .height(100)
          .margin(10)
          .backgroundColor(Color.Gray)
          .onClick(() => {
            const tempModifier = this.modifier as MyFullDrawModifier | MyFrontDrawModifier;
            tempModifier.scaleX -= 0.1;
            tempModifier.scaleY -= 0.1;
          })
          .drawModifier(this.modifier)
      }

      Row() {
        Button('create')
          .width(100)
          .height(100)
          .borderRadius(50)
          .margin(10)
          .onClick(() => {
            this.create();
          })
        Button('play')
          .width(100)
          .height(100)
          .borderRadius(50)
          .margin(10)
          .onClick(() => {
            if (this.drawAnimator) {
              this.drawAnimator.play();
            }
          })
        Button('changeModifier')
          .width(100)
          .height(100)
          .borderRadius(50)
          .margin(10)
          .onClick(() => {
            this.count += 1;
            if (this.count % 2 === 1) {
              console.info('change to full modifier');
              this.modifier = this.fullModifier;
            } else {
              console.info('change to front modifier');
              this.modifier = this.frontModifier;
            }
          })
      }
    }
    .width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/GnFGhVgVQzuXZt3LzZ2gDw/en-us_image_0000002828670853.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130526Z&HW-CC-Expire=31536000000&HW-CC-Sign=DFA448642BA007468FF5A8340617CAE56EAF70A24429890B3691141E1752EDB8)

#### Example 2: Implementing Custom Foreground Drawing for a Container Through DrawModifier

This example demonstrates how to implement custom foreground drawing for a [Column](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-column) container using **DrawModifier**.

```
// xxx.ets
import { drawing } from '@kit.ArkGraphics2D';

class MyForegroundDrawModifier extends DrawModifier {
  public scaleX: number = 3;
  public scaleY: number = 3;
  uiContext: UIContext;

  constructor(uiContext: UIContext) {
    super();
    this.uiContext = uiContext;
  }

  // Override the drawForeground method to customize foreground drawing.
  drawForeground(context: DrawContext): void {
    const brush = new drawing.Brush();
    brush.setColor({
      alpha: 255,
      red: 0,
      green: 50,
      blue: 100
    });
    context.canvas.attachBrush(brush);
    const halfWidth = context.size.width / 2;
    const halfHeight = context.size.height / 2;
    context.canvas.drawRect({
      left: this.uiContext.vp2px(halfWidth - 30 * this.scaleX),
      top: this.uiContext.vp2px(halfHeight - 30 * this.scaleY),
      right: this.uiContext.vp2px(halfWidth + 30 * this.scaleX),
      bottom: this.uiContext.vp2px(halfHeight + 30 * this.scaleY)
    });
  }
}

@Entry
@Component
struct DrawModifierExample {
  // Instantiate the foreground drawing class, passing the UIContext instance.
  private foregroundModifier: MyForegroundDrawModifier = new MyForegroundDrawModifier(this.getUIContext());

  build() {
    Column() {
      Text('Here is a child node')
        .fontSize(36)
        .width('100%')
        .height('100%')
        .textAlign(TextAlign.Center)
    }
    .margin(50)
    .width(280)
    .height(300)
    .backgroundColor(0x87CEEB)
    // Apply custom foreground drawing by passing the DrawModifier instance.
    .drawModifier(this.foregroundModifier)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/SlwIQFFfSMuSdaoHG3LxPw/en-us_image_0000002800270970.png?HW-CC-KV=V1&HW-CC-Date=20261205T130526Z&HW-CC-Expire=31536000000&HW-CC-Sign=5BF58A3126C0D43DC43D763D7351FA6B48DBDB104DD8E0CD301738576737E9AF)
