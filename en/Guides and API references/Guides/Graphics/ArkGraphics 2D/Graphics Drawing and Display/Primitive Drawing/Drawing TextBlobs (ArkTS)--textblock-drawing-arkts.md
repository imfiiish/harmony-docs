---
title: "Drawing TextBlobs (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/textblock-drawing-arkts
fileName: textblock-drawing-arkts
lang: en
section: "Guides and API references > Guides > Graphics > ArkGraphics 2D > Graphics Drawing and Display > Primitive Drawing"
updated: "2026-12-02 11:47:17"
---
# Drawing TextBlobs (ArkTS)

#### Overview

A TextBlob is a collection of text. You can draw both a single character and a large block of text by using TextBlobs.

In addition to the basic TextBlob drawing, you can add various drawing effects to texts. Common TextBlob drawing scenarios include [text stroke](#text-stroke), [text gradient](#text-gradient), and [font fallback](#font-fallback). For more effects, see [Overview of Drawing Effects](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/drawing-effect-overview).

This topic does not involve text measurement and typography. For details about how to handle text drawing requirements, see [Introduction to Text Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/text-overview).

#### Basic TextBlob Drawing

Canvas draws TextBlobs using **drawTextBlob()**. This function takes three parameters: a **TextBlob** object, and the X and Y coordinates of the left end point of the text baseline.

For details about the **Canvas** object, see [Obtaining a Canvas and Displaying Drawing Results (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/canvas-get-result-draw-arkts).

A **TextBlob** object can be created in multiple ways. For details about how to create a block and how to use the API, see [TextBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-textblob).

The following uses the **makeFromString()** API as an example to create a **TextBlob** object. The API takes three parameters:

- String text to be displayed.
- **font** object, which is used to set and obtain various font attributes, such as the font size, text style, font alignment mode, font rendering mode, and font stroke mode. For details about the APIs, see [Font](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-font).
- Text encoding mode. The following modes are supported:
  - TEXT_ENCODING_UTF8: One byte is used to indicate UTF-8 or ASCII characters.
  - TEXT_ENCODING_UTF16: Two bytes are used to indicate most Unicode characters.
  - TEXT_ENCODING_UTF32: Four bytes are used to indicate all Unicode characters.
  - TEXT_ENCODING_GLYPH_ID: Two bytes are used to indicate the glyph index.

The sample code and effect are as follows:

```
// Create a font object.
const font = new drawing.Font();
// Set the font size.
font.setSize(100);
// Create a TextBlob object.
const textBlob = drawing.TextBlob.makeFromString('Hello world', font, drawing.TextEncoding.TEXT_ENCODING_UTF8);
// Draw the TextBlob.
canvas.drawTextBlob(textBlob, VALUE_200, VALUE_300);
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/66NEOuvTTLuNHymysPWgGw/en-us_image_0000002800270082.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=640DC7D7C77FECE9C2E049B54E6006179E895DFDA92AD9CDA5D33F27BCC404C3)

#### Text Stroke

Based on the basic TextBlob drawing, you can also use the brush to implement the text stroke effect. For details, see [Stroke Effect](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/basic-drawing-effect-arkts#stroke-effect).

The following uses English and Chinese text strokes as examples.

#### English Text Stroke

The following shows the sample code and effect of English text strokes.

```
// Create a pen.
let pen = new drawing.Pen();
// Set anti-aliasing.
pen.setAntiAlias(true);
// Set the stroke width.
pen.setStrokeWidth(3.0);
// Set the stroke color.
pen.setColor(0xFF, 0xFF, 0x00, 0x00);
// Create a font object.
const font = new drawing.Font();
// Set the font size.
font.setSize(100);
// Add the pen stroke effect.
canvas.attachPen(pen);
// Create a TextBlob object.
const textBlob = drawing.TextBlob.makeFromString('Hello world', font, drawing.TextEncoding.TEXT_ENCODING_UTF8);
// Draw the TextBlob.
canvas.drawTextBlob(textBlob, VALUE_200, VALUE_300);
// Remove the stroke effect.
canvas.detachPen();
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/-ymQmHK2RYm04sy_pN_5QQ/en-us_image_0000002800110146.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=7BA5DE9F91605C93E94FD4336E4C5BF4C53CA72543EBD541EF249BBBD811BA5B)

#### Chinese Text Stroke

To achieve the stroke effect for Chinese text, first use a pen to outline the strokes, then apply a brush to fill the inner color and eliminate impurities and overlapping areas in the middle of the font.

The following shows the sample code and effect of Chinese text strokes.

```
// Create a brush.
let brush = new drawing.Brush();
// Create a pen.
let pen = new drawing.Pen();
// Set anti-aliasing.
brush.setAntiAlias(true);
// Set the fill color.
brush.setColor(0xFF, 0xFF, 0xFF, 0xFF);

pen.setAntiAlias(true);
// Set the stroke width.
pen.setStrokeWidth(3.0);
// Set the stroke color.
pen.setColor(0xFF, 0xFF, 0x00, 0x00);

// Create a font object.
const font = new drawing.Font();
// Set the font size.
font.setSize(100);
// Add the pen stroke effect.
canvas.attachPen(pen);
// Create a TextBlob object.
const textBlob = drawing.TextBlob.makeFromString(STROKE_SAMPLE, font, drawing.TextEncoding.TEXT_ENCODING_UTF8);
// Draw the TextBlob.
canvas.drawTextBlob(textBlob, VALUE_200,  VALUE_300);
// Remove the stroke effect.
canvas.detachPen();

canvas.attachBrush(brush);
canvas.drawTextBlob(textBlob, VALUE_200, VALUE_300);
canvas.detachBrush();
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/zh72yy8yR2uldGj3Nc-X1A/en-us_image_0000002828550045.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=52F1EA654158B50E213B4FFAFE843BE2C036252D9D5C1B6DC27779394C83BDCA)

#### Text Gradient

In addition to TextBlob drawing, you can use a shader to implement the gradient effect of text. For more information about shaders, see [Shader Effect](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/complex-drawing-effect-arkts#shader-effect).

The following shows the sample code and effect of adding a linear gradient shader to text.

```
let startPt: common2D.Point = { x: VALUE_100, y: VALUE_100 };
let endPt: common2D.Point = { x: VALUE_900, y: VALUE_900 };
let colors = [0xFFFFFF00, 0xFFFF0000, 0xFF0000FF];
// Create a linear gradient shader.
let shaderEffect = drawing.ShaderEffect.createLinearGradient(startPt, endPt, colors, drawing.TileMode.CLAMP);
// Create a brush.
let brush = new drawing.Brush();
// Set the shader.
brush.setShaderEffect(shaderEffect);
// Add the brush fill effect.
canvas.attachBrush(brush);
// Create a font.
const font = new drawing.Font();
// Set the font size.
font.setSize(VALUE_200);
// Create a TextBlob.
const textBlob = drawing.TextBlob.makeFromString('Hello world', font, drawing.TextEncoding.TEXT_ENCODING_UTF8);
// Draw the TextBlob.
canvas.drawTextBlob(textBlob, VALUE_100, VALUE_300);
// Remove the fill effect.
canvas.detachBrush();
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/CHcb9ak7T8WH6LN5nUVnkw/en-us_image_0000002828669973.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=5935459E60B1266AFA314734B984040511D3719DE0DCE5652088A2C65CA9EEB8)

