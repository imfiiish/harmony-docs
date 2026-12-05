---
title: "Canvas Operations and State Processing (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/canvas-operation-state-arkts
fileName: canvas-operation-state-arkts
lang: en
section: "Guides and API references > Guides > Graphics > ArkGraphics 2D > Graphics Drawing and Display > Canvas Operations and State Processing"
updated: "2026-12-02 11:47:09"
---
# Canvas Operations and State Processing (ArkTS)

#### Overview

After a canvas is created or obtained, you can further perform canvas operations and state processing on it. Canvas operations are optional and can be used as needed for your scenario. Canvas operations must be performed before subsequent drawing; otherwise, they will not take effect.

Common canvas operations are as follows:

- Clipping
- Matrix transformation, such as translation, scaling, and rotation
- State saving and restoration

For details about more canvas operations and API parameters, see [drawing.Canvas](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-canvas).

#### Clipping

Clipping is a common operation in graphics processing. It is performed on the canvas and can be used to restrict the drawing region. The corresponding effect is displayed only after the clipping operation is performed before drawing.

The following clipping operations are supported:

- Clipping a rectangle
- Clipping a rounded rectangle
- Clipping a custom path
- Clipping a region

#### Available APIs

The following table lists the APIs for clipping. For details, see [drawing.Canvas](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-canvas).

| API | Description |
| --- | --- |
| clipRect(rect: common2D.Rect, clipOp?: ClipOp, doAntiAlias?: boolean): void | Clips a rectangle. |
| clipRoundRect(roundRect: RoundRect, clipOp?: ClipOp, doAntiAlias?: boolean): void | Clips a rounded rectangle. |
| clipPath(path: Path, clipOp?: ClipOp, doAntiAlias?: boolean): void | Clips a path. |
| clipRegion(region: Region, clipOp?: ClipOp): void | Clips a region. |

#### How to Develop

The following uses the rectangle clipping on the canvas as an example. The logic of other clipping operations is similar. You only need to call the corresponding API and ensure that the data type to be clipped is correct. For details about the usage and parameters, see [drawing.Canvas](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-canvas).

Use the **clipRect()** API to clip a rectangle. There are three input parameters:

- **rect**: rectangle region to be clipped.
- **clipOp**: clipping mode, including **INTERSECT** and **DIFFERENCE**. For details, see [ClipOp](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-e#clipop12).
- **doAntiAlias**: whether to enable anti-aliasing. If the value is **true**, the anti-aliasing function is enabled, which makes the edge pixels of a graph semi-transparent and blurred. If the value is **false**, the anti-aliasing function is disabled.

```
// Create a brush object.
let brush = new drawing.Brush();
// Set the color to blue.
brush.setColor(0xFF, 0x00,  0x00, 0xFF);
// Set the brush fill effect.
canvas.attachBrush(brush);
// Create a rectangle object.
let rect: common2D.Rect = { left: VALUE_200, top: VALUE_200, right: VALUE_600, bottom: VALUE_600 };
// Clip the rectangle region.
canvas.clipRect(rect);
// Draw a circle.
canvas.drawCircle(VALUE_300, VALUE_300, VALUE_300);
// Remove the fill effect.
canvas.detachBrush();
```

| Original Image | Clipped Image |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/81/v3/S9e9DejTRhK7kIkj6OA62A/en-us_image_0000002828669941.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=487C329ECD51A3BABA75AF1C3E420C6ACBD13A78674BAA03FB3285DFB28FFD17) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/RCjVrs7QTwOVAtOVMdZ_2Q/en-us_image_0000002800270056.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=7DB64D2966A28E7FE5131C864DCDEACBCFB3E53A5048EB86D4D2FCCD51688021) |

#### Matrix Transformation

Matrix transformation is a common canvas operation. It is a coordinate system conversion used to change graphics.

The following matrix transformation operations are supported:

- Translation
- Scaling
- Rotation

#### Available APIs

The following table lists the APIs for matrix transformation. For details, see [drawing.Canvas](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-canvas).

| API | Description |
| --- | --- |
| translate(dx: number, dy: number): void | Translates a canvas by a given distance. |
| scale(sx: number, sy: number): void | Scales a canvas. |
| rotate(degrees: number, sx: number, sy: number): void | Rotates a canvas by a given angle. A positive value indicates a clockwise rotation, and a negative value indicates a counterclockwise rotation. |
| skew(sx: number, sy: number) : void | Skews a canvas in both the horizontal and vertical directions. |

#### Translation

Use the **translate()** API to translate the canvas. The API takes two parameters, which are the translation amount in the horizontal and vertical directions, respectively. The unit is px.

The following shows the sample code and effect:

```
// Create a brush object.
let brush = new drawing.Brush();
// Set the color to red.
brush.setColor(0xFF, 0xFF, 0x00, 0x00);
// Set the brush fill effect.
canvas.attachBrush(brush);
// Perform the translation operation.
canvas.translate(VALUE_300, VALUE_300);
// Draw a rectangle.
canvas.drawRect({ left: VALUE_200, top: VALUE_200, right: VALUE_600, bottom: VALUE_600 });
// Remove the fill effect.
canvas.detachBrush();
```

