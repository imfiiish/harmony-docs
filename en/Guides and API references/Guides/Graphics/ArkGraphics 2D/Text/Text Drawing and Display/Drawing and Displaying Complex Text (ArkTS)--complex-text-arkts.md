---
title: "Drawing and Displaying Complex Text (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/complex-text-arkts
fileName: complex-text-arkts
lang: en
section: "Guides and API references > Guides > Graphics > ArkGraphics 2D > Text > Text Drawing and Display"
updated: "2026-12-02 11:47:14"
---
# Drawing and Displaying Complex Text (ArkTS)

Simple text can be drawn and displayed with appropriate fonts, sizes, and colors selected. Additionally, complex text drawing is supported by setting other styles, languages, paragraphs, etc.

Complex text drawing involves the following scenarios:

- Multi-language text drawing and display
- Multi-line text drawing and display
- Multi-style text drawing and display

#### Multi-language Text Drawing and Display

Multi-language support is the foundation of globalized applications. Multi-language text drawing needs to support the character sets of different languages and their unique display requirements, such as right-to-left languages (like Arabic) or vertical text (like Chinese). You need to understand the rendering features of different languages to ensure correct text display.

When multi-language text is used, you can specify the **locale** field in [TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-graphics-text#textstyle) to match the corresponding font, skipping the process of traversing the font list to save time and memory.

#### How to Develop

1. Obtain the canvas object through **context**.
  ```
  // Here is the drawing code logic.
  let canvas = context.canvas;
  ```
2. Initialize the text style.
  ```
  let myTextStyle: text.TextStyle = {
    color: {
      alpha: 255,
      red: 255,
      green: 0,
      blue: 0
    },
    fontSize: 50,
    // Set the preferred language to Simplified Chinese.
    locale: 'zh-Hans'
  };
  ```
3. Initialize the paragraph style.
  ```
  let myParagraphStyle: text.ParagraphStyle = {
    textStyle: myTextStyle,
  };
  ```
4. Initialize the paragraph object and add text.
  ```
  let fontCollection = text.FontCollection.getGlobalInstance();
  let paragraphBuilder = new text.ParagraphBuilder(myParagraphStyle, fontCollection);
  // Push the text style.
  paragraphBuilder.pushStyle(myTextStyle);
  // Add text.
  paragraphBuilder.addText('你好，世界');
  ```
5. Layout the paragraph and draw the text.
  ```
  // Generate a paragraph.
  let paragraph = paragraphBuilder.build();
  // Layout.
  paragraph.layoutSync(1250);
  // Draw the text.
  paragraph.paint(canvas, 10, 0);
  ```

#### Effect

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/dZQ4mlVHS_qMiIuplPxYMw/en-us_image_0000002828550067.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=0020B70FC231FB4F7858024452E987DB3B8E9C41F60D72DD488E853115A6CE23)

#### Multi-line Text Drawing and Display

Multi-line text is more complex than single-line text. Generally, text typography, word break, text alignment, line limit, etc., are required for multi-line text, mainly achieved by setting paragraph styles.

#### How to Implement

[ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-graphics-text#paragraphstyle) is used to set the style of each paragraph in the multi-line text, including the word break, text alignment, and line limit. You can style different paragraphs to improve text readability and aesthetics.

#### How to Develop

1. Obtain the canvas object through **context**.
  ```
  // Here is the drawing code logic.
  let canvas = context.canvas;
  ```
2. Initialize the text style.
  ```
  let myTextStyle: text.TextStyle = {
    color: {
      alpha: 255,
      red: 255,
      green: 0,
      blue: 0
    },
    fontSize: 50,
    // When wordBreak is set to text.WordBreak.BREAK_HYPHEN, you need to set the preferred language so that the paragraph can be displayed with the respective word break effect.
    locale: 'en-gb'
  };
  ```
3. Initialize the paragraph style.
  ```
  let myParagraphStyle: text.ParagraphStyle = {
    textStyle: myTextStyle,
    // Text alignment mode
    align: text.TextAlign.LEFT,
    // Maximum number of lines
    maxLines: 3,
    // Word break policy
    wordBreak: text.WordBreak.BREAK_WORD
  };
  ```
4. Initialize the paragraph object and add text.
  ```
  let fontCollection = text.FontCollection.getGlobalInstance();
  let paragraphBuilder = new text.ParagraphBuilder(myParagraphStyle, fontCollection);
  // Push the text style.
  paragraphBuilder.pushStyle(myTextStyle);
  // Add text.
  paragraphBuilder.addText('Hello World Hello World Hello World Hello World Hello World Hello World ' +
    'Hello World Hello World Hello World Hello World Hello World Hello World Hello World Hello World ' +
    'Hello World Hello World Hello World Hello World Hello World ');
  ```
5. Layout the paragraph and draw the text.
  ```
  // Generate a paragraph.
  let paragraph = paragraphBuilder.build();
  // Layout.
  paragraph.layoutSync(1250);
  // Draw the text.
  paragraph.paint(canvas, 10, 0);
  ```

#### Effect

| Paragraph Style Settings (Word Break, Text Alignment, and Line Limit) | Effect |
| --- | --- |
| Text alignment is text.TextAlign.LEFT, maximum number of lines is 3, and word break strategy is text.WordBreak.BREAK_WORD. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/o1XuYchBTd6qDj4qD2J_2Q/en-us_image_0000002828669995.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=A518AF31E3551090A8F46101F08900E9EE51A329FC58F242F7BE86AA8BFADE15) |
| Text alignment is text.TextAlign.RIGHT, maximum number of lines is 3, and word break strategy is text.WordBreak.BREAK_WORD. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0d/v3/kJ3bEzp0RayZ_CUBpXOgNw/en-us_image_0000002800270108.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB78E2F8C1C2E3D1400D8FAF3FAD8B01189E085D010E8F56D04295F79FEC033E) |
| Text alignment is text.TextAlign.JUSTIFY, maximum number of lines is 10, and word break strategy is text.WordBreak.BREAK_WORD. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/aF5p1cfkS8CqXePOkjZOBQ/en-us_image_0000002800110172.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA5D5E5D6AEBC591B75D8A6952EB52F13C649FEB97028D77B8984C9150DF8EFF) |
| Text alignment is text.TextAlign.LEFT, maximum number of lines is 3, and word break strategy is text.WordBreak.BREAK_ALL. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/2XqW6QWdR0aDGwwyO3vb5A/en-us_image_0000002828550069.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=A4BAB957295B08F7A24C9622CCD22D516572351DDC6B749CECC55B6FD1CF00F7) |
| Text alignment is text.TextAlign.LEFT, maximum number of lines is 10, and word break strategy is text.WordBreak.BREAK_ALL. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/ut4HowF8QB2ptCLAvnh-pA/en-us_image_0000002828669997.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=E3E2ECE6BD16455B9B44B92354CCA0D0A016544BBB7D3B7FF6418869F783BDE0) |
| Text alignment is text.TextAlign.LEFT, maximum number of lines is 10, and word break strategy is text.WordBreak.BREAK_HYPHEN, without setting a language preference. The paragraph does not produce a hyphen "-" word break effect. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/tZeQb2DuR-uvN8Ywmv8g6A/en-us_image_0000002800270110.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=111D7077CDA61C8E86C62B5EA835940A1236C9D0C6F61B3F1FDACEDA11DD3878) |
| Text alignment is text.TextAlign.LEFT, maximum number of lines is 10, and word break strategy is text.WordBreak.BREAK_HYPHEN, with the language preference set to en-gb (British English). The paragraph produces a hyphen "-" word break effect, and the hyphenation follows the British English locale. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/NKZj2aQfTDOtFETE6I492A/en-us_image_0000002800110174.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D0A17678238484D347904E91D30659038A61179D7BE449486AA9F30B6D9C7B2) |
| Text alignment is text.TextAlign.LEFT, maximum number of lines is 10, and word break strategy is text.WordBreak.BREAK_HYPHEN, with the language preference set to en-us (American English). The paragraph produces a hyphen "-" word break effect, and the hyphenation follows the American English locale. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/DjPjAjlGRfeW_mWvmi3xfA/en-us_image_0000002828550071.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=B5EE1686861DC5A1C4FFAB9DC49CEE2287BA1CC34C9BDFFF21D54435B5C7321C) |

