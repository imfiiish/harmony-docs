---
title: "Class (TextBlob)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-textblob
fileName: arkts-apis-graphics-drawing-textblob
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > ArkTS APIs > @ohos.graphics.drawing (Drawing Module)"
updated: "2026-12-02 11:53:44"
---
# Class (TextBlob)

TextBlob is a block of text composed of one or more characters with the same typeface. It supports creating a glyph collection through text, strings, RunBuffer, and other methods, and is suitable for scenarios that require batch rendering of text or obtaining the bounding box of text.

- The initial APIs of this module are supported since API version 11. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- This module uses the physical pixel unit, px.
- The module operates under a single-threaded model. The caller needs to manage thread safety and context state transitions.

#### Modules to Import

```
import { drawing } from '@kit.ArkGraphics2D';
```

#### makeFromPosText12+

static makeFromPosText(text: string, len: number, points: common2D.Point[], font: Font): TextBlob

Creates a TextBlob object using text, where the coordinates of each glyph are determined by the corresponding coordinate information in points.

**System capability**: SystemCapability.Graphics.Drawing

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| text | string | Yes | Content to be used for drawing the text blob. |
| len | number | Yes | Number of glyphs, which is an integer obtained from [countText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-font#counttext12). |
| points | [common2D.Point](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-graphics-common2d#point12)[] | Yes | Array of points, which are used to specify the coordinates of each font. The array length must be the same as the value of **len**. |
| font | [Font](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-font) | Yes | **Font** object. |

**Returns**

| Type | Description |
| --- | --- |
| [TextBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-textblob) | TextBlob object created from text and coordinate information, for subsequent glyph drawing. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types. |

**Example**

```
import { RenderNode, DrawContext } from '@kit.ArkUI';
import { drawing, common2D } from '@kit.ArkGraphics2D';

class DrawingRenderNode extends RenderNode {
  draw(context : DrawContext) {
    const canvas = context.canvas;
    let text : string = 'makeFromPosText';
    let font : drawing.Font = new drawing.Font();
    font.setSize(100);
    let length = font.countText(text);
    let points : common2D.Point[] = [];
    for (let i = 0; i !== length; ++i) {
      points.push({ x: i * 35, y: i * 35 });
    }
    let textBlob : drawing.TextBlob = drawing.TextBlob.makeFromPosText(text, points.length, points, font);
    canvas.drawTextBlob(textBlob, 100, 100);
  }
}
```

#### makeFromPosTextWithFallback

static makeFromPosTextWithFallback(text: string, len: number, points: common2D.Point[], font: Font): Array<TextBlob>

Creates a group of TextBlob objects from text, with font fallback support. If the font of the current typeface does not support certain characters in the text (no corresponding glyphs), the system automatically searches for a fallback font that supports these characters and uses the glyph indices of the fallback font. If no fallback font is found, the notdef placeholder glyph of the current typeface font is still used. Each consecutive glyph segment that uses the same font (the current font or a fallback font) creates a corresponding TextBlob object. The coordinate of each glyph is determined by the corresponding coordinate information in points.

**Since:** 26.0.1

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Graphics.Drawing

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| text | string | Yes | Content to be used for drawing the text blob. |
| len | number | Yes | Number of glyphs, obtained by [countText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-font#counttext12). This parameter is an integer. If a floating-point number is passed in, it is rounded down. |
| points | [common2D.Point](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-graphics-common2d#point12)[] | Yes | Array of points, which are used to specify the coordinates of each font. The array length must be the same as the value of **len**. |
| font | [Font](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-font) | Yes | **Font** object. |

**Return value**

| Type | Description |
| --- | --- |
| Array<[TextBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-textblob)> | Returns an array of TextBlob objects created from the text and coordinate information. |

**Error codes**

For details about the following error code, see [Drawing and Display Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-drawing).

| ID | Error Message |
| --- | --- |
| 25900001 | Parameter error. Possible causes: Incorrect parameter range. |

**Example**

```
import { RenderNode, DrawContext } from '@kit.ArkUI';
import { drawing, common2D } from '@kit.ArkGraphics2D';

class DrawingRenderNode extends RenderNode {
  draw(context : DrawContext) {
    const canvas = context.canvas;
    let text : string = 'makeFromPosText';
    let font : drawing.Font = new drawing.Font();
    font.setSize(100);
    let length = font.countText(text);
    let points : common2D.Point[] = [];
    for (let i = 0; i !== length; ++i) {
      points.push({ x: i * 35, y: i * 35 });
    }
    let textBlobs : Array<drawing.TextBlob> = drawing.TextBlob.makeFromPosTextWithFallback(text, points.length, points, font);
    for (let blob of textBlobs) {
      canvas.drawTextBlob(blob, 100, 100);
    }
  }
}
```

#### uniqueID12+

uniqueID(): number

Obtains the unique non-zero identifier of this TextBlob object.

**System capability**: SystemCapability.Graphics.Drawing

**Returns**

| Type | Description |
| --- | --- |
| number | Unique, non-zero identifier of this **TextBlob** object. |

**Example**

```
import { drawing } from '@kit.ArkGraphics2D';

let text : string = 'TextBlobUniqueId';
let font : drawing.Font = new drawing.Font();
font.setSize(100);
let textBlob = drawing.TextBlob.makeFromString(text, font, drawing.TextEncoding.TEXT_ENCODING_UTF8);
let id = textBlob.uniqueID();
console.info('uniqueID---------------' + id);
```

#### makeFromString

static makeFromString(text: string, font: Font, encoding?: TextEncoding): TextBlob

Creates a TextBlob object using a string value based on the specified encoding type and font.

**System capability**: SystemCapability.Graphics.Drawing

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| text | string | Yes | Content to be used for drawing the text blob. |
| font | [Font](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-font) | Yes | **Font** object. |
| encoding | [TextEncoding](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-e#textencoding) | No | Encoding type. The default value is **TEXT_ENCODING_UTF8**. Currently, only **TEXT_ENCODING_UTF8** takes effect, and other encoding types are treated as **TEXT_ENCODING_UTF8**. |

**Returns**

| Type | Description |
| --- | --- |
| [TextBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-textblob) | TextBlob object for subsequent glyph drawing. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types. |

**Example**

```
import { RenderNode, DrawContext } from '@kit.ArkUI';
import { drawing } from '@kit.ArkGraphics2D';

class DrawingRenderNode extends RenderNode {
  draw(context : DrawContext) {
    const canvas = context.canvas;
    const brush = new drawing.Brush();
    brush.setColor({ alpha: 255, red: 255, green: 0, blue: 0 });
    const font = new drawing.Font();
    font.setSize(20);
    const textBlob = drawing.TextBlob.makeFromString("drawing", font, drawing.TextEncoding.TEXT_ENCODING_UTF8);
    canvas.attachBrush(brush);
    canvas.drawTextBlob(textBlob, 20, 20);
    canvas.detachBrush();
  }
}
```

#### makeFromStringWithFallback

static makeFromStringWithFallback(text: string, font: Font): Array<TextBlob>

Creates a group of TextBlob objects from a string, with font fallback support. If the current typeface's font does not support certain characters in the text (no corresponding glyph), the system automatically searches for a fallback font that supports the character and uses the fallback font's glyph index. If no fallback font is found, the notdef placeholder glyph of the current typeface's font is still used. Each consecutive glyph segment that uses the same font (the current font or a fallback font) creates a corresponding TextBlob object.

**Since:** 26.0.1

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Graphics.Drawing

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| text | string | Yes | Content to be used for drawing the text blob. |
| font | [Font](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-font) | Yes | **Font** object. |

**Return value**

| Type | Description |
| --- | --- |
| Array<[TextBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-textblob)> | Returns the array of created TextBlob objects. |

**Error codes**

For details about the following error code, see [Drawing and Display Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-drawing).

| ID | Error Message |
| --- | --- |
| 25900001 | Parameter error. Possible causes: Incorrect parameter range. |

**Example**

```
import { RenderNode, DrawContext } from '@kit.ArkUI';
import { drawing } from '@kit.ArkGraphics2D';

class DrawingRenderNode extends RenderNode {
  draw(context : DrawContext) {
    const canvas = context.canvas;
    const brush = new drawing.Brush();
    brush.setColor({ alpha: 255, red: 255, green: 0, blue: 0 });
    const font = new drawing.Font();
    font.setSize(20);
    const textBlobs = drawing.TextBlob.makeFromStringWithFallback("drawing", font);
    canvas.attachBrush(brush);
    for (let blob of textBlobs) {
      canvas.drawTextBlob(blob, 20, 20);
    }
    canvas.detachBrush();
  }
}
```

#### makeFromRunBuffer

static makeFromRunBuffer(pos: Array<TextBlobRunBuffer>, font: Font, bounds?: common2D.Rect): TextBlob

Creates a **TextBlob** object based on the **RunBuffer** information.

**System capability**: SystemCapability.Graphics.Drawing

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| pos | Array<[TextBlobRunBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-i#textblobrunbuffer)> | Yes | Array of TextBlobRunBuffer objects, each containing glyph ID and position coordinate information. |
| font | [Font](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-font) | Yes | **Font** object. |
| bounds | [common2D.Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-graphics-common2d#rect) | No | Rectangular area of the text bounding box. If not set, no bounding box is preset. |

**Returns**

| Type | Description |
| --- | --- |
| [TextBlob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-textblob) | TextBlob object created based on RunBuffer, used for subsequent glyph drawing. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types. |

**Example**

```
import { RenderNode, DrawContext } from '@kit.ArkUI';
import { common2D, drawing } from '@kit.ArkGraphics2D';

class DrawingRenderNode extends RenderNode {
  draw(context : DrawContext) {
    const canvas = context.canvas;
    const font = new drawing.Font();
    font.setSize(20);
    let runBuffer : Array<drawing.TextBlobRunBuffer> = [
      { glyph: 65, positionX: 0, positionY: 0 },
      { glyph: 227, positionX: 14.9, positionY: 0 },
      { glyph: 283, positionX: 25.84, positionY: 0 },
      { glyph: 283, positionX: 30.62, positionY: 0 },
      { glyph: 299, positionX: 35.4, positionY: 0 }
    ];
    const textBlob = drawing.TextBlob.makeFromRunBuffer(runBuffer, font, null);
    const brush = new drawing.Brush();
    brush.setColor({alpha: 255, red: 255, green: 0, blue: 0});
    canvas.attachBrush(brush);
    canvas.drawTextBlob(textBlob, 20, 20);
    canvas.detachBrush();
  }
}
```

#### bounds

bounds(): common2D.Rect

Obtains the rectangular bounding box of the text blob.

**System capability**: SystemCapability.Graphics.Drawing

**Returns**

| Type | Description |
| --- | --- |
| [common2D.Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-graphics-common2d#rect) | The rectangular area of the text bounding box. Returns undefined if the acquisition fails. |

**Example**

```
import { common2D, drawing } from '@kit.ArkGraphics2D';

const font = new drawing.Font();
font.setSize(20);
const textBlob = drawing.TextBlob.makeFromString("drawing", font, drawing.TextEncoding.TEXT_ENCODING_UTF8);
let bounds = textBlob.bounds();
```