| Original Image | Translated Image |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/lnPHi50OTQqlwbE4rKkkGA/en-us_image_0000002800110120.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=35368E5C005B03BDE1746B4EFF26314D6484029C3103C9CEEE1EC22DC79E2991) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/KoGdC9zxTwGhAGPsniggYg/en-us_image_0000002828550017.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=F379EACE88749B7C143CDA1109FECA2D543CADD4574CE9986B026901C39BBE1F) |

#### Rotation

Use the **rotate()** API to rotate the canvas. The API takes three parameters: rotation angle, and X and Y coordinates of the rotation center.

The following shows the sample code and effect:

```
// Create a brush object.
let brush = new drawing.Brush();
// Set the color to red.
brush.setColor(0xFF, 0xFF, 0x00, 0x00);
// Set the brush fill effect.
canvas.attachBrush(brush);
// Rotate the image clockwise by 45 degrees.
canvas.rotate(45, VALUE_200, VALUE_200);
// Draw a rectangle.
canvas.drawRect({ left: VALUE_200, top: VALUE_200, right: VALUE_600, bottom: VALUE_600 });
// Remove the fill effect.
canvas.detachBrush();
```

| Original Image | Rotated Image |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/ZepIYdM2TVm5j8MLeVOLbQ/en-us_image_0000002800110120.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C59DC87F728A928E79C1D53AFDBCE3FC310851ABDA27CC9314F3A6D5FEF2436) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/90lpKsoWTkWv11GBtY7b6A/en-us_image_0000002828669943.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=92F396BF6979515ECA1AC213D3C39CA08C91497F2E3C683043A13AF3068FF041) |

#### Scaling

Use the **scale()** API to scale the canvas. The API takes two parameters, which are the scaling factors along the X axis and Y axis, respectively.

The following shows the sample code and effect:

```
// Create a brush object.
let brush = new drawing.Brush();
// Set the color to red.
brush.setColor({ alpha: 0xFF, red: 0xFF, green: 0x00, blue: 0x00 });
// Set the brush fill effect.
canvas.attachBrush(brush);
// Perform the scale-up operation.
canvas.scale(2, 2);
// Draw a rectangle.
canvas.drawRect({ left: VALUE_200, top: VALUE_200, right: VALUE_600, bottom: VALUE_600 });
// Remove the fill effect.
canvas.detachBrush();
```

| Original Image | Scaled Image |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/KxhmrX7lSRKxissr0RV7qQ/en-us_image_0000002800110120.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=DF2B1657928C9675F2B4AA8D8D3F34C6ECEE548C382D69931CDF01D48833680E) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/ox38CtoZRsSTXcD3ZsJXtA/en-us_image_0000002800270058.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=2B456F80A4E3E4E97DA3EB266C4C4EFC71D7E636850BBAC81E63A49896258ED3) |

#### Saving and Restoring the Canvas State

The save operation saves the current canvas state to the top of a stack, and the restore operation restores the canvas state saved at the top of the stack. Once the restore operation is executed, all translation, scaling, clipping, and other operations performed between the save and restore operations are cleared.

#### Available APIs

The following table lists the APIs used for canvas state saving and restoring. For details about usage and parameters, see [Class (Canvas)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-canvas).

| API | Description |
| --- | --- |
| save(): void | Saves the current canvas status (canvas matrix) to the top of the stack. |
| restore(): void | Restores the canvas status (canvas matrix) saved on the top of the stack. |
| restoreToCount(count: number): void | Restores to a given number of canvas statuses (canvas matrices). |

The following shows the sample code and effect:

```
// Create a pen object.
let pen = new drawing.Pen();
// Set the color to red.
pen.setColor({ alpha: 0xFF, red: 0xFF, green: 0x00, blue: 0x00 });
// Set the stroke width to 20 px.
pen.setStrokeWidth(20);
// Set the stroke effect of the pen.
canvas.attachPen(pen);
// Save the current canvas status. Currently, no scale-up operation is performed. The original status is saved.
canvas.save();
// Scale up the image along the X axis and Y axis by two times.
canvas.scale(2, 2);
// Draw a circle. Because the scale-up operation has been performed, a large circle is drawn.
canvas.drawCircle(VALUE_300, VALUE_300, VALUE_200);
// Restore the canvas to the original status.
canvas.restore();
// Draw a circle. Because the original state is restored, a small circle is drawn.
canvas.drawCircle(VALUE_300, VALUE_300, VALUE_200);
// Remove the stroke effect.
canvas.detachPen();
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/1zBTW0d-TBagEoNpK6a_1A/en-us_image_0000002800110122.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=0D0C9ECE735C50F475E549DD85BACA360D950D1554F17E14D77CAA2E43DBD084)

#### Sample Code

- Drawing (ArkTS)
