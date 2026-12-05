---
title: "Class (Lattice)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-lattice
fileName: arkts-apis-graphics-drawing-lattice
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > ArkTS APIs > @ohos.graphics.drawing (Drawing Module)"
updated: "2026-12-02 11:53:42"
---
# Class (Lattice)

Rectangular grid object. This object is used to divide an image into rectangular grids. It supports fixing specified grid areas, scaling the remaining grids to implement local stretching, customizing grid drawing types, filling grids with colors, and specifying the drawing boundary rectangle. After a Lattice object is created, it must be used together with the [Canvas.drawImageLattice](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-canvas#drawimagelattice18) method to implement local stretching drawing of an image.

- The initial APIs of this module are supported since API version 11. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this class are supported since API version 12.
- This module uses the physical pixel unit, px.
- This module operates under a single-threaded model. The caller needs to manage thread safety and context state transitions.

#### Modules to Import

```
import { drawing } from '@kit.ArkGraphics2D';
```

#### createImageLattice12+

static createImageLattice(xDivs: Array<number>, yDivs: Array<number>, fXCount: number, fYCount: number, fBounds?: common2D.Rect | null, fRectTypes?: Array<RectType> | null, fColors?: Array<common2D.Color> | null): Lattice

Creates a rectangular grid object. Divides the image into rectangular grids. The grids on both even columns and even rows are fixed. If the target grid is large enough, these fixed grids are drawn at their original size, and the remaining grids are scaled to fit the remaining space. If the target grid is too small to hold these fixed grids, all fixed grids are scaled down proportionally to fit the target grid.

**System capability**: SystemCapability.Graphics.Drawing

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| xDivs | Array<number> | Yes | Array of X coordinate values used to divide the image. The unit is physical pixel (px). Array elements must be integers. If a decimal is passed, the decimal part will be directly discarded and converted to an integer. |
| yDivs | Array<number> | Yes | Array of Y coordinate values used to divide the image. The unit is physical pixel (px). Array elements must be integers. If a decimal is passed, the decimal part will be directly discarded and converted to an integer. |
| fXCount | number | Yes | The number of elements in the X coordinate value array, which must be consistent with the length of the xDivs array. Based on functional and performance considerations, the value range is [0, 5]. |
| fYCount | number | Yes | The number of elements in the Y coordinate value array, which must be consistent with the length of the yDivs array. Based on functional and performance considerations, the value range is [0, 5]. |
| fBounds | [common2D.Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-graphics-common2d#rect) \| null | No | The original boundary rectangle to be drawn. Pass in this parameter when only a partial area of the image needs to be drawn. When not passed, defaults to the original image rectangle size. The rectangle parameters must be integers, and the unit is physical pixel (px). If the rectangle parameters are decimals, the decimal part will be directly discarded and converted to an integer. |
| fRectTypes | Array<[RectType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-e#recttype12)> \| null | No | An array of the fill rectangular grid type, used to specify the drawing type of each rectangular grid. Defaults to empty. If set, the size must be (fXCount + 1) * (fYCount + 1). |
| fColors | Array<[common2D.Color](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-graphics-common2d#color)> \| null | No | The color array for filling the grids, used to specify the fill color for each grid cell. After setting, the corresponding grid area will be filled with the specified color in solid color, replacing the original image content. When not passed, defaults to empty (grids do not use custom color fill, and the original image content is retained). If set, the size must be (fXCount + 1) * (fYCount + 1). |

**Returns**

| Type | Description |
| --- | --- |
| [Lattice](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-lattice) | Returns the created rectangular grid object. This object can be passed to the drawing interface to achieve partial stretching of the image — fixed grids retain their original size, and the remaining grids adaptively scale to fill the remaining space. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error.Possible causes:1.Mandatory parameters are left unspecified;2.Incorrect parameter types;3.Parameter verification failed. |

**Example**

```
import { RenderNode, DrawContext } from '@kit.ArkUI';
import { drawing } from '@kit.ArkGraphics2D';

class DrawingRenderNode extends RenderNode {
  draw(context: DrawContext) {
    let xDivs: Array<number> = [1, 2, 4];
    let yDivs: Array<number> = [1, 2, 4];
    let lattice = drawing.Lattice.createImageLattice(xDivs, yDivs, 3, 3); // The image is divided into lattices of (3 + 1) x (3 + 1). The blue rectangles in the figure below are fixed lattices.
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/3aOoJk2XQjGQ6f0xCEWdQQ/en-us_image_0000002800112328.png?HW-CC-KV=V1&HW-CC-Date=20261205T130627Z&HW-CC-Expire=31536000000&HW-CC-Sign=9F2CB91F9F40C0E6B3721E4BF7F38B78DBA9A3D6B71FCCA823020AEAD128E344)

#### createImageLattice18+

static createImageLattice(xDivs: Array<number>, yDivs: Array<number>, fXCount: number, fYCount: number, fBounds?: common2D.Rect | null, fRectTypes?: Array<RectType> | null, fColors?: Array<number> | null): Lattice

Creates a rectangular grid object. Divides the image into rectangular grids. The grids on both even columns and even rows are fixed. If the target grid is large enough, these fixed grids are drawn at their original size, and the remaining grids are scaled to fit the remaining space. If the target grid is too small to hold these fixed grids, all fixed grids are scaled down proportionally to fit the target grid.

**System capability**: SystemCapability.Graphics.Drawing

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| xDivs | Array<number> | Yes | Array of X coordinate values used to divide the image. The unit is physical pixel (px). Array elements must be integers. If a decimal is passed, the decimal part will be directly discarded and converted to an integer. |
| yDivs | Array<number> | Yes | Array of Y coordinate values used to divide the image. The unit is physical pixel (px). Array elements must be integers. If a decimal is passed, the decimal part will be directly discarded and converted to an integer. |
| fXCount | number | Yes | Number of elements in the X coordinate value array, which must be consistent with the length of the xDivs array. Based on functional and performance considerations, the value range is [0, 5]. |
| fYCount | number | Yes | Number of elements in the Y coordinate value array, which must be consistent with the length of the yDivs array. Based on functional and performance considerations, the value range is [0, 5]. |
| fBounds | [common2D.Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-graphics-common2d#rect) \| null | No | The original boundary rectangle to be drawn. Pass in this parameter when only a partial area of the image needs to be drawn. When not passed, defaults to the original image rectangle size. The rectangle parameters must be integers, and the unit is physical pixel (px). If the rectangle parameters are decimals, the decimal part will be directly discarded and converted to an integer. |
| fRectTypes | Array<[RectType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-e#recttype12)> \| null | No | An array of the fill rectangular grid type, used to specify the drawing type of each rectangular grid. Defaults to empty. If set, the size must be (fXCount + 1) * (fYCount + 1). |
| fColors | Array<number> \| null | No | The color array for filling the grids, used to specify the fill color for each grid cell. After setting, the corresponding grid area will be filled with the specified color in solid color, replacing the original image content. The color is represented by a 32-bit unsigned integer in hexadecimal ARGB format, with a value range of [0, 4294967295]. When not passed, defaults to empty (grids do not use custom color fill, and the original image content is retained). If set, the size must be (fXCount + 1) * (fYCount + 1). |

**Returns**

| Type | Description |
| --- | --- |
| [Lattice](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-lattice) | Returns the created rectangular grid object. This object can be passed to the drawing interface to achieve partial stretching of the image—fixed grids retain their original size, and the remaining grids adaptively scale to fill the remaining space. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error.Possible causes:1.Mandatory parameters are left unspecified;2.Incorrect parameter types;3.Parameter verification failed. |

**Example**

```
import { RenderNode, DrawContext } from '@kit.ArkUI';
import { drawing } from '@kit.ArkGraphics2D';

class DrawingRenderNode extends RenderNode {
  draw(context: DrawContext) {
    let xDivs: Array<number> = [1, 2, 4];
    let yDivs: Array<number> = [1, 2, 4];
    let colorArray: Array<number> = [0xffffffff, 0x44444444, 0x99999999, 0xffffffff, 0x44444444, 0x99999999, 0xffffffff, 0x44444444, 0x99999999, 0x44444444, 0x99999999, 0xffffffff, 0x44444444, 0x99999999, 0xffffffff, 0x44444444];
    let lattice = drawing.Lattice.createImageLattice(xDivs, yDivs, 3, 3, null, null, colorArray);
  }
}
```
