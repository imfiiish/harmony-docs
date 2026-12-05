---
title: "Drawing and Displaying Simple Text (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/simple-text-arkts
fileName: simple-text-arkts
lang: en
section: "Guides and API references > Guides > Graphics > ArkGraphics 2D > Text > Text Drawing and Display"
updated: "2026-12-02 11:47:09"
---
# Drawing and Displaying Simple Text (ArkTS)

#### Overview

In a simple user interface, only a few lines of static text need to be displayed, such as the text on a label, button, menu item, or status bar. In this case, you only need to select a proper font, size, and color to complete the rendering.

#### Related Attributes

In this scenario, the following text style attributes are involved. For details, see [TextStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-graphics-text#textstyle).

- **color**: font color. The default value is white. Note that the font color must be different from the canvas color to ensure that the text can be properly displayed.
- **fontSize**: font size, in units of px. The value is a floating point number. The default value is **14.0**.

#### How to Develop

1. Obtain the canvas object through **context**.
  ```
  let canvas = context.canvas;
  ```
2. Initialize the text style. Here, set the font color to red and the font size to 100 px.
  ```
  // Initialize the text style.
  let myTextStyle: text.TextStyle = {
    // Text color.
    color: {
      alpha: 255,
      red: 255,
      green: 0,
      blue: 0
    },
    // Text size.
    fontSize: 100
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
  paragraphBuilder.addText("Hello World");
  ```
5. Layout the paragraph and draw the text.
  ```
  // Generate a paragraph.
  let paragraph = paragraphBuilder.build();
  // Layout.
  paragraph.layoutSync(1250);
  // Draw the text.
  paragraph.paint(canvas, 0, 100);
  ```

#### Effect

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d/v3/AVWebJOASROgtTXqPmJoig/en-us_image_0000002800110170.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=4287C3DBFA7E71ECEB091A33D1664699771BBEAFF5332D7C9943A553C534E9D9)
