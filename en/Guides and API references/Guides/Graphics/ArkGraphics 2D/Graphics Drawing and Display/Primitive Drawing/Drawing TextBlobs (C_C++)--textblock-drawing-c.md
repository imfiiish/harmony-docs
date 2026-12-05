---
title: "Drawing TextBlobs (C/C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/textblock-drawing-c
fileName: textblock-drawing-c
lang: en
section: "Guides and API references > Guides > Graphics > ArkGraphics 2D > Graphics Drawing and Display > Primitive Drawing"
updated: "2026-12-02 11:47:22"
---
# Drawing TextBlobs (C/C++)

#### Overview

A TextBlob is a collection of text. You can draw both a single character and a large block of text by using TextBlobs.

In addition to the basic TextBlob drawing, you can add various drawing effects to texts. Common TextBlob drawing scenarios include [text stroke](#text-stroke), [text gradient](#text-gradient), and [font fallback](#font-fallback). For more effects, see [Overview of Drawing Effects](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/drawing-effect-overview).

This topic does not involve text measurement and typography. For details about how to handle text drawing requirements, see [Introduction to Text Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/text-overview).

#### Basic TextBlob Drawing

Use the **OH_Drawing_CanvasDrawTextBlob()** API to draw a TextBlob. The API takes four parameters: **Canvas** object, **TextBlob** object, and X and Y coordinates of the left endpoint of the text baseline.

For details about the **Canvas** object, see [Obtaining a Canvas and Displaying Drawing Results (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/canvas-get-result-draw-c).

A **TextBlob** object can be created in multiple ways. For details about how to create a block, see [drawing_text_blob.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-blob-h).

The following uses the **OH_Drawing_TextBlobCreateFromString()** API as an example to create a **TextBlob** object. The API takes three parameters:

- Text string to be displayed.
- Pointer to an **OH_Drawing_Font** object. **OH_Drawing_Font** is used to set and obtain various font properties, such as font size, text style, font alignment, font rendering mode, and font stroke mode. For detailed API descriptions, see [drawing_font.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-font-h).
- Text encoding mode.

The following shows the sample code and effect:

```
// Create a font object.
OH_Drawing_Font *font = OH_Drawing_FontCreate();
// Set the font size.
OH_Drawing_FontSetTextSize(font, value100_);
// Text to be drawn.
const char *str = "Hello world";
// Create a TextBlob object.
OH_Drawing_TextBlob *textBlob =
    OH_Drawing_TextBlobCreateFromString(str, font, TEXT_ENCODING_UTF8);
// Draw the TextBlob.
OH_Drawing_CanvasDrawTextBlob(canvas, textBlob, value200_, value800_);
// Release the TextBlob object.
OH_Drawing_TextBlobDestroy(textBlob);
// Release the font object.
OH_Drawing_FontDestroy(font);
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fa/v3/Tjj4j4FFQKep2Cwi9EJfww/en-us_image_0000002800110156.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=CC844023C0A59285F5C36692E2EF4298E8A6358446FAEE8ED8FD849466EAFC4C)

#### Text Stroke

Based on the basic TextBlob drawing, you can also use the pen to implement the text stroke effect. For details, see [Stroke Effect](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/basic-drawing-effect-c#stroke-effect).

The following uses English and Chinese text strokes as examples.

#### English Text Stroke

The following shows the sample code and effect of English text strokes.

```
// Create a pen.
OH_Drawing_Pen *pen = OH_Drawing_PenCreate();
// Set anti-aliasing.
OH_Drawing_PenSetAntiAlias(pen, true);
// Set the stroke color.
OH_Drawing_PenSetColor(pen, OH_Drawing_ColorSetArgb(RGBA_MAX, RGBA_MAX, RGBA_MIN, RGBA_MIN));
// Set the stroke width to 3.
OH_Drawing_PenSetWidth(pen, 3);
// Set the stroke effect of the pen.
OH_Drawing_CanvasAttachPen(canvas, pen);
// Create a font object.
OH_Drawing_Font *font = OH_Drawing_FontCreate();
// Set the font size.
OH_Drawing_FontSetTextSize(font, value150_);
const char *str = "Hello world";
// Create a TextBlob object.
OH_Drawing_TextBlob *textBlob =
    OH_Drawing_TextBlobCreateFromString(str, font, TEXT_ENCODING_UTF8);
// Draw the TextBlob.
OH_Drawing_CanvasDrawTextBlob(canvas, textBlob, value200_, value800_);
// Remove the stroke effect.
OH_Drawing_CanvasDetachPen(canvas);
// Destroy objects.
OH_Drawing_TextBlobDestroy(textBlob);
OH_Drawing_FontDestroy(font);
OH_Drawing_PenDestroy(pen);
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/qi5gkcR4T8mnY-Lm-DO5GQ/en-us_image_0000002828550055.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=473A085F1991C8A7EBB6BE083268688B0809E1BA703E25E4C5309501A4F6A689)

#### Chinese Text Stroke

To achieve the stroke effect for Chinese text, first use a pen to outline the strokes, then apply a brush to fill the inner color and eliminate impurities and overlapping areas in the middle of the font.

The following shows the sample code and effect of Chinese text strokes.

```
// Create a brush.
OH_Drawing_Brush *brush = OH_Drawing_BrushCreate();
// Create a pen.
OH_Drawing_Pen *pen = OH_Drawing_PenCreate();
// Set anti-aliasing for the brush.
OH_Drawing_BrushSetAntiAlias(brush, true);
// Set the brush fill color.
OH_Drawing_BrushSetColor(brush, OH_Drawing_ColorSetArgb(0xFF, 0xFF, 0xFF, 0xFF));
// Set anti-aliasing for the pen.
OH_Drawing_PenSetAntiAlias(pen, true);
// Set the stroke width to 3.
OH_Drawing_PenSetWidth(pen, 3);
// Set the stroke color of the pen.
OH_Drawing_PenSetColor(pen, OH_Drawing_ColorSetArgb(0xFF, 0xFF, 0x00, 0x00));
// Set the stroke effect of the pen.
OH_Drawing_CanvasAttachPen(canvas, pen);
// Create a font object.
OH_Drawing_Font *font = OH_Drawing_FontCreate();
// Set the font size.
OH_Drawing_FontSetTextSize(font, value150_);
const char *str = "你好";
// Create a TextBlob object.
OH_Drawing_TextBlob *textBlob =
    OH_Drawing_TextBlobCreateFromString(str, font, TEXT_ENCODING_UTF8);
// Draw the TextBlob.
OH_Drawing_CanvasDrawTextBlob(canvas, textBlob, value200_, value800_);
// Remove the stroke effect.
OH_Drawing_CanvasDetachPen(canvas);
// Set the brush fill effect.
OH_Drawing_CanvasAttachBrush(canvas, brush);
OH_Drawing_CanvasDrawTextBlob(canvas, textBlob, value200_, value800_);
// Remove the brush from the canvas.
OH_Drawing_CanvasDetachBrush(canvas);

// Destroy objects.
OH_Drawing_TextBlobDestroy(textBlob);
OH_Drawing_FontDestroy(font);
OH_Drawing_PenDestroy(pen);
OH_Drawing_BrushDestroy(brush);
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/U8Qkt2riSaiKCT08RugwEQ/en-us_image_0000002828669983.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=072C80E3AD31BDD30F73C19D0E76EFB702541C0754028C6F9FEDEA2758D1CE67)

#### Text Gradient

In addition to TextBlob drawing, you can use a shader to implement the gradient effect of text. For more information about shaders, see [Shader Effect](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/complex-drawing-effect-c#shader-effect).

The following shows the sample code and effect of adding a linear gradient shader to text.

```
// Start point.
OH_Drawing_Point *startPt = OH_Drawing_PointCreate(value100_, value100_);
// End point.
OH_Drawing_Point *endPt = OH_Drawing_PointCreate(value900_, value900_);
// Color array.
uint32_t colors[] = {0xFFFFFF00, 0xFFFF0000, 0xFF0000FF};
// Relative position array.
float pos[] = {0.0f, 0.5f, 1.0f};
// Create a linear gradient shader effect.
OH_Drawing_ShaderEffect *colorShaderEffect =
    OH_Drawing_ShaderEffectCreateLinearGradient(startPt, endPt, colors, pos, 3, CLAMP);
// Create a brush object.
OH_Drawing_Brush *brush = OH_Drawing_BrushCreate();
// Set the shader effect based on the brush.
OH_Drawing_BrushSetShaderEffect(brush, colorShaderEffect);
// Set the brush fill effect.
OH_Drawing_CanvasAttachBrush(canvas, brush);
// Create a font object.
OH_Drawing_Font *font = OH_Drawing_FontCreate();
// Set the font size.
OH_Drawing_FontSetTextSize(font, value150_);
const char *str = "Hello world";
// Create a TextBlob object.
OH_Drawing_TextBlob *textBlob =
    OH_Drawing_TextBlobCreateFromString(str, font, TEXT_ENCODING_UTF8);
// Draw the TextBlob.
OH_Drawing_CanvasDrawTextBlob(canvas, textBlob, value200_, value800_);
// Cancel the fill effect.
OH_Drawing_CanvasDetachBrush(canvas);
// Destroy objects.
OH_Drawing_TextBlobDestroy(textBlob);
OH_Drawing_FontDestroy(font);
OH_Drawing_BrushDestroy(brush);
OH_Drawing_ShaderEffectDestroy(colorShaderEffect);
OH_Drawing_PointDestroy(startPt);
OH_Drawing_PointDestroy(endPt);
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/_uWohbX6QM-GIqEVhr87Ig/en-us_image_0000002800270096.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=E09FDA3F84940C3897C488053D75381209F9952565417FBAF0DF215CE8A8749E)