#### Multi-style Text Drawing and Display

In addition to the basic text and typography attributes, you may need to set different drawing styles or capabilities for different text designs in applications to highlight the unique performance or style of the corresponding text. In this case, you can use multiple drawing styles to render the text.

The following lists the multi-style drawing supported by the current version and the effects of each drawing style:

- **Decoration**: decorates the text with different line styles, which can make the text more prominent and expressive.
- **Font feature**: alters the appearance of the text through font changes, including thickness, italics and other features, to enhance the readability and aesthetics of the text.
- **Font variation**: flexibly adjusts the text in different display environments and devices for more refined visual effects.
- **Text shadow**: adds shadow effects around the text to enhance the text's sense of depth and three-dimensionality, making the text more attractive.
- **Placeholder**: maintains the stability of the text layout when the text content is uncertain, making text display smoother and more natural.
- **Automatic spacing**: adds extra spacing in places where characters are mixed and switched, improving the reading experience.
- **Vertical alignment**: adjusts the typography position of text in the vertical direction to improve typography quality.
- **Superscript/Subscript**: processes any character into superscript or subscript.
- **High-contrast text**: turns dark text black and light text white to enhance the contrast effect of the text.
- **Line height adjustment**: adjusts the line height to change the vertical spacing of text lines, making the line spacing looser or tighter, significantly addressing the problem of vertical truncation of text and improving readability.
- **Line spacing adjustment**: adjusts the line spacing to achieve the same effect as line height adjustment, optimizing the reading experience.
- **Ellipsis style setting**: truncates text with an ellipsis when the content exceeds the display area, supporting beginning, middle, and end ellipsis modes as well as multi-line ellipsis.
- **Text wrapping mode setting**: supports different break strategies during text layout, allowing you to select an appropriate wrapping mode based on the scenario.
- **Line-start punctuation compression**: squeezes punctuation marks at the beginning of a line during typesetting, preventing them from occupying line-start space and improving layout compactness.

#### Decoration