#### Theme Font

Theme fonts are specialized custom fonts available for use in theme applications. For details about text measurement and typography, see [Using Theme Fonts (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/theme-font-arkts).

The following shows the sample code and effect for setting the theme font.

```
// Create a font object.
const font = new drawing.Font();
// Set the text size.
font.setSize(100);
// Set the theme font.
font.setThemeFontFollowed(true);
// Create a TextBlob object.
const textBlob = drawing.TextBlob.makeFromString('Hello World', font, drawing.TextEncoding.TEXT_ENCODING_UTF8);
// Draw the TextBlob.
canvas.drawTextBlob(textBlob, VALUE_200, VALUE_300);
```

| Theme Font Not Followed | Theme Font Followed (For Reference) |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9/v3/vAVMrniDR620ha4jBEnNUQ/en-us_image_0000002800270084.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=32E961B33F1547A4158FFBD608783085257ED465048DF4A1D8639A04AD64BACC) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/16ozYuyHQNKxNB-c5q0Q_Q/en-us_image_0000002800110148.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=260FF69D02EB494754A58A890FD29B3E1C898364A5AC2A6AD925F5DD21CC38E3) |

You need to override the **onConfigurationUpdate** function in the application entry file (**EntryAbility.ets** in the default project) to respond to the theme font switching operation, ensuring that the page can be refreshed and take effect in a timely manner after the switching. For details, see [Using Theme Fonts (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/theme-font-arkts).

#### Single-Character Drawing

Single character drawing is a fine-grained control technique for text rendering in graphics rendering. Compared with TextBlob drawing, its core advantage lies in leveraging the font fallback mechanism: when the current font cannot display a certain character, it automatically falls back to the system font to render the character, improving compatibility with special characters and preventing missing characters. Additionally, single character drawing supports configuring font features (such as ligatures and alternative glyphs) on a per-character basis, meeting complex typography requirements and enhancing user experience. For detailed API information, see [drawSingleCharacter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-canvas#drawsinglecharacter12).

Basic scenario: drawing characters without font features

In common text rendering scenarios where font features are not required, you can use **drawSingleCharacter** to draw a single character and use **measureSingleCharacter** to measure the width of a single character. The sample code and effect are as follows:

```
// Create a font object.
const font = new drawing.Font();
// Set the text size.
font.setSize(100);
let startX = 100;
let startY = 100;
let text = ['H', 'e', 'l', 'l', 'o'];
for (let s of text) {
  // Draw a single character.
  canvas.drawSingleCharacter(s, font, startX, startY);
  // Measure the width of a single character.
  let textWidth = font.measureSingleCharacter(s);
  startX += textWidth;
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/n-VkZC4oQg2x2L5Bzhd3qg/en-us_image_0000002828550047.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=9AFB96EB06FC3620DEC1682B1B8A085319585E5EADA84A141EE39FE51EBA19A8)

Advanced scenario: drawing characters with font features

In text rendering scenarios where font features are required, you can use **drawSingleCharacterWithFeatures** to draw a single character and use **measureSingleCharacterWithFeatures** to measure the width of a single character. The sample code and effect are as follows:

```
// Create a font object.
const font = new drawing.Font();
// Set the text size.
font.setSize(100);
let startX = 100;
let startY = 100;
let text = ['a', '2', '+', 'b', '2'];
// Create an array of font feature objects.
let fontFeatures: drawing.FontFeature[] = [{name: 'frac', value: 1}];
for (let s of text) {
  // Draw a single character.
  canvas.drawSingleCharacterWithFeatures(s, font, startX, startY, fontFeatures);
  // Measure the width of a single character.
  let textWidth = font.measureSingleCharacterWithFeatures(s, fontFeatures);
  startX += textWidth;
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/gZhR3-oERQmRxeJIlesbww/en-us_image_0000002828669975.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=08846F4F3C1008C535BEBB64EE62154C32D97E5D4595585ACF2B3A039BC09211)

If drawSingleCharacterWithFeatures and measureSingleCharacter are used together, or drawSingleCharacter and measureSingleCharacterWithFeatures are used together, font drawing may overlap.

#### Font Fallback

The specified font may not cover all characters in the text. For example, a font containing only Latin characters cannot display Chinese or Arabic characters. If you draw text directly with this font, unsupported characters cannot be displayed correctly. Font fallback automatically finds system fonts that support these characters, maintaining a consistent font style while displaying the complete text. You do not need to determine character coverage or specify separate fonts for different languages. If no system font supports a character, that character still cannot be displayed correctly.

Use the APIs in this section when character coverage matters or when text contains multiple languages. [Single-Character Drawing](#single-character-drawing) also supports font fallback for character-by-character rendering. This section covers font fallback for TextBlob creation, glyph conversion, and text width measurement. For API details, see [TextBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-textblob) and [Font](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-font).

Font fallback is supported since API version 26.0.1.

#### Font Fallback for TextBlob Drawing

If the specified font does not cover all characters in the text, use [makeFromStringWithFallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-textblob#makefromstringwithfallback) or [makeFromPosTextWithFallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-textblob#makefrompostextwithfallback) to create TextBlobs with font fallback. These APIs automatically find fallback system fonts for unsupported characters and group the text by font to create an array of TextBlobs. Draw all TextBlobs at the same coordinate origin to display the complete text.

The main steps are as follows: create a font and set its typeface; prepare the text; call a fallback API to obtain a TextBlob array; and draw every TextBlob at the same origin.

The following example uses [makeFromStringWithFallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-textblob#makefromstringwithfallback) to create a TextBlob array with font fallback from a string and draw it:

```
// Create a font object.
const font = new drawing.Font();
// Create a typeface object.
const myTypeface = drawing.Typeface.makeFromFile('/system/fonts/NotoSansArmenian[wdth,wght].ttf');
// Set the typeface for the font.
font.setTypeface(myTypeface);
// Set the font size.
font.setSize(VALUE_100);
// Create a TextBlob array with font fallback.
const textBlobs = drawing.TextBlob.makeFromStringWithFallback('Hello世界', font);
// Draw each TextBlob in the array at the same origin.
for (let textBlob of textBlobs) {
  canvas.drawTextBlob(textBlob, VALUE_200, VALUE_300);
}
```

| Without fallback: makeFromString() | With fallback: makeFromStringWithFallback() |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/HWAg90prRiaLKv8CSMb4DQ/en-us_image_0000002800270088.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=07D7FF192373B6972166C4CA799CA0633F5D824AE4BD2CF9783E96BFB60B3585) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/Pd2hhR6SRd6q8vxXB5zPtQ/en-us_image_0000002800110150.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=464C2BDACD4649ABE371B935B90A3DFB9E9CC02FB762ED56094097246D93B9ED) |

The following example uses [makeFromPosTextWithFallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-textblob#makefrompostextwithfallback) to create a TextBlob array with font fallback from text and an array of coordinates and draw it:

```
// Create a font object.
const font = new drawing.Font();
// Create a typeface object.
const myTypeface = drawing.Typeface.makeFromFile('/system/fonts/NotoSansArmenian[wdth,wght].ttf');
// Set the typeface for the font.
font.setTypeface(myTypeface);
// Set the font size.
font.setSize(VALUE_100);
// Text to draw.
const text = 'Hello世界';
// Obtain the glyph count.
const glyphCount = font.countText(text);
// Specify the coordinates of each character.
let points: common2D.Point[] = [];
let xOffset = 0;
for (let i = 0; i < glyphCount; i++) {
  points.push({ x: VALUE_200 + xOffset, y: VALUE_300 });
  xOffset += 60;
}
// Create a TextBlob array with font fallback.
const textBlobs = drawing.TextBlob.makeFromPosTextWithFallback(text, glyphCount, points, font);
// Draw each TextBlob in the array.
for (let textBlob of textBlobs) {
  canvas.drawTextBlob(textBlob, 0, 0);
}
```

| Without fallback: makeFromPosText() | With fallback: makeFromPosTextWithFallback() |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/b5bjdCsdQhyIBXyDn_26qA/en-us_image_0000002828550049.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=89E28E1F94AF13AB3AB616F953AED0480395F0C09F5B0BE4F58F161FAE873E95) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/7gg8wx_CTC2QKco1QoQVAQ/en-us_image_0000002828669977.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=74D697DE36EB74FE83F9496296EC9B9B65BA188904F5F3622782BC645C1AD0AE) |

#### Font Fallback for Glyph Conversion and Text Width Measurement

To convert text to glyphs for drawing or measure its actual width after font fallback, use the font fallback glyph conversion API [textToGlyphsWithFallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-font#texttoglyphswithfallback) and text width measurement API [measureTextWithFallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-font#measuretextwithfallback).

Use [textToGlyphsWithFallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-font#texttoglyphswithfallback) to convert text to glyph information, automatically grouped by fallback font. Set the corresponding font for each group, calculate positions based on glyph widths, and draw the glyphs with [drawGlyphs()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-canvas#drawglyphs). The following is an example:

```
// Create a font object.
const font = new drawing.Font();
// Create a typeface object.
const myTypeface = drawing.Typeface.makeFromFile('/system/fonts/NotoSansArmenian[wdth,wght].ttf');
// Set the typeface for the font.
font.setTypeface(myTypeface);
// Set the font size.
font.setSize(VALUE_100);
// Text to convert.
const text = 'Hello世界';
// Obtain the glyph count.
const glyphCount = font.countText(text);
// Convert text to glyph indices with font fallback.
const fallbackInfos = font.textToGlyphsWithFallback(text, glyphCount);
// Use drawGlyphs to draw glyphs grouped by fallback font.
let xOffset = 0;
// Iterate over the fallback information. Each element contains glyph IDs for the same typeface.
for (let info of fallbackInfos) {
  // info.typeface is the matched typeface.
  // info.glyphIds contains the glyph IDs for this typeface.
  font.setTypeface(info.typeface);
  let positions: common2D.Point[] = [];
  let glyphWidths = font.getWidths(info.glyphIds);
  for (let j = 0; j < info.glyphIds.length; j++) {
    positions.push({ x: VALUE_200 + xOffset, y: VALUE_300 });
    xOffset += glyphWidths[j];
  }
  canvas.drawGlyphs(info.glyphIds, 0, positions, 0, info.glyphIds.length, font);
}
```

| Without fallback: textToGlyphs() | With fallback: textToGlyphsWithFallback() |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/boVzWJnkTHiMeQr9SMXiyA/en-us_image_0000002800270090.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=675B8E759841F04266C69FFF73EC2A8440469BE4391C8AE42B7111951013F986) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/T-R_5aluThKb4DHQ6WOGfw/en-us_image_0000002800110152.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=358E963A4EF4EFE3B2844FA898918D1BB65D119A56B7504D435A0C30BFF041BF) |

The following example uses [measureTextWithFallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-font#measuretextwithfallback) to measure the actual text width after font fallback:

```
// Create a font object.
const font = new drawing.Font();
// Create a typeface object.
const myTypeface = drawing.Typeface.makeFromFile('/system/fonts/NotoSansArmenian[wdth,wght].ttf');
// Set the typeface for the font.
font.setTypeface(myTypeface);
// Set the font size.
font.setSize(VALUE_100);
// Text to measure.
const text = 'Hello世界';
// Measure the text width with font fallback.
const textWidth = font.measureTextWithFallback(text, drawing.TextEncoding.TEXT_ENCODING_UTF8);
console.info('textWidth: ' + textWidth);
```

#### Sample Code

- Drawing (ArkTS)