#### Theme Font

Theme fonts are specialized custom fonts available for use in theme applications. For details about text measurement and typography, see [Using Theme Fonts (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/theme-font-c).

The following shows the sample code and effect for setting the theme font.

```
// Create a font object.
OH_Drawing_Font *font = OH_Drawing_FontCreate();
// Set the text size.
OH_Drawing_FontSetTextSize(font, value100_);
// Set the theme font.
OH_Drawing_FontSetThemeFontFollowed(font, true);
// Text to be drawn.
const char *str = "Hello World";
// Create a TextBlob object.
OH_Drawing_TextBlob *textBlob =
    OH_Drawing_TextBlobCreateFromString(str, font, TEXT_ENCODING_UTF8);
// Draw the TextBlob.
OH_Drawing_CanvasDrawTextBlob(canvas, textBlob, value200_, value800_);
// Release the TextBlob object.
OH_Drawing_TextBlobDestroy(textBlob);
// Release the font object.
OH_Drawing_FontDestroy(font);
```

| Theme Font Not Followed | Theme Font Followed (For Reference) |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/OpiBlZh5QkGn88fp6nAmcg/en-us_image_0000002800270084.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=89E3983346FF764D1CC6842E412B04991751FC93063698772099A2E97FF97CF8) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/WDSFgZUJThOUZRkQzZjXWg/en-us_image_0000002800110148.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=7A6348B58000DCDF8C99DB196C6A0B6FA9FAA50FD975EF57A734BA7B6EE19184) |