[Decoration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-graphics-text#decoration) is a decorative line added above, below, or in the middle of the text. Currently, the overline, underline, and strikethrough are supported.

You can add text decoration to enhance the visual effect and readability of the text.

To use decoration, you need to initialize the decoration style object and add it to the text style so that the decoration takes effect when the text is drawn.

For details, see [Example 1](#example-1-decoration-and-font-feature).

#### Font Feature

**Font feature** ([FontFeature](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-graphics-text#fontfeature)) drawing focuses on processing font characteristics (such as bold, italic, and font variants) during text rendering. It allows fonts to exhibit different effects in various typesetting scenarios, enhancing text expressiveness to better meet design and reading requirements.

Common **FontFeature** includes liga, frac, and case, which can be enabled only when the corresponding TTF file is supported.

For details, see [Example 1](#example-1-decoration-and-font-feature).

#### Font Variation

[FontVariation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-graphics-text#fontvariation) is a font format that contains multiple glyph variants in a single font file. It allows you to flexibly adjust various font attributes (such as font weight, font width, and italic) in a single font file.

Unlike regular font files (each variant requires an independent file), font variation contains multiple variant axes in a single font file to implement smooth transition during text rendering and drawing.

For details, see [Example 2](#example-2-font-variation-text-shadow-and-placeholder).

#### Text Shadow

[TextShadow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-graphics-text#textshadow) creates a 3D effect for text by adding depth against the background. It is usually used to improve the visual appeal or readability of text, especially in scenarios with low color contrast.

**TextShadow** has three attributes: **color** (shadow color), **point** (shadow offset from the text), and **blurRadius** (shadow radius).

To use the shadow effect, you need to set the shadow effect array in the text style so that the shadow effect takes effect when the text is drawn.

For details, see [Example 2](#example-2-font-variation-text-shadow-and-placeholder).

#### Placeholder

Placeholder drawing is used to render placeholder symbols in the text.

Placeholder drawing is also used to implement image and text layout. It is a visual element used to provide or replace a position before the actual image or content is registered.

For details, see [Example 2](#example-2-font-variation-text-shadow-and-placeholder).

#### Automatic Spacing

When automatic spacing is enabled, it applies between CJK (Chinese, Japanese, and Korean) and Western characters (Latin, Cyrillic, and Greek), between CJK and digits, between CJK and copyright symbols, between copyright symbols and digits, and between copyright symbols and Western characters. For example, in an English-Chinese mixed layout scenario, automatic spacing adds extra spacing in places where English and Chinese are switched, improving the reading experience.

The key example is as follows:

```
let myParagraphStyle: text.ParagraphStyle = {
  autoSpace: true
};
```

#### Vertical Alignment

Vertical alignment is used to adjust the vertical layout position of text in a line. Vertical alignment aligns the text to the top, center, bottom, or baseline (default) when line height scaling is enabled or when text in different font sizes is mixed in a line. Sample code:

```
let myParagraphStyle: text.ParagraphStyle = {
  verticalAlign: text.TextVerticalAlign.CENTER
};
```

For details, see [Example 3](#example-3-vertical-alignment).

#### Superscript and Subscript

Superscript or subscript text can be enabled in cases such as mathematical and chemical formulas. Sample code:

```
let superScriptStyle: text.TextStyle = {
    badgeType: text.TextBadgeType.TEXT_SUPERSCRIPT
};
```

For details, see [Example 4](#example-4-superscript-and-subscript).

#### High Contrast

High contrast can change dark text to black and light text to white. You can enable or disable high contrast text rendering in your application, or follow the system settings.

There are three high contrast modes. For details, see [TextHighContrast](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-graphics-text#texthighcontrast20).

For details, see [Example 5](#example-5-high-contrast).

#### Line Height Adjustment

You can adjust the line height either by setting the maximum and minimum line heights or using a line height scaling coefficient.

**Method 1**

Starting from API version 21, you can adjust the line height by setting the maximum and minimum line heights. The sample code is as follows:

```
let myTextStyle: text.TextStyle = {
    // Set the maximum line height.
    lineHeightMaximum: 65,
    // Set the minimum line height.
    lineHeightMinimum: 65
};
```

For details, see [Example 6](#example-6-line-height-adjustment-method-1).

**Method 2**

You can adjust the line height by setting the line height scaling coefficient. The sample code is as follows:

```
let myTextStyle: text.TextStyle = {
    // Enable line height scaling.
    heightOnly: true,
    // Set the line height scaling coefficient.
    heightScale: 1.5,
    // Set the line height scaling style.
    lineHeightStyle: text.LineHeightStyle.FONT_HEIGHT
};
```

For details, see [Example 7](#example-7-line-height-adjustment-method-2).

#### Line Spacing Adjustment

Starting from API version 21, you can adjust the line spacing to improve the reading experience. The sample code is as follows:

```
let myParagraphStyle: text.ParagraphStyle = {
  // Set the line spacing.
  lineSpacing: 100,
  // Disable the ascent and descent of the paragraph.
  textHeightBehavior: text.TextHeightBehavior.DISABLE_ALL,
};
```

For details, see [Example 8](#example-8-line-spacing-adjustment).

#### Ellipsis Style Setting

Starting from API version 22, you can set the ellipsis style to truncate text when the content exceeds the display area. Starting from API version 24, multi-line ellipsis mode is supported.

Set the ellipsis mode through the textStyle attribute in [ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-graphics-text#paragraphstyle). For available ellipsis modes, see [EllipsisMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-graphics-text#ellipsismode).

Note that ellipsis-related properties take effect only when set in textStyle of ParagraphStyle. Ellipsis properties set through pushStyle do not take effect.

For the specific effect, see [Example 9](#example-9-ellipsis-style) below.

#### Text Wrapping Mode Setting

Starting from API version 22, you can set a break strategy during text layout. The break strategy determines how text is wrapped at the end of a line.

Control the break strategy by setting the breakStrategy attribute in [ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-graphics-text#paragraphstyle). For available break strategies, see [BreakStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-graphics-text#breakstrategy).

For the specific effect, see [Example 10](#example-10-text-wrapping-mode) below.

#### Line-Start Punctuation Compression

Starting from API version 23, line-start punctuation compression is supported during text layout. By enabling this feature, you can squeeze punctuation marks at the beginning of a line to improve layout compactness.

Set the compressHeadPunctuation attribute in [ParagraphStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-graphics-text#paragraphstyle) to specify whether to enable line-start punctuation compression.

For the specific effect, see [Example 11](#example-11-line-start-punctuation-compression) below.

#### Example 1 (Decoration and Font Feature)

```
import { NodeController, FrameNode, RenderNode, DrawContext } from '@kit.ArkUI'
import { UIContext } from '@kit.ArkUI'
import { text } from '@kit.ArkGraphics2D'

// Create a MyRenderNode class and draw the text.
class MyRenderNode extends RenderNode {
  async draw(context: DrawContext) {
    let canvas = context.canvas;

    // Initialize the decoration object.
    let decorations: text.Decoration =
      {
        // Decoration type, which can be overline, underline, or strikethrough.
        textDecoration: text.TextDecorationType.UNDERLINE,
        // Decoration color.
        color: {
          alpha: 255,
          red: 255,
          green: 0,
          blue: 0
        },
        // Decoration style, which can be wave, dashed line, or straight line.
        decorationStyle:text.TextDecorationStyle.SOLID,
        // Decoration line thickness scaling ratio
        decorationThicknessScale: 1
      };

    let myTextStyle: text.TextStyle = {
      color: {
        alpha: 255,
        red: 255,
        green: 0,
        blue: 0
      },
      fontSize: 200,
      // Set the decoration.
      decoration: decorations,
      // Enable the font feature.
      fontFeatures: [{name: 'frac', value: 1}]
    };

    let myParagraphStyle: text.ParagraphStyle = {
      textStyle: myTextStyle,
    };

    let fontCollection = text.FontCollection.getGlobalInstance();
    let paragraphBuilder = new text.ParagraphBuilder(myParagraphStyle, fontCollection);

    // Push the text style.
    paragraphBuilder.pushStyle(myTextStyle);
    // Add text.
    paragraphBuilder.addText('1/2 1/3 1/4 ');

    // Generate a paragraph.
    let paragraph = paragraphBuilder.build();
    // Layout.
    paragraph.layoutSync(1250);
    // Draw the text.
    paragraph.paint(canvas, 0, 0);
  }
}

// Create a MyRenderNode object.
const textNode = new MyRenderNode();
// Define the pixel format of textNode.
textNode.frame = {
  x: 0,
  y: 0,
  width: 400,
  height: 600
};
textNode.pivot = { x: 0.2, y: 0.8 };
textNode.scale = { x: 1, y: 1 };

class MyNodeController extends NodeController {
  private rootNode: FrameNode | null = null;

  makeNode(uiContext: UIContext): FrameNode {
    this.rootNode = new FrameNode(uiContext);
    if (this.rootNode == null) {
      return this.rootNode;
    }
    const renderNode = this.rootNode.getRenderNode();
    if (renderNode != null) {
      renderNode.frame = {
        x: 0,
        y: 0,
        width: 10,
        height: 500
      }
    }
    return this.rootNode;
  }

  addNode(node: RenderNode): void {
    if (this.rootNode == null) {
      return;
    }
    const renderNode = this.rootNode.getRenderNode();
    if (renderNode != null) {
      renderNode.appendChild(node);
    }
  }

  clearNodes(): void {
    if (this.rootNode == null) {
      return;
    }
    const renderNode = this.rootNode.getRenderNode();
    if (renderNode != null) {
      renderNode.clearChildren();
    }
  }
}

let myNodeController: MyNodeController = new MyNodeController();

async function performTask() {
  myNodeController.clearNodes();
  myNodeController.addNode(textNode);
}

@Entry
@Component
struct Font08 {
  @State src: Resource = $r('app.media.startIcon');
  build() {
    Column() {
      Row() {
        NodeContainer(myNodeController)
          .height('100%')
          .width('100%')
        Image(this.src)
          .width('0%').height('0%')
          .onComplete(
            () => {
              performTask();
            })
      }
      .width('100%')
    }
  }
}
```

The following figures show the effect.

| Style Settings (Decoration Style and Font Feature) | Effect |
| --- | --- |
| Without decoration lines and font features | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/EFs4sEygS7WMHLlq-xuUig/en-us_image_0000002828669999.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=11FCD733210CEC031A66E09B070CA684555C5511F59081269F51229D909CF591) |
| With decoration lines and font features | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/QsEDiCNcTMuyOTaK-hWLYg/en-us_image_0000002800270112.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE487999BE017D2B5ADA9E051958A4CCD7F733EF32E627DE7C26AB53475C5BC9) |

#### Example 2 (Font Variation, Text Shadow, and Placeholder)

The following uses the font variation, text shadow, and placeholder features as an example to describe how to draw and display multi-style text.

```
import { NodeController, FrameNode, RenderNode, DrawContext } from '@kit.ArkUI'
import { UIContext } from '@kit.ArkUI'
import { drawing } from '@kit.ArkGraphics2D'
import { text } from '@kit.ArkGraphics2D'
import { common2D } from '@kit.ArkGraphics2D'

// Create a MyRenderNode class and draw the text.
class MyRenderNode extends RenderNode {
  async draw(context: DrawContext) {
    let canvas = context.canvas;

    let myTextStyle: text.TextStyle = {
      color: {
        alpha: 255,
        red: 255,
        green: 0,
        blue: 0
      },
      fontSize: 120,
      // Font variation.
      fontVariations: [{axis: 'wght', value: 555}],
      // Text shadow.
      textShadows: [{color: { alpha: 0xFF, red: 0xFF, green: 0x00, blue: 0x00 }, point: {x:10,y:10}, blurRadius: 10}],
    };

    let myParagraphStyle: text.ParagraphStyle = {
      textStyle: myTextStyle,
    };

    let fontCollection = text.FontCollection.getGlobalInstance();
    let paragraphBuilder = new text.ParagraphBuilder(myParagraphStyle, fontCollection);

    // Initialize the placeholder object.
    let myPlaceholderSpan: text.PlaceholderSpan = {
      // Width.
      width: 300,
      // Height.
      height: 300,
      // Baseline alignment policy.
      align: text.PlaceholderAlignment.BOTTOM_OF_ROW_BOX,
      // Text baseline type.
      baseline: text.TextBaseline.ALPHABETIC,
      // Offset relative to the baseline. This parameter is valid only when the alignment policy is OFFSET_AT_BASELINE.
      baselineOffset: 100
    };
    // Add a placeholder.
    paragraphBuilder.addPlaceholder(myPlaceholderSpan);

    // Push the text style.
    paragraphBuilder.pushStyle(myTextStyle);
    // Add text.
    paragraphBuilder.addText('Hello Test');

    // Generate a paragraph.
    let paragraph = paragraphBuilder.build();
    // Layout.
    paragraph.layoutSync(1250);
    // Draw the text.
    paragraph.paint(canvas, 0, 0);

    // Obtain the array of all placeholders.
    let placeholderRects = paragraph.getRectsForPlaceholders();
    // Obtain the left bound of the first placeholder.
    let left = placeholderRects[0].rect.left;
    // Obtain the top bound of the first placeholder.
    let top = placeholderRects[0].rect.top;
    // Obtain the right bound of the first placeholder.
    let right = placeholderRects[0].rect.right;
    // Obtain the bottom bound of the first placeholder.
    let bottom = placeholderRects[0].rect.bottom;
    let pen: drawing.Pen =  new drawing.Pen();
    let penColor : common2D.Color = { alpha: 0xFF, red: 0xFF, green: 0x00, blue: 0x00 };
    pen.setColor(penColor);
    canvas.attachPen(pen);
    // Use the draw method to draw the placeholder rectangle.
    canvas.drawRect(left,top,right,bottom);
  }
}

// Create a MyRenderNode object.
const textNode = new MyRenderNode();
// Define the pixel format of textNode.
textNode.frame = {
  x: 0,
  y: 0,
  width: 400,
  height: 600,
};
textNode.pivot = { x: 0.2, y: 0.8 };
textNode.scale = { x: 1, y: 1 };

class MyNodeController extends NodeController {
  private rootNode: FrameNode | null = null;

  makeNode(uiContext: UIContext): FrameNode {
    this.rootNode = new FrameNode(uiContext);
    if (this.rootNode == null) {
      return this.rootNode;
    }
    const renderNode = this.rootNode.getRenderNode();
    if (renderNode != null) {
      renderNode.frame = {
        x: 0,
        y: 0,
        width: 10,
        height: 500
      };
    }
    return this.rootNode;
  }

  addNode(node: RenderNode): void {
    if (this.rootNode == null) {
      return;
    }
    const renderNode = this.rootNode.getRenderNode();
    if (renderNode != null) {
      renderNode.appendChild(node);
    }
  }

  clearNodes(): void {
    if (this.rootNode == null) {
      return;
    }
    const renderNode = this.rootNode.getRenderNode();
    if (renderNode != null) {
      renderNode.clearChildren();
    }
  }
}

let myNodeController: MyNodeController = new MyNodeController();

async function performTask() {
  myNodeController.clearNodes();
  myNodeController.addNode(textNode);
}

@Entry
@Component
struct Font08 {
  @State src: Resource = $r('app.media.startIcon');
  build() {
    Column() {
      Row() {
        NodeContainer(myNodeController)
          .height('100%')
          .width('100%')
        Image(this.src)
          .width('0%').height('0%')
          .onComplete(
            () => {
              performTask();
            })
      }
      .width('100%')
    }
  }
}
```

The following figures show the effect.

| Style (Font Variation, Text Shadow, and Placeholder) | Effect |
| --- | --- |
| Variable font and text shadow disabled, placeholder not used | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/j3ben3HvT1O-V9bmRScntQ/en-us_image_0000002800110176.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=1B1116FCDFA5572E5589A283EC423C09199A4B1B4D484342FA7AB7BA4AE307C9) |
| Variable font and text shadow enabled, placeholder used | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/1rS6-ufiRTqHKkV8MckiCw/en-us_image_0000002828550073.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=59EEB84FCF31049284F2550FAB865C81520621F0D00C4A3EDC919E1BA544A948) |

#### Example 3 (Vertical Alignment)

The following uses vertical alignment - center alignment as an example to describe the vertical typography feature.

```
import { NodeController, FrameNode, RenderNode, DrawContext, UIContext } from '@kit.ArkUI'
import { text } from '@kit.ArkGraphics2D'

// Create a MyRenderNode class and draw the text.
class MyRenderNode extends RenderNode {
  async draw(context: DrawContext) {
    let canvas = context.canvas;

    let myTextStyle: text.TextStyle = {
      color: {
        alpha: 255,
        red: 255,
        green: 0,
        blue: 0
      },
      fontSize: 30,
      // Enable line height scaling.
      heightOnly: true,
      // Set the line height scaling coefficient to twice the font size.
      heightScale: 2
    };

    let myParagraphStyle: text.ParagraphStyle = {
      textStyle: myTextStyle,
      // Set the vertical alignment mode to center alignment.
      verticalAlign: text.TextVerticalAlign.CENTER,
    };

    let fontCollection = text.FontCollection.getGlobalInstance();
    let paragraphBuilder = new text.ParagraphBuilder(myParagraphStyle, fontCollection);

    // Set the style to be applied to the typography text.
    paragraphBuilder.pushStyle(myTextStyle);
    // Add text.
    paragraphBuilder.addText('VerticalAlignment-center');

    // Generate a paragraph.
    let paragraph = paragraphBuilder.build();
    // Layout.
    paragraph.layoutSync(1000);
    // Draw the text.
    paragraph.paint(canvas, 0, 0);
  }
}

// Create a MyRenderNode object.
const textNode = new MyRenderNode();
// Define the pixel format of textNode.
textNode.frame = {
  x: 0,
  y: 0,
  width: 400,
  height: 600
};
textNode.pivot = { x: 0.2, y: 0.8 };
textNode.scale = { x: 1, y: 1 };

class MyNodeController extends NodeController {
  private rootNode: FrameNode | null = null;

  makeNode(uiContext: UIContext): FrameNode {
    this.rootNode = new FrameNode(uiContext);
    if (this.rootNode == null) {
      return this.rootNode;
    }
    const renderNode = this.rootNode.getRenderNode();
    if (renderNode != null) {
      renderNode.frame = {
        x: 0,
        y: 0,
        width: 10,
        height: 500
      }
      renderNode.pivot = { x: 50, y: 50 };
    }
    return this.rootNode;
  }

  addNode(node: RenderNode): void {
    if (this.rootNode == null) {
      return;
    }
    const renderNode = this.rootNode.getRenderNode();
    if (renderNode != null) {
      renderNode.appendChild(node);
    }
  }

  clearNodes(): void {
    if (this.rootNode == null) {
      return;
    }
    const renderNode = this.rootNode.getRenderNode();
    if (renderNode != null) {
      renderNode.clearChildren();
    }
  }
}

let myNodeController: MyNodeController = new MyNodeController();

async function performTask() {
  myNodeController.clearNodes();
  myNodeController.addNode(textNode);
}

@Entry
@Component
struct Font08 {
  @State src: Resource = $r('app.media.startIcon');
  build() {
    Column() {
      Row() {
        NodeContainer(myNodeController)
          .height('100%')
          .width('100%')
        Text('Test for vertical alignment')
          .onAppear(() => {
            performTask();
          })
      }
      .width('100%')
    }
  }
}
```

The following figures show the effect.

| Style (Vertical Alignment) | Effect (The black box only shows the text drawing area and is not drawn actually.) |
| --- | --- |
| Baseline alignment (default) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/p6ZPrV42TZ6PUOg-lkq3EA/en-us_image_0000002828670001.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=A20F91D66E681FFFA4DA1DE4794FBA81A88CA2C0897EB0617C52D098BA85F917) |
| Top alignment | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/B8GPK3BnQTGfCez6emLo7A/en-us_image_0000002800270114.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=71D144C192EB0707A9956F0CEE45B693E66C213B8BA9B267276D27E9864BD593) |
| Center alignment | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/ly9pij1oQECDo7fqmkDHoQ/en-us_image_0000002800110178.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=BCCB91ADB648F151D0F0B5476AA3A0EF5A80E2D0B27AC33F4956077466578B07) |
| Bottom alignment | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/QifOYtdXRLqGWuncw0WUFQ/en-us_image_0000002828550075.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=9CA88C3976282040E1EB9D6D97675EB7248DCC864CD99824C038643749D0B617) |

#### Example 4 (Superscript and Subscript)

The following uses the subscript style as an example to describe the superscript and subscript typography feature.

```
import { NodeController, FrameNode, RenderNode, DrawContext, UIContext } from '@kit.ArkUI'
import { text } from '@kit.ArkGraphics2D'

// Create a MyRenderNode class and draw the text.
class MyRenderNode extends RenderNode {
  async draw(context: DrawContext) {
    let canvas = context.canvas;

    let myTextStyle: text.TextStyle = {
      color: {
        alpha: 255,
        red: 255,
        green: 0,
        blue: 0
      },
      fontSize: 30,
    };

    let subScriptStyle: text.TextStyle = {
      color: {
        alpha: 255,
        red: 255,
        green: 0,
        blue: 0
      },
      fontSize: 30,
      // Set the subscript style.
      badgeType: text.TextBadgeType.TEXT_SUBSCRIPT
    };

    let myParagraphStyle: text.ParagraphStyle = {
      textStyle: myTextStyle,
    };

    let fontCollection = text.FontCollection.getGlobalInstance();
    let paragraphBuilder = new text.ParagraphBuilder(myParagraphStyle, fontCollection);

    // Set the style to be applied to the typography text.
    paragraphBuilder.pushStyle(myTextStyle);
    // Add text.
    paragraphBuilder.addText('The chemical formula for water: H');
    paragraphBuilder.pushStyle(subScriptStyle);
    paragraphBuilder.addText('2');
    paragraphBuilder.pushStyle(myTextStyle);
    paragraphBuilder.addText('o');

    // Generate a paragraph.
    let paragraph = paragraphBuilder.build();
    // Layout.
    paragraph.layoutSync(1000);
    // Draw the text.
    paragraph.paint(canvas, 0, 0);
  }
}

// Create a MyRenderNode object.
const textNode = new MyRenderNode();
// Define the pixel format of textNode.
textNode.frame = {
  x: 0,
  y: 0,
  width: 400,
  height: 600
};
textNode.pivot = { x: 0.2, y: 0.8 };
textNode.scale = { x: 1, y: 1 };

class MyNodeController extends NodeController {
  private rootNode: FrameNode | null = null;

  makeNode(uiContext: UIContext): FrameNode {
    this.rootNode = new FrameNode(uiContext);
    if (this.rootNode == null) {
      return this.rootNode;
    }
    const renderNode = this.rootNode.getRenderNode();
    if (renderNode != null) {
      renderNode.frame = {
        x: 0,
        y: 0,
        width: 10,
        height: 500
      }
      renderNode.pivot = { x: 50, y: 50 };
    }
    return this.rootNode;
  }

  addNode(node: RenderNode): void {
    if (this.rootNode == null) {
      return;
    }
    const renderNode = this.rootNode.getRenderNode();
    if (renderNode != null) {
      renderNode.appendChild(node);
    }
  }

  clearNodes(): void {
    if (this.rootNode == null) {
      return;
    }
    const renderNode = this.rootNode.getRenderNode();
    if (renderNode != null) {
      renderNode.clearChildren();
    }
  }
}

let myNodeController: MyNodeController = new MyNodeController();

async function performTask() {
  myNodeController.clearNodes();
  myNodeController.addNode(textNode);
}

@Entry
@Component
struct Font08 {
  @State src: Resource = $r('app.media.startIcon');
  build() {
    Column() {
      Row() {
        NodeContainer(myNodeController)
          .height('100%')
          .width('100%')
        Text('Test for superscript and subscript')
          .onAppear(() => {
            performTask();
          })
      }
    }
    .width('100%')
  }
}
```

The following figures show the effect.

| Style (Superscript and Subscript) | Effect |
| --- | --- |
| Superscript text | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/vUFyfsFzSOyh2skf_xiNpA/en-us_image_0000002828670003.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=1F6C2C0C5E8826DFAB7321F927727428FD897BFF124B5C35728BE9A3503354F4) |
| Subscript text | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/9O8uVbklTD2QWIsb3N9DHA/en-us_image_0000002800270116.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=9484CC05EFFCF0D0C9C590B7882D26B61AE16A33EDCAB731356319444897B7EE) |

#### Example 5 (High Contrast)

The following uses high contrast as an example to describe how to draw and display high-contrast text.

```
import { NodeController, FrameNode, RenderNode, DrawContext, UIContext} from '@kit.ArkUI'
import { text } from '@kit.ArkGraphics2D'

// Create a MyRenderNode class and draw the text.
class MyRenderNode extends RenderNode {
  async draw(context: DrawContext) {
    let canvas = context.canvas;

    // Enable high contrast for text rendering of your application.
    text.setTextHighContrast(text.TextHighContrast.TEXT_APP_ENABLE_HIGH_CONTRAST);

    let myTextStyle: text.TextStyle = {
      color: {
        alpha: 255,
        red: 111,
        green: 255,
        blue: 255
      },
      fontSize: 100,
    };

    let myParagraphStyle: text.ParagraphStyle = {
      textStyle: myTextStyle,
    };

    let fontCollection = text.FontCollection.getGlobalInstance();
    let paragraphBuilder = new text.ParagraphBuilder(myParagraphStyle, fontCollection);

    // Push the text style.
    paragraphBuilder.pushStyle(myTextStyle);
    // Add text.
    paragraphBuilder.addText('Hello World');

    // Generate a paragraph.
    let paragraph = paragraphBuilder.build();
    // Layout.
    paragraph.layoutSync(1250);
    // Draw the text.
    paragraph.paint(canvas, 10, 800);
  }
}

// Create a MyRenderNode object.
const textNode = new MyRenderNode();
// Define the pixel format of textNode.
textNode.frame = {
  x: 0,
  y: 0,
  width: 400,
  height: 600
};
textNode.pivot = { x: 0.2, y: 0.8 };
textNode.scale = { x: 1, y: 1 };

class MyNodeController extends NodeController {
  private rootNode: FrameNode | null = null;

  makeNode(uiContext: UIContext): FrameNode {
    this.rootNode = new FrameNode(uiContext);
    if (this.rootNode == null) {
      return this.rootNode;
    }
    const renderNode = this.rootNode.getRenderNode();
    if (renderNode != null) {
      renderNode.frame = {
        x: 0,
        y: 0,
        width: 10,
        height: 500
      };
      renderNode.pivot = { x: 0.2, y: 0.8 };
    }
    return this.rootNode;
  }

  addNode(node: RenderNode): void {
    if (this.rootNode == null) {
      return;
    }
    const renderNode = this.rootNode.getRenderNode();
    if (renderNode != null) {
      renderNode.appendChild(node);
    }
  }

  clearNodes(): void {
    if (this.rootNode == null) {
      return;
    }
    const renderNode = this.rootNode.getRenderNode();
    if (renderNode != null) {
      renderNode.clearChildren();
    }
  }
}

let myNodeController: MyNodeController = new MyNodeController();

async function performTask() {
  myNodeController.clearNodes();
  myNodeController.addNode(textNode);
}

@Entry
@Component
struct Font08 {
  build() {
    Column() {
      Row() {
        NodeContainer(myNodeController)
          .height('100%')
          .width('100%')
        Text('Test high contrast')
          .onAppear(() => {
            performTask();
          })
      }
      .width('100%')
    }
  }
}
```

The following figures show the effect.

| High Contrast | Effect |
| --- | --- |
| High contrast disabled | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/pr-OUJloTAWShztFZtWNfw/en-us_image_0000002800110180.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=34A35A16C6E44328A305084BA5C31BA50477940F90F0104C4FA3812D919E509B) |
| High contrast enabled | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/IsW-cCDGRRuWZ7ePBEvmXQ/en-us_image_0000002828550077.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=14889AC783A718F36461FB01E1EA739A940DF1E33F644FACD0D9CB9163092A2D) |

#### Example 6 (Line Height Adjustment: Method 1)

In this example, the maximum and minimum line heights are set to the same value to show the drawing effect when the line height is fixed.

```
import { NodeController, FrameNode, RenderNode, DrawContext, UIContext } from '@kit.ArkUI'
import { text } from '@kit.ArkGraphics2D'

// Create a MyRenderNode class and draw the text.
class MyRenderNode extends RenderNode {
  async draw(context: DrawContext) {
    let canvas = context.canvas;

    let myTextStyle: text.TextStyle = {
      color: {
        alpha: 255,
        red: 255,
        green: 0,
        blue: 0
      },
      fontSize: 50,
      // Set the maximum line height.
      lineHeightMaximum: 65,
      // Set the minimum line height.
      lineHeightMinimum: 65,
    };

    let myParagraphStyle: text.ParagraphStyle = {
      textStyle: myTextStyle,
    };

    let fontCollection = text.FontCollection.getGlobalInstance();
    let paragraphBuilder = new text.ParagraphBuilder(myParagraphStyle, fontCollection);

    // Set the style to be applied to the typography text.
    paragraphBuilder.pushStyle(myTextStyle);
    // Add text.
    paragraphBuilder.addText('Hello World!');

    // Generate a paragraph.
    let paragraph = paragraphBuilder.build();
    // Layout.
    paragraph.layoutSync(1000);
    // Draw the text.
    paragraph.paint(canvas, 0, 0);
  }
}

// Create a MyRenderNode object.
const textNode = new MyRenderNode()
// Define the pixel format of textNode.
textNode.frame = {
  x: 0,
  y: 0,
  width: 400,
  height: 600
}
textNode.pivot = { x: 0.2, y: 0.8 };
textNode.scale = { x: 1, y: 1 };

class MyNodeController extends NodeController {
  private rootNode: FrameNode | null = null;

  makeNode(uiContext: UIContext): FrameNode {
    this.rootNode = new FrameNode(uiContext)
    if (this.rootNode == null) {
      return this.rootNode;
    }
    const renderNode = this.rootNode.getRenderNode();
    if (renderNode != null) {
      renderNode.frame = {
        x: 0,
        y: 0,
        width: 10,
        height: 500
      }
      renderNode.pivot = { x: 50, y: 50 };
    }
    return this.rootNode;
  }

  addNode(node: RenderNode): void {
    if (this.rootNode == null) {
      return;
    }
    const renderNode = this.rootNode.getRenderNode();
    if (renderNode != null) {
      renderNode.appendChild(node);
    }
  }

  clearNodes(): void {
    if (this.rootNode == null) {
      return;
    }
    const renderNode = this.rootNode.getRenderNode()
    if (renderNode != null) {
      renderNode.clearChildren();
    }
  }
}

let myNodeController: MyNodeController = new MyNodeController();

async function performTask() {
  myNodeController.clearNodes();
  myNodeController.addNode(textNode);
}

@Entry
@Component
struct Font08 {
  @State src: Resource = $r('app.media.startIcon')
  build() {
    Column() {
      Row() {
        NodeContainer(myNodeController)
          .height('100%')
          .width('100%')
        Text('Test for line height limit')
          .onAppear(() => {
            performTask();
          })
      }
    }
    .width('100%')
  }
}
```

The following figures show the effect.

| Maximum Line Height | Minimum Line Height | Effect (The black box only shows the text drawing area and is not drawn in actual.) |
| --- | --- | --- |
| 65 | 65 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/GXu6MPI3ThW1YjyZBVvbxw/en-us_image_0000002828670005.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=3843472474E986A5A3AF456DF1B12577FC330A98A635F13328861AF60E0AC7F2) |
| 200 | 200 | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/22d-1jtHQWGx8xQklTS2OQ/en-us_image_0000002800270118.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=78F1552FF640DE96165B044F8527A4E9AF688425C4B4132D6EE2E918649F2FF1) |

#### Example 7 (Line Height Adjustment: Method 2)

The following uses line height scaling (**FontHeight**) as an example to describe how to draw and display text after the line height is adjusted.

```
import { NodeController, FrameNode, RenderNode, DrawContext, UIContext } from '@kit.ArkUI'
import { text } from '@kit.ArkGraphics2D'

// Create a MyRenderNode class and draw the text.
class MyRenderNode extends RenderNode {
  async draw(context: DrawContext) {
    let canvas = context.canvas;

    let myTextStyle: text.TextStyle = {
      color: {
        alpha: 255,
        red: 255,
        green: 0,
        blue: 0
      },
      fontSize: 50,
      // Enable line height scaling.
      heightOnly: true,
      // Set the line height scaling coefficient.
      heightScale: 1.5,
      // Set the line height scaling style.
      lineHeightStyle: text.LineHeightStyle.FONT_HEIGHT,
    };

    let myParagraphStyle: text.ParagraphStyle = {
      textStyle: myTextStyle,
    };

    let fontCollection = text.FontCollection.getGlobalInstance();
    let paragraphBuilder = new text.ParagraphBuilder(myParagraphStyle, fontCollection);

    // Set the style to be applied to the typography text.
    paragraphBuilder.pushStyle(myTextStyle);
    // Add text.
    paragraphBuilder.addText('Hello World!');

    // Generate a paragraph.
    let paragraph = paragraphBuilder.build();
    // Layout.
    paragraph.layoutSync(1000);
    // Draw the text.
    paragraph.paint(canvas, 0, 0);
  }
}

// Create a MyRenderNode object.
const textNode = new MyRenderNode();
// Define the pixel format of textNode.
textNode.frame = {
  x: 0,
  y: 0,
  width: 400,
  height: 600
}
textNode.pivot = { x: 0.2, y: 0.8 };
textNode.scale = { x: 1, y: 1 };

class MyNodeController extends NodeController {
  private rootNode: FrameNode | null = null;

  makeNode(uiContext: UIContext): FrameNode {
    this.rootNode = new FrameNode(uiContext)
    if (this.rootNode == null) {
      return this.rootNode;
    }
    const renderNode = this.rootNode.getRenderNode();
    if (renderNode != null) {
      renderNode.frame = {
        x: 0,
        y: 0,
        width: 10,
        height: 500
      };
      renderNode.pivot = { x: 50, y: 50 };
    }
    return this.rootNode;
  }

  addNode(node: RenderNode): void {
    if (this.rootNode == null) {
      return
    }
    const renderNode = this.rootNode.getRenderNode();
    if (renderNode != null) {
      renderNode.appendChild(node);
    }
  }

  clearNodes(): void {
    if (this.rootNode == null) {
      return;
    }
    const renderNode = this.rootNode.getRenderNode()
    if (renderNode != null) {
      renderNode.clearChildren();
    }
  }
}

let myNodeController: MyNodeController = new MyNodeController();

async function performTask() {
  myNodeController.clearNodes();
  myNodeController.addNode(textNode);
}

@Entry
@Component
struct Font08 {
  @State src: Resource = $r('app.media.startIcon')
  build() {
    Column() {
      Row() {
        NodeContainer(myNodeController)
          .height('100%')
          .width('100%')
        Text('Test for line height limit')
          .onAppear(() => {
            performTask();
          })
      }
    }
    .width('100%')
  }
}
```

The following figures show the effect.

| Line Height Scaling Style | Effect (The black box only shows the text drawing area and is not drawn in actual.) |
| --- | --- |
| FontSize | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/PG6MDPETR2KEc5BMGmjXxA/en-us_image_0000002800110184.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=DDA1F7B04AAB87E76F4E19AB86764669FC1928B05C3392315F50A0CAD06E8AC8) |
| FontHeight | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/iYXkhXhnQmu1HwhhAYjxtA/en-us_image_0000002828550079.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=44013F3783B22BB90CAF14DE8B995F80B82BD6D66B4F9651165EAD527B6A9605) |

#### Example 8 (Line Spacing Adjustment)

The following uses the example of disabling the paragraph ascent and descent and setting the line spacing to show how to draw and display text after line spacing is increased.

```
import { NodeController, FrameNode, RenderNode, DrawContext, UIContext } from '@kit.ArkUI'
import { text } from '@kit.ArkGraphics2D'

// Create a MyRenderNode class and draw the text.
class MyRenderNode extends RenderNode {
  async draw(context: DrawContext) {
    let canvas = context.canvas;

    let myTextStyle: text.TextStyle = {
      color: {
        alpha: 255,
        red: 255,
        green: 0,
        blue: 0
      },
      fontSize: 50,
    };

    let myParagraphStyle: text.ParagraphStyle = {
      textStyle: myTextStyle,
      // Set the line spacing.
      lineSpacing: 100,
      // Disable the ascent and descent of the paragraph.
      textHeightBehavior: text.TextHeightBehavior.DISABLE_ALL,
    };

    let fontCollection = text.FontCollection.getGlobalInstance();
    let paragraphBuilder = new text.ParagraphBuilder(myParagraphStyle, fontCollection);

    // Set the style to be applied to the typography text.
    paragraphBuilder.pushStyle(myTextStyle);
    // Add text.
    paragraphBuilder.addText('Hello World!');

    // Generate a paragraph.
    let paragraph = paragraphBuilder.build();
    // Layout.
    paragraph.layoutSync(200);
    // Draw the text.
    paragraph.paint(canvas, 0, 0);
  }
}

// Create a MyRenderNode object.
const textNode = new MyRenderNode();
// Define the pixel format of textNode.
textNode.frame = {
  x: 0,
  y: 0,
  width: 400,
  height: 600
}
textNode.pivot = { x: 0.2, y: 0.8 };
textNode.scale = { x: 1, y: 1 };

class MyNodeController extends NodeController {
  private rootNode: FrameNode | null = null;

  makeNode(uiContext: UIContext): FrameNode {
    this.rootNode = new FrameNode(uiContext);
    if (this.rootNode == null) {
      return this.rootNode
    }
    const renderNode = this.rootNode.getRenderNode();
    if (renderNode != null) {
      renderNode.frame = {
        x: 0,
        y: 0,
        width: 10,
        height: 500
      }
      renderNode.pivot = { x: 50, y: 50 };
    }
    return this.rootNode;
  }

  addNode(node: RenderNode): void {
    if (this.rootNode == null) {
      return;
    }
    const renderNode = this.rootNode.getRenderNode();
    if (renderNode != null) {
      renderNode.appendChild(node);
    }
  }

  clearNodes(): void {
    if (this.rootNode == null) {
      return;
    }
    const renderNode = this.rootNode.getRenderNode();
    if (renderNode != null) {
      renderNode.clearChildren();
    }
  }
}

let myNodeController: MyNodeController = new MyNodeController();

async function performTask() {
  myNodeController.clearNodes();
  myNodeController.addNode(textNode);
}

@Entry
@Component
struct Font08 {
  @State src: Resource = $r('app.media.startIcon')
  build() {
    Column() {
      Row() {
        NodeContainer(myNodeController)
          .height('100%')
          .width('100%')
        Text('Test for lineSpacing and height behavior')
          .onAppear(() => {
            performTask();
          })
      }
    }
    .width('100%')
  }
}
```

The following figures show the effect.

| Ascent and Descent | Effect (The black box only shows the text drawing area and is not drawn in actual.) |
| --- | --- |
| DISABLE_ALL | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/DNMWYTYIRvWuerOMCgKi1w/en-us_image_0000002828670007.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=51A963FF119F497C5F49C12472D4AD34B450B5E75544823AFBAACBEBA9093A90) |
| ALL | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/ybXvRLEQR0uAK1VBQNBBRA/en-us_image_0000002800270120.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=5878CACBB7B34EABDF6EE825C7FA934C44099462E13C8B6522A81EAA90C4A12F) |

#### Example 9 (Ellipsis Style)

The following example demonstrates the text truncation effect with the trailing ellipsis mode enabled.

```
// Set the text style, including the ellipsis string and ellipsis mode.
let myTextStyle: text.TextStyle = {
  color: {
    alpha: 255,
    red: 0,
    green: 0,
    blue: 0
  },
  fontSize: 40,
  // Set the ellipsis string.
  ellipsis: '...',
  // Set the ellipsis mode to end ellipsis.
  ellipsisMode: text.EllipsisMode.END
};
// Set the paragraph style, including the maximum number of lines.
let myParagraphStyle: text.ParagraphStyle = {
  textStyle: myTextStyle,
  // Set the maximum number of displayed lines to 2.
  maxLines: 2
};
```

The following shows the effect:

| Ellipsis Mode | Effect |
| --- | --- |
| Ellipsis disabled | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/Zaz3VJ9gTTa8cV27a7L3TA/en-us_image_0000002800110186.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=7587A7C80112E8920DC2BB56F6056C462AC3A60F5384758A3DC0ABC83B68280C) |
| Leading ellipsis enabled | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/Tkn2QVXrQpOcUyYobhnuVg/en-us_image_0000002828550081.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=81B7D2561CF9D746D9051299865FE84FEDF322C870F9ACEE03F2B6466D265767) |
| Middle ellipsis enabled | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/RzTNIKacTqCqNCL9CCMPkQ/en-us_image_0000002828670009.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=00126B211EE993C47754BC6701322CDE8EE96002FAD9F5FABD70D0E97C10251A) |
| Trailing ellipsis enabled | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/dKsTvSMgSHy6HA06oEYgoQ/en-us_image_0000002800270122.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=03D3610436BC9CDDB250EB3A870E70670B11A35AEEC7E7B0A208F3149123FBD7) |
| Multi-line leading ellipsis enabled | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/TWXMrqobRKWvjgcxFL7ebQ/en-us_image_0000002800110188.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=8F0C1FABB7555533C8A659890576D11604CEDCCDFD946ABFFCA84C18BD920C33) |
| Multi-line middle ellipsis enabled | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/8JG6EQtUSEKpfY6ez_u3EQ/en-us_image_0000002828550083.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=C3942C3F16B16E5A436A605B93E93F860B51D96D48519A7469494E15EF22D8AB) |

