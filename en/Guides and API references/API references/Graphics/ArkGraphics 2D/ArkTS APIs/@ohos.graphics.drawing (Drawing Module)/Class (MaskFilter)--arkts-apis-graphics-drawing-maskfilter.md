---
title: "Class (MaskFilter)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-maskfilter
fileName: arkts-apis-graphics-drawing-maskfilter
lang: en
section: "Guides and API references > API references > Graphics > ArkGraphics 2D > ArkTS APIs > @ohos.graphics.drawing (Drawing Module)"
updated: "2026-12-02 11:53:42"
---
# Class (MaskFilter)

Implements a mask filter.

- The initial APIs of this module are supported since API version 11. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this class are supported since API version 12.
- This module uses the physical pixel unit, px.
- This module operates under a single-threaded model. The caller needs to manage thread safety and context state transitions.

#### Modules to Import

```
import { drawing } from '@kit.ArkGraphics2D';
```

#### createBlurMaskFilter12+

static createBlurMaskFilter(blurType: BlurType, sigma: number): MaskFilter

Creates a mask filter with a blur effect.

**System capability**: SystemCapability.Graphics.Drawing

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| blurType | [BlurType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-e#blurtype12) | Yes | Blur type. |
| sigma | number | Yes | Standard deviation of the Gaussian blur. It must be a floating point number greater than 0. The unit is physical pixel px. |

**Returns**

| Type | Description |
| --- | --- |
| [MaskFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-maskfilter) | **Maskfilter** object created. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error.Possible causes:1.Mandatory parameters are left unspecified;2.Incorrect parameter types;3.Parameter verification failed. |

**Example**

```
import { RenderNode } from '@kit.ArkUI';
import { drawing } from '@kit.ArkGraphics2D';

class DrawingRenderNode extends RenderNode {
  draw(context : DrawContext) {
    const canvas = context.canvas;
    let maskFilter = drawing.MaskFilter.createBlurMaskFilter(drawing.BlurType.OUTER, 10);
  }
}
```