You need to override the **onConfigurationUpdate** function in the application entry file (**EntryAbility.ets** in the default project) to respond to the theme font switching operation, ensuring that the page can be refreshed and take effect in a timely manner after the switching. For details, see [Using Theme Fonts (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/theme-font-c).

#### Single-Character Drawing

Single-character drawing is a refined technology for controlling text rendering. Compared with TextBlob drawing, single-character drawing has the following advantages: The font degradation mechanism is used. If a character cannot be displayed in the current font, the system automatically uses the system font to draw the character, improving compatibility with special characters and avoiding character loss. In addition, single-character drawing supports character-by-character configuration of font features (such as ligatures and alternates) to meet complex typography requirements for better user experience. For details about the APIs, see [drawing_canvas.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-canvas-h#oh_drawing_canvasdrawsinglecharacter).

Basic scenario: drawing characters without font features

In common text rendering scenarios where font features are not required, you can use **OH_Drawing_CanvasDrawSingleCharacter** to draw a single character and use **OH_Drawing_FontMeasureSingleCharacter** to measure the width of a single character. The sample code and effect are as follows:

```
// Create a font object.
OH_Drawing_Font *font = OH_Drawing_FontCreate();
// Set the text size.
OH_Drawing_FontSetTextSize(font, value100_);
float startX = 100;
float startY = 100;
int strLen = 5;
const char* str = "Hello";
for (int i = 0; i < strLen; ++i) {
    // Draw a single character.
    OH_Drawing_CanvasDrawSingleCharacter(canvas, &str[i], font, startX, startY);
    float textWidth = 0.f;
    // Measure the width of a single character.
    OH_Drawing_FontMeasureSingleCharacter(font, &str[i], &textWidth);
    startX += textWidth;
}
// Release the font object.
OH_Drawing_FontDestroy(font);
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/4X-9JIMfSTSE5I8l5LBbOQ/en-us_image_0000002828550047.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=B302E04E585C95ACB92130B2A7C16EBC47C472D89A4B80BADC930398F728CAC7)

Advanced scenario: drawing characters with font features

In text rendering scenarios where font features are required, you can use **OH_Drawing_CanvasDrawSingleCharacterWithFeatures** to draw a single character and use **OH_Drawing_FontMeasureSingleCharacterWithFeatures** to measure the width of a single character. The sample code and effect are as follows:

```
// Create a font object.
OH_Drawing_Font *font = OH_Drawing_FontCreate();
// Set the text size.
OH_Drawing_FontSetTextSize(font, value100_);
// Create a font feature object.
OH_Drawing_FontFeatures* features = OH_Drawing_FontFeaturesCreate();
OH_Drawing_FontFeaturesAddFeature(features, "frac", 1);
float startX = 100;
float startY = 100;
int strLen = 5;
const char* str = "a2+b2";
for (int i = 0; i < strLen; ++i) {
    // Draw a single character.
    OH_Drawing_CanvasDrawSingleCharacterWithFeatures(canvas, &str[i], font, startX, startY, features);
    float textWidth = 0.f;
    // Measure the width of a single character.
    OH_Drawing_FontMeasureSingleCharacterWithFeatures(font, &str[i], features, &textWidth);
    startX += textWidth;
}
// Release the font feature object.
OH_Drawing_FontFeaturesDestroy(features);
// Release the font object.
OH_Drawing_FontDestroy(font);
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/dsEioX2OT1CQypKTFnXLVQ/en-us_image_0000002828669975.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=03B1E8C07111991B875F09048B14F8751253F86A306580255F0B4048A17067BF)

If OH_Drawing_CanvasDrawSingleCharacterWithFeatures and OH_Drawing_FontMeasureSingleCharacter are used together, or OH_Drawing_CanvasDrawSingleCharacter and OH_Drawing_FontMeasureSingleCharacterWithFeatures are used together, font drawing may overlap.

#### Font Fallback

The specified font may not cover all characters in the text. For example, a font containing only Latin characters cannot display Chinese or Arabic characters. If you draw text directly with this font, unsupported characters cannot be displayed correctly. Font fallback automatically finds system fonts that support these characters, maintaining a consistent font style while displaying the complete text. You do not need to determine character coverage or specify separate fonts for different languages. If no system font supports a character, that character still cannot be displayed correctly.

Use the APIs in this section when character coverage matters or when text contains multiple languages. [Single-Character Drawing](#single-character-drawing) also supports font fallback for character-by-character rendering. This section covers font fallback for TextBlob creation, glyph conversion, and text width measurement. For API details, see [drawing_text_blob.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-blob-h) and [drawing_font.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-font-h).

Font fallback is supported since API version 26.0.1.

#### Font Fallback for TextBlob Drawing

If the specified font does not cover all characters in the text, use [OH_Drawing_TextBlobCreateFromTextWithFallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-blob-h#oh_drawing_textblobcreatefromtextwithfallback), [OH_Drawing_TextBlobCreateFromPosTextWithFallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-blob-h#oh_drawing_textblobcreatefrompostextwithfallback) or [OH_Drawing_TextBlobCreateFromStringWithFallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-blob-h#oh_drawing_textblobcreatefromstringwithfallback) to create TextBlobs with font fallback. These APIs automatically find fallback system fonts for unsupported characters and group the text by font to create an array of TextBlobs. Draw all TextBlobs at the same coordinate origin to display the complete text.

The main steps are as follows: create a typeface and a font and set the typeface; call a fallback API to obtain a TextBlob array; draw every TextBlob at the same coordinate origin; and release the TextBlob array resources.

The following example uses [OH_Drawing_TextBlobCreateFromStringWithFallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-blob-h#oh_drawing_textblobcreatefromstringwithfallback) to create a TextBlob array with font fallback from a string and draw it:

```
// Create a typeface from a file.
OH_Drawing_Typeface *typeface = OH_Drawing_TypefaceCreateFromFile(
    "/system/fonts/NotoSansArmenian[wdth,wght].ttf", 0);
// Create a font object.
OH_Drawing_Font *font = OH_Drawing_FontCreate();
// Set the typeface for the font.
OH_Drawing_FontSetTypeface(font, typeface);
// Set the font size.
OH_Drawing_FontSetTextSize(font, value100_);
// Text to draw.
const char *str = "Hello世界";
// Declare output parameters.
OH_Drawing_TextBlob **textBlobs = nullptr;
uint32_t textBlobsCount = 0;
// Create a TextBlob array with font fallback.
OH_Drawing_TextBlobCreateFromStringWithFallback(str, font, TEXT_ENCODING_UTF8,
    &textBlobs, &textBlobsCount);
// Draw each TextBlob in the array at the same origin.
for (uint32_t i = 0; i < textBlobsCount; i++) {
    OH_Drawing_CanvasDrawTextBlob(canvas, textBlobs[i], value200_, value800_);
}
// Destroy the TextBlob array.
OH_Drawing_TextBlobsArrayDestroy(textBlobs, textBlobsCount);
// Release the font object.
OH_Drawing_FontDestroy(font);
// Release the typeface object.
OH_Drawing_TypefaceDestroy(typeface);
```

| Without fallback: OH_Drawing_TextBlobCreateFromString() | With fallback: OH_Drawing_TextBlobCreateFromStringWithFallback() |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/86/v3/UvB4oR9UTuKpwNjGHQxJRQ/en-us_image_0000002800110158.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=52C617E959291F8ECFADB1C47DCC0E97E2A383A6A63802F4B734D8D20223F5DB) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/riHppfV_Q3SfKrWsHk5veA/en-us_image_0000002828550057.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=CD873D58BDFE7EDD3684A064AF90C5665A66BB6E4F850F25A7F900C0B7B984A0) |

The following example uses [OH_Drawing_TextBlobCreateFromTextWithFallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-blob-h#oh_drawing_textblobcreatefromtextwithfallback) to create a TextBlob array with font fallback from text and draw it:

```
// Create a typeface from a file.
OH_Drawing_Typeface *typeface = OH_Drawing_TypefaceCreateFromFile(
    "/system/fonts/NotoSansArmenian[wdth,wght].ttf", 0);
// Create a font object.
OH_Drawing_Font *font = OH_Drawing_FontCreate();
// Set the typeface for the font.
OH_Drawing_FontSetTypeface(font, typeface);
// Set the font size.
OH_Drawing_FontSetTextSize(font, value100_);
// Text to draw.
const char *text = "Hello世界";
uint32_t byteLength = strlen(text);
// Declare output parameters.
OH_Drawing_TextBlob **textBlobs = nullptr;
uint32_t textBlobsCount = 0;
// Create a TextBlob array with font fallback.
OH_Drawing_TextBlobCreateFromTextWithFallback(text, byteLength, font, TEXT_ENCODING_UTF8,
    &textBlobs, &textBlobsCount);
// Draw each TextBlob in the array.
for (uint32_t i = 0; i < textBlobsCount; i++) {
    OH_Drawing_CanvasDrawTextBlob(canvas, textBlobs[i], value200_, value800_);
}
// Destroy the TextBlob array.
OH_Drawing_TextBlobsArrayDestroy(textBlobs, textBlobsCount);
// Release the font object.
OH_Drawing_FontDestroy(font);
// Release the typeface object.
OH_Drawing_TypefaceDestroy(typeface);
```

| Without fallback: OH_Drawing_TextBlobCreateFromText() | With fallback: OH_Drawing_TextBlobCreateFromTextWithFallback() |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/ADgFeSVWSg6wHru61a8HTQ/en-us_image_0000002828669985.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=418BD351F1484C2B25C9204430D211CD5E4776598D9C2FE39C176FF776A9CD36) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/ZcMQMzBaRnuYHmY3Bc90XQ/en-us_image_0000002800270098.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=8119E02EAC454D08B380D095D342AD1E8F1929E90A8A04F857034C7E56784351) |

The following example uses [OH_Drawing_TextBlobCreateFromPosTextWithFallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-blob-h#oh_drawing_textblobcreatefrompostextwithfallback) to create a TextBlob array with font fallback from text and an array of coordinates and draw it:

```
// Create a typeface from a file.
OH_Drawing_Typeface *typeface = OH_Drawing_TypefaceCreateFromFile(
    "/system/fonts/NotoSansArmenian[wdth,wght].ttf", 0);
// Create a font object.
OH_Drawing_Font *font = OH_Drawing_FontCreate();
// Set the typeface for the font.
OH_Drawing_FontSetTypeface(font, typeface);
// Set the font size.
OH_Drawing_FontSetTextSize(font, value100_);
// Text to draw.
const char *text = "Hello世界";
uint32_t byteLength = strlen(text);
// Obtain the glyph count.
int glyphCount = OH_Drawing_FontCountText(font, text, byteLength, TEXT_ENCODING_UTF8);
// Check the glyph count to avoid allocating an invalid amount of memory.
if (glyphCount <= 0) {
    SAMPLE_LOGE("DrawTextBlobPosTextFallback: glyphCount is invalid");
    OH_Drawing_FontDestroy(font);
    OH_Drawing_TypefaceDestroy(typeface);
    return;
}
// Specify the coordinates of each character.
OH_Drawing_Point2D *points = new OH_Drawing_Point2D[glyphCount];
float xOffset = 0;
for (int i = 0; i < glyphCount; i++) {
    points[i].x = value200_ + xOffset;
    points[i].y = value800_;
    xOffset += value100_;
}
// Declare output parameters.
OH_Drawing_TextBlob **textBlobs = nullptr;
uint32_t textBlobsCount = 0;
// Create a TextBlob array with font fallback.
OH_Drawing_TextBlobCreateFromPosTextWithFallback(text, byteLength, points, font,
    TEXT_ENCODING_UTF8, &textBlobs, &textBlobsCount);
// Draw each TextBlob in the array.
for (uint32_t i = 0; i < textBlobsCount; i++) {
    OH_Drawing_CanvasDrawTextBlob(canvas, textBlobs[i], 0, 0);
}
// Destroy the TextBlob array.
OH_Drawing_TextBlobsArrayDestroy(textBlobs, textBlobsCount);
// Release the coordinate array.
delete[] points;
// Release the font object.
OH_Drawing_FontDestroy(font);
// Release the typeface object.
OH_Drawing_TypefaceDestroy(typeface);
```

| Without fallback: OH_Drawing_TextBlobCreateFromPosText() | With fallback: OH_Drawing_TextBlobCreateFromPosTextWithFallback() |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/VJ-9kpEkSOG9izeGirkubA/en-us_image_0000002800110160.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=5AEE9B81C66B124E06FE0FB41D8FCF95EDE7526697FBE1BFB3924D397411BBFF) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/kt3PnEycSTib-JkkcyPgxg/en-us_image_0000002828550059.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=FFB569E816004695FDA10A3CB2B92B11FACB557C58B773D30D9CAE4031C5CA80) |