#### Example 10 (Text Wrapping Mode)

The following example demonstrates the impact of the BALANCED break strategy on text layout.

```
// Set the line break strategy to BALANCED.
let myParagraphStyle: text.ParagraphStyle = {
  textStyle: myTextStyle,
  // Set the line break strategy to BALANCED, so that line widths are as balanced as possible.
  breakStrategy: text.BreakStrategy.BALANCED
};
```

The following shows the effect:

| Break Strategy | Effect |
| --- | --- |
| GREEDY | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/gBU_ah6XREGCQ7G0RXplpA/en-us_image_0000002828670011.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=44442C0A3077CA94FD9DDF2DCDC5617A5DEA8A3E96AAD0AF1A17028B285BB0FA) |
| BALANCED | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/ocBnQguXTf6jFVfoWnqLyQ/en-us_image_0000002800270124.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=C3A76F7BF45E58FB19B188A81BC41F36F3181F6BB9DB7DE8D9545B00DBC63A6A) |
| HIGH_QUALITY | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/0Dx0aXebQGi5032uGpOEOg/en-us_image_0000002800110190.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=79EE32097BA3560ACCB7081D3D892A3A21132D7931B96A9F232CADC05B7375C3) |

#### Example 11 (Line-Start Punctuation Compression)

The following example demonstrates the typesetting comparison effect with line-start punctuation compression enabled.

```
// Enable line-start punctuation compression.
let myParagraphStyle: text.ParagraphStyle = {
  textStyle: myTextStyle,
  compressHeadPunctuation: true
};
```

The following shows the effect:

| Punctuation Compression Setting | Effect |
| --- | --- |
| Punctuation compression disabled | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/BEx1c4V3TniF1PI0LXGi4w/en-us_image_0000002828550085.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=BAE28276F5950AE37FD7018B83925672664F636D1D2E37DFF336DDD65FD787FD) |
| Punctuation compression enabled | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/Y82fFJNcTEiPe8jiWktiZQ/en-us_image_0000002828670013.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=CFA8D00B2D55F02257A5CB004A2DE98A6CF8EAAAB63841D10E5052D2C3582FE6) |
