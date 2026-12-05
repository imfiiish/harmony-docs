---
title: "Registering and Using Custom Fonts (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/custom-font-arkts
fileName: custom-font-arkts
lang: en
section: "Guides and API references > Guides > Graphics > ArkGraphics 2D > Text > Font Management"
updated: "2026-12-02 11:47:12"
---
# Registering and Using Custom Fonts (ArkTS)

#### When to Use

A custom font is a font that you create or select based on app requirements, typically used to achieve a specific text style or meet unique design requirements. When an app needs to use specific text styles and character sets, you can register and use a custom font for text rendering.

#### Implementation Process

**Custom font registration** refers to the process of registering font files (such as .ttf and .otf files) from app resources with the system, so that the app can use these fonts for text rendering. During registration, the font files are registered with the system font library through font management APIs for subsequent use in the app.

**Custom font usage** refers to explicitly specifying a registered custom font for text rendering in the app. You can select a specific text style (such as regular, bold, or italic) as needed and apply it to UI elements, text controls, or other text display areas to meet design requirements and provide visual consistency.

#### Available APIs

The following table lists the commonly used APIs for custom font registration and usage. For detailed API descriptions, see [@ohos.graphics.text (Text Module)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-graphics-text).

| Name | Description |
| --- | --- |
| loadFontSync(name: string, path: string \| Resource): void | Synchronous API. Registers a custom font by using the file corresponding to the path, with **name** as the alias for subsequent use. **Note:** Ensure that the custom font has been registered before it is used. In scenarios where strict performance is not required, using the synchronous API is recommended. |
| loadFont(name: string, path: string \| Resource): Promise<void> | Registers the corresponding font using the specified alias and file path. This API uses a promise to return the result. This API is supported since API version 14. |
| unloadFontSync(name: string): void | Synchronous API. Unregisters the font with the specified alias. This API is supported since API version 20. |
| unloadFont(name: string): Promise<void> | Unregisters the corresponding font using the specified alias. This API uses a promise to return the result. This API is supported since API version 20. |

#### How to Develop

1. Import the dependent modules.
  ```
  import { NodeController, FrameNode, RenderNode, DrawContext } from '@kit.ArkUI'
  import { UIContext } from '@kit.ArkUI'
  import { text } from '@kit.ArkGraphics2D'
  ```
2. Obtain the global font collection instance.
  ```
  // Obtain the global font collection instance.
  let fontCollection = text.FontCollection.getGlobalInstance()
  const familyName = "myFamilyName"
  ```
3. Register the custom font. There are two methods:
  ```
  // Register the custom font.
  // Method 1: The /system/fonts/NotoSansMalayalamUI-SemiBold.ttf file is only an example path. Use the actual file path based on your application.
  fontCollection.loadFontSync(familyName, 'file:///system/fonts/NotoSansMalayalamUI-SemiBold.ttf')
  // Method 2: Ensure that the custom font file myFontFile.ttf has been placed in the entry/src/main/resources/rawfile directory of the application project.
  // fontCollection.loadFontSync(familyName, $rawfile('myFontFile.ttf'))
  ```
4. Use the custom font.
  ```
  // Use the custom font.
  let myFontFamily: Array<string> = [familyName] // If a custom font has been registered, enter the font family name of the custom font.
  // Set the text style.
  let myTextStyle: text.TextStyle = {
    color: {
      alpha: 255,
      red: 255,
      green: 0,
      blue: 0
    },
    fontSize: 30,
    // Add the available custom font to the text style.
    fontFamilies: myFontFamily
  };
  ```
5. Create a paragraph style, and use the font manager instance to construct a ParagraphBuilder instance.
  ```
  // Create a paragraph style object to set the typographic style.
  let myParagraphStyle: text.ParagraphStyle = {
    textStyle: myTextStyle,
    align: text.TextAlign.JUSTIFY,
    wordBreak: text.WordBreak.NORMAL
  };
  // Create a paragraph builder.
  let paragraphBuilder = new text.ParagraphBuilder(myParagraphStyle, fontCollection)
  ```
6. Generate the paragraph.
  ```
  // Set the text style in the paragraph builder.
  paragraphBuilder.pushStyle(myTextStyle);
  // Set the text content in the paragraph builder.
  paragraphBuilder.addText("Custom font test");
  // Generate a paragraph using the paragraph builder.
  let paragraph = paragraphBuilder.build();
  ```
7. To unregister a custom font, call the unloadFontSync API.
  ```
  // Unregister the custom font.
  fontCollection.unloadFontSync(familyName)
  // After unregistration, refresh the node that uses this fontCollection.
  newNode.invalidate()
  ```

#### Effect Demonstration

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/t1Zt2Te8QaW-CTR_4N90Rg/en-us_image_0000002828550063.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=C8231F56C56B53D2DC000135E56FE8C3153666D555F40AE82BC5881222924E82)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/Y2LVIqzvQoe4SG04EWpBFQ/en-us_image_0000002828669991.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=C7A3FEF3B4983BB9285784EA164B218C8EC65FAD983434C36DD339E4A01B1FB7)