Release TextBlob arrays and other resources promptly by calling the corresponding destruction APIs to avoid memory leaks. For details, see [drawing_text_blob.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-text-blob-h).

#### Font Fallback for Glyph Conversion and Text Width Measurement

To convert text to glyphs for drawing or measure its actual width after font fallback, use the font fallback glyph conversion API [OH_Drawing_FontTextToGlyphsWithFallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-font-h#oh_drawing_fonttexttoglyphswithfallback) and text width measurement APIs [OH_Drawing_FontMeasureTextWithFallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-font-h#oh_drawing_fontmeasuretextwithfallback) and [OH_Drawing_FontMeasureTextWithBrushOrPenWithFallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-font-h#oh_drawing_fontmeasuretextwithbrushorpenwithfallback).

Use [OH_Drawing_FontTextToGlyphsWithFallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-font-h#oh_drawing_fonttexttoglyphswithfallback) to convert text to glyph information, automatically grouped by fallback font. Set the corresponding font for each group, calculate positions based on glyph widths, and draw the glyphs with [OH_Drawing_CanvasDrawGlyphs()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-canvas-h#oh_drawing_canvasdrawglyphs). The following is an example:

```
// Create a font object.
OH_Drawing_Font *font = OH_Drawing_FontCreate();
// Set the font size.
OH_Drawing_FontSetTextSize(font, value100_);
// Text to convert.
const char *text = "Hello世界";
uint32_t byteLength = strlen(text);
// Declare output parameters.
OH_Drawing_TypefaceFallbackInfo *fallbackInfos = nullptr;
uint32_t infosCount = 0;
// Convert text to glyph indices with font fallback.
OH_Drawing_FontTextToGlyphsWithFallback(font, text, byteLength, TEXT_ENCODING_UTF8,
    &fallbackInfos, &infosCount);
// Iterate over the fallback information. Each element contains glyph IDs for the same typeface.
float xOffset = 0;
for (uint32_t i = 0; i < infosCount; i++) {
    uint32_t glyphCount = fallbackInfos[i].glyphCount;
    // Set the typeface for this fallback group.
    OH_Drawing_FontSetTypeface(font, fallbackInfos[i].typeface);
    // Convert the uint16_t glyphIds to an int array.
    int *intGlyphIds = new int[glyphCount];
    for (uint32_t j = 0; j < glyphCount; j++) {
        intGlyphIds[j] = fallbackInfos[i].glyphIds[j];
    }
    // Specify the coordinates of each glyph.
    OH_Drawing_Point2D *positions = new OH_Drawing_Point2D[glyphCount];
    for (uint32_t j = 0; j < glyphCount; j++) {
        positions[j].x = value200_ + xOffset;
        positions[j].y = value800_;
        xOffset += value100_;
    }
    // Draw the glyph array.
    OH_Drawing_CanvasDrawGlyphs(canvas, intGlyphIds, glyphCount, 0,
        positions, glyphCount, 0, glyphCount, font);
    delete[] intGlyphIds;
    delete[] positions;
}
// Release the fallback information array.
OH_Drawing_FontTypefaceFallbackInfoDestroy(fallbackInfos, infosCount);
// Release the typeface object.
OH_Drawing_FontDestroy(font);
```

| Without fallback: OH_Drawing_FontTextToGlyphs() | With fallback: OH_Drawing_FontTextToGlyphsWithFallback() |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/0CExhdNnQw-bRxxzyv3jTw/en-us_image_0000002828669987.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=CED03DE65C2EA5741A9A5479E211FF677A43A1A425ACA2152C668AFEB524BEDE) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/e4viO0tfQVScUK1rrmIGGA/en-us_image_0000002800270100.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=BF03E850B24EF10C905E39FFABE38EDC6E55F2C3B76B5E8598E10337A18E137B) |

The following example uses [OH_Drawing_FontMeasureTextWithFallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-font-h#oh_drawing_fontmeasuretextwithfallback) to measure the actual text width and bounding box after font fallback and draw the text and bounding box:

```
// Create a font object.
OH_Drawing_Font *font = OH_Drawing_FontCreate();
// Set the font size.
OH_Drawing_FontSetTextSize(font, value100_);
// Text to measure.
const char *text = "Hello世界";
uint32_t byteLength = strlen(text);
// Create a rectangle to receive the bounding box.
OH_Drawing_Rect *bounds = OH_Drawing_RectCreate(0, 0, 0, 0);
float textWidth = 0;
// Measure the text width with font fallback.
OH_Drawing_FontMeasureTextWithFallback(font, text, byteLength, TEXT_ENCODING_UTF8,
    bounds, &textWidth);
SAMPLE_LOGI("DrawFontMeasureTextFallback: textWidth = %{public}f, bounds left = %{public}f, "
    "top = %{public}f, right = %{public}f, bottom = %{public}f",
    textWidth, OH_Drawing_RectGetLeft(bounds), OH_Drawing_RectGetTop(bounds),
    OH_Drawing_RectGetRight(bounds), OH_Drawing_RectGetBottom(bounds));
// Starting position for text drawing.
float startX = value200_;
float startY = value800_;
// Create a TextBlob array with font fallback and draw the text.
OH_Drawing_TextBlob **textBlobs = nullptr;
uint32_t textBlobsCount = 0;
OH_Drawing_TextBlobCreateFromStringWithFallback(text, font, TEXT_ENCODING_UTF8,
    &textBlobs, &textBlobsCount);
SAMPLE_LOGI("DrawFontMeasureTextFallback: textBlobsCount = %{public}u", textBlobsCount);
for (uint32_t i = 0; i < textBlobsCount; i++) {
    OH_Drawing_CanvasDrawTextBlob(canvas, textBlobs[i], startX, startY);
}
OH_Drawing_TextBlobsArrayDestroy(textBlobs, textBlobsCount);
// Obtain bounding box coordinates and translate them to the text drawing origin.
float left = OH_Drawing_RectGetLeft(bounds) + startX;
float top = OH_Drawing_RectGetTop(bounds) + startY;
float right = OH_Drawing_RectGetRight(bounds) + startX;
float bottom = OH_Drawing_RectGetBottom(bounds) + startY;
// Create a pen to draw the bounding box.
OH_Drawing_Pen *pen = OH_Drawing_PenCreate();
OH_Drawing_PenSetAntiAlias(pen, true);
OH_Drawing_PenSetColor(pen, OH_Drawing_ColorSetArgb(RGBA_MAX, RGBA_MAX, RGBA_MIN, RGBA_MIN));
OH_Drawing_CanvasAttachPen(canvas, pen);
// Draw the bounding box rectangle.
OH_Drawing_Rect *measureBounds = OH_Drawing_RectCreate(left, top, right, bottom);
OH_Drawing_CanvasDrawRect(canvas, measureBounds);
OH_Drawing_CanvasDetachPen(canvas);
// Destroy the objects.
OH_Drawing_RectDestroy(measureBounds);
OH_Drawing_PenDestroy(pen);
// Release the rectangle.
OH_Drawing_RectDestroy(bounds);
// Release the typeface object.
OH_Drawing_FontDestroy(font);
```

The following example uses [OH_Drawing_FontMeasureTextWithBrushOrPenWithFallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-font-h#oh_drawing_fontmeasuretextwithbrushorpenwithfallback) with a brush or pen to measure the actual text width and bounding box after font fallback and draw the text and bounding box:

```
// Create a font object.
OH_Drawing_Font *font = OH_Drawing_FontCreate();
// Set the font size.
OH_Drawing_FontSetTextSize(font, value100_);
// Text to measure.
const char *text = "Hello世界";
uint32_t byteLength = strlen(text);
// Create a brush.
OH_Drawing_Brush *brush = OH_Drawing_BrushCreate();
OH_Drawing_BrushSetAntiAlias(brush, true);
OH_Drawing_BrushSetColor(brush, OH_Drawing_ColorSetArgb(RGBA_MAX, RGBA_MAX, RGBA_MIN, RGBA_MIN));
// Create a pen.
OH_Drawing_Pen *pen = OH_Drawing_PenCreate();
OH_Drawing_PenSetAntiAlias(pen, true);
OH_Drawing_PenSetColor(pen, OH_Drawing_ColorSetArgb(RGBA_MAX, RGBA_MAX, 0x00, 0x00));
// Starting position for text drawing.
float startX = value200_;
float startY = value800_;
// Set the brush fill effect and draw the text.
OH_Drawing_CanvasAttachBrush(canvas, brush);
OH_Drawing_TextBlob **textBlobs = nullptr;
uint32_t textBlobsCount = 0;
OH_Drawing_TextBlobCreateFromStringWithFallback(text, font, TEXT_ENCODING_UTF8,
    &textBlobs, &textBlobsCount);
SAMPLE_LOGI("DrawFontMeasureTextWithBrushOrPenFallback: textBlobsCount = %{public}u",
    textBlobsCount);
for (uint32_t i = 0; i < textBlobsCount; i++) {
    OH_Drawing_CanvasDrawTextBlob(canvas, textBlobs[i], startX, startY);
}
OH_Drawing_TextBlobsArrayDestroy(textBlobs, textBlobsCount);
OH_Drawing_CanvasDetachBrush(canvas);
// Create a rectangle to receive the bounding box.
OH_Drawing_Rect *bounds = OH_Drawing_RectCreate(0, 0, 0, 0);
float textWidth = 0;
// Measure the text width with a brush and font fallback (brush and pen cannot both be passed).
OH_Drawing_FontMeasureTextWithBrushOrPenWithFallback(font, text, byteLength,
    TEXT_ENCODING_UTF8, brush, nullptr, bounds, &textWidth);
SAMPLE_LOGI("DrawFontMeasureTextWithBrushOrPenFallback: textWidth = %{public}f, bounds left = "
    "%{public}f, top = %{public}f, right = %{public}f, bottom = %{public}f",
    textWidth, OH_Drawing_RectGetLeft(bounds), OH_Drawing_RectGetTop(bounds),
    OH_Drawing_RectGetRight(bounds), OH_Drawing_RectGetBottom(bounds));
// Obtain bounding box coordinates and translate them to the text drawing origin.
float left = OH_Drawing_RectGetLeft(bounds) + startX;
float top = OH_Drawing_RectGetTop(bounds) + startY;
float right = OH_Drawing_RectGetRight(bounds) + startX;
float bottom = OH_Drawing_RectGetBottom(bounds) + startY;
// Set the pen stroke effect and draw the bounding box rectangle.
OH_Drawing_CanvasAttachPen(canvas, pen);
OH_Drawing_Rect *measureBounds = OH_Drawing_RectCreate(left, top, right, bottom);
OH_Drawing_CanvasDrawRect(canvas, measureBounds);
OH_Drawing_CanvasDetachPen(canvas);
// Destroy the objects.
OH_Drawing_RectDestroy(measureBounds);
OH_Drawing_PenDestroy(pen);
// Release the rectangle.
OH_Drawing_RectDestroy(bounds);
// Release the brush.
OH_Drawing_BrushDestroy(brush);
// Release the typeface object.
OH_Drawing_FontDestroy(font);
```

#### Sample Code

- Drawing (C/C++)
