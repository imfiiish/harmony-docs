---
title: "Canvas Operations and State Processing (C/C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/canvas-operation-state-c
fileName: canvas-operation-state-c
lang: en
section: "Guides and API references > Guides > Graphics > ArkGraphics 2D > Graphics Drawing and Display > Canvas Operations and State Processing"
updated: "2026-12-02 11:47:11"
---
# Canvas Operations and State Processing (C/C++)

#### Overview

After creating or obtaining a canvas, you can perform graphics operations and status processing based on the canvas. Canvas operations are optional. You need to perform canvas operations before subsequent drawing. Otherwise, the canvas operations do not take effect.

Common canvas operations are as follows:

- Clipping
- Matrix transformation, such as translation, scaling, and rotation
- State saving and restoration

#### Clipping

Clipping is a common operation in graphics processing. It is performed on the canvas and can be used to restrict the drawing region, confining all drawing operations to the specified area. The corresponding effect is displayed only after the clipping operation is performed before drawing.

The following clipping operations are supported:

- Clipping a rectangle
- Clipping a rounded rectangle
- Clipping a custom path
- Clipping a region

#### Available APIs

The following table lists the APIs for clipping. For details, see [drawing_canvas.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-canvas-h).

| API | Description |
| --- | --- |
| void OH_Drawing_CanvasClipRect(OH_Drawing_Canvas *canvas, const OH_Drawing_Rect *rect, OH_Drawing_CanvasClipOp clipOp, bool doAntiAlias) | Clips a rectangle. |
| void OH_Drawing_CanvasClipRoundRect(OH_Drawing_Canvas *canvas, const OH_Drawing_RoundRect *roundRect, OH_Drawing_CanvasClipOp clipOp, bool doAntiAlias) | Clips a rounded rectangle. |
| void OH_Drawing_CanvasClipPath(OH_Drawing_Canvas *canvas, const OH_Drawing_Path *path, OH_Drawing_CanvasClipOp clipOp, bool doAntiAlias) | Clips a custom path. |
| OH_Drawing_ErrorCode OH_Drawing_CanvasClipRegion(OH_Drawing_Canvas *canvas, const OH_Drawing_Region *region, OH_Drawing_CanvasClipOp clipOp) | Clips a region. |

#### How to Develop

The following uses the rectangle clipping on the canvas as an example. The logic of other clipping operations is similar. You only need to call the corresponding API and ensure that the data type to be clipped is correct. For details about the usage and parameters, see [drawing_canvas.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-canvas-h).

Use the **OH_Drawing_CanvasClipRect** API to clip a rectangle. There are four input parameters:

- The first parameter is the canvas, on which the clipping operation is performed. Ensure that the canvas has been created or obtained. For details, see [Obtaining a Canvas and Displaying Drawing Results (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/canvas-get-result-draw-c).
- The second parameter is the rectangle region to be clipped.
- The third parameter is the clipping operation type, which can be **INTERSECT** or **DIFFERENCE**.
- The fourth parameter is whether anti-aliasing is required.

```
// Create a brush object.
OH_Drawing_Brush *brush = OH_Drawing_BrushCreate();
// Set the brush fill color to blue.
OH_Drawing_BrushSetColor(brush, 0xff0000ff);
// Set the brush for the canvas.
OH_Drawing_CanvasAttachBrush(canvas, brush);
OH_Drawing_Rect *rect = OH_Drawing_RectCreate(value400_, value400_, value1200_, value1200_);
// Clip the rectangle region.
OH_Drawing_CanvasClipRect(canvas, rect, INTERSECT, true);
OH_Drawing_Point *point = OH_Drawing_PointCreate(value600_, value600_);
// Draw a circle.
OH_Drawing_CanvasDrawCircle(canvas, point, value600_);
// Remove the brush from the canvas.
OH_Drawing_CanvasDetachBrush(canvas);
// Destroy the brush object and reclaim the memory occupied by the object.
OH_Drawing_BrushDestroy(brush);
OH_Drawing_PointDestroy(point);
OH_Drawing_RectDestroy(rect);
```

| Original Image | Clipped Image |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/KcVW28VmQpa3hJAEFt4K7w/en-us_image_0000002828669941.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=D36C2FB5D584720DD26377AD9F9DB870D57D6C8B0218894D6C3DCBE72940CC56) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/aQt7qCVfS_izgC1-iqj7zQ/en-us_image_0000002800270056.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=507233FE1729870FA05B92B4EA49A0D6427BCAE9BF6C3EBC3D65BE8B3A7E439C) |

#### Matrix Transformation

Matrix transformation is a common canvas operation. It is a coordinate system conversion used to change graphics.

The following matrix transformation operations are supported:

- Translation
- Scaling
- Rotation

#### Available APIs

The following table lists the common APIs for matrix transformation operations. For detailed usage and parameter descriptions, see [drawing_canvas.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-canvas-h).

| API | Description |
| --- | --- |
| void OH_Drawing_CanvasTranslate(OH_Drawing_Canvas *canvas, float dx, float dy) | Translates the canvas by a specified distance. |
| void OH_Drawing_CanvasScale(OH_Drawing_Canvas *canvas, float sx, float sy) | Scales the canvas. |
| void OH_Drawing_CanvasRotate(OH_Drawing_Canvas *canvas, float degrees, float px, float py) | Rotates the canvas by a specified angle. A positive value indicates clockwise rotation, and a negative value indicates counterclockwise rotation. |
| void OH_Drawing_CanvasSkew(OH_Drawing_Canvas *canvas, float sx, float sy) | Applies a skew transformation to the canvas. This is equivalent to premultiplying the current canvas matrix by the skew transformation matrix and applying it to the canvas. The skew transformation matrix is: \|1 sx 0\| \|sy 1 0\| \|0 0 1\|. |

#### Translation

Use the **OH_Drawing_MatrixCreateTranslation()** API to translate the canvas. The API takes two parameters, which are the translation amount in the horizontal and vertical directions, respectively. The unit is px.

The following shows the sample code and effect:

```
// Create a brush object.
OH_Drawing_Brush* brush = OH_Drawing_BrushCreate();
// Set the fill color.
OH_Drawing_BrushSetColor(brush, OH_Drawing_ColorSetArgb(RGBA_MAX, RGBA_MAX, RGBA_MIN, RGBA_MIN));
// Set the brush for the canvas.
OH_Drawing_CanvasAttachBrush(canvas, brush);
// Create a matrix object that is translated by 300 px in the horizontal and vertical directions.
OH_Drawing_Matrix *matrix = OH_Drawing_MatrixCreateTranslation(value300_, value300_);
// Perform matrix transformation on the canvas.
OH_Drawing_CanvasConcatMatrix(canvas, matrix);
// Draw a rectangle.
OH_Drawing_Rect *rect = OH_Drawing_RectCreate(value200_, value300_, value700_, value600_);
OH_Drawing_CanvasDrawRect(canvas, rect);
// Remove the brush from the canvas.
OH_Drawing_CanvasDetachBrush(canvas);
OH_Drawing_RectDestroy(rect);
OH_Drawing_MatrixDestroy(matrix);
OH_Drawing_BrushDestroy(brush);
```

| Original Image | Translated Image |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/YRvTQH0nQWuAk7ON7Y3Xtg/en-us_image_0000002828550019.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C957A9CF8CE3609427E89E4E97F6D24CB49FC51AD59E7CB9DB33AB5F5838978) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/vS8tnuiCQnqEuFe7NK6x9g/en-us_image_0000002828669945.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=047D303F711E10FE9C3634806A5F378B620F97D2CFB3D5D3D3BB38DB27220B12) |

#### Rotation

Use the **OH_Drawing_MatrixCreateRotation()** API to rotate the canvas. The API takes three parameters: rotation angle, and X and Y coordinates of the rotation center.

The following shows the sample code and effect:

```
// Create a brush object.
OH_Drawing_Brush* brush = OH_Drawing_BrushCreate();
// Set the fill color.
OH_Drawing_BrushSetColor(brush, OH_Drawing_ColorSetArgb(RGBA_MAX, RGBA_MAX, RGBA_MIN, RGBA_MIN));
// Set the brush for the canvas.
OH_Drawing_CanvasAttachBrush(canvas, brush);
// Create a rotation matrix object. The three parameters are the rotation angle and X and Y coordinates of the rotation center.
OH_Drawing_Matrix* matrix = OH_Drawing_MatrixCreateRotation(45, value200_, value300_);
// Perform matrix transformation on the canvas.
OH_Drawing_CanvasConcatMatrix(canvas, matrix);
// Draw a rectangle.
OH_Drawing_Rect *rect = OH_Drawing_RectCreate(value200_, value300_, value700_, value600_);
OH_Drawing_CanvasDrawRect(canvas, rect);
// Remove the brush from the canvas.
OH_Drawing_CanvasDetachBrush(canvas);
OH_Drawing_RectDestroy(rect);
OH_Drawing_MatrixDestroy(matrix);
OH_Drawing_BrushDestroy(brush);
```

| Original Image | Rotated Image |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/vq5FQEmZQz-iQSoB7zYeMw/en-us_image_0000002800270060.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=1241292712B89BF8A2FEFCC007107E731525B577DD16545075F3F6BA31C61C72) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/tLTIBx_BRhmv4Ncw9YqyiA/en-us_image_0000002800110124.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=95B1C6AB1566CD8E6B75784272F19779546E50392EF20D4EE3E262C18D47A230) |

#### Scaling

Use the **OH_Drawing_MatrixCreateScale()** API to scale the canvas. This API accepts four parameters: the scaling factors along the x-axis and y-axis, and the x-axis and y-axis coordinates of the scaling center.

The following shows the sample code and effect:

```
// Create a brush object.
OH_Drawing_Brush* brush = OH_Drawing_BrushCreate();
// Set the fill color.
OH_Drawing_BrushSetColor(brush, OH_Drawing_ColorSetArgb(RGBA_MAX, RGBA_MAX, RGBA_MIN, RGBA_MIN));
// Set the brush for the canvas.
OH_Drawing_CanvasAttachBrush(canvas, brush);
// Create a scaling matrix object. The four parameters are the horizontal and vertical scaling factors and the scaling center coordinates.
OH_Drawing_Matrix* matrix = OH_Drawing_MatrixCreateScale(2, 2, value200_, value300_);
// Perform matrix transformation on the canvas.
OH_Drawing_CanvasConcatMatrix(canvas, matrix);
// Draw a rectangle.
OH_Drawing_Rect *rect = OH_Drawing_RectCreate(value200_, value300_, value700_, value600_);
OH_Drawing_CanvasDrawRect(canvas, rect);
// Remove the brush from the canvas.
OH_Drawing_CanvasDetachBrush(canvas);
OH_Drawing_RectDestroy(rect);
OH_Drawing_MatrixDestroy(matrix);
OH_Drawing_BrushDestroy(brush);
```

| Original Image | Scaled Image |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/E_-py_zPSZWBXwBijUupCA/en-us_image_0000002828550021.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=11E7D0630AFEF43211D419003623332C5C70A4A4022E085F21CA20A837355A52) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/HTfmkqMYRWWO0xvUP2ewfQ/en-us_image_0000002828669947.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=925A439F05AE5CAF24477DD4F4CF5B7B720E1DF91EBA01B6034A12F667CECA38) |

#### Saving and Restoring the Canvas State

The save operation saves the current canvas state to the top of a stack, and the restore operation restores the canvas state saved at the top of the stack. Once the restore operation is executed, all translation, scaling, and clip operations performed between the save and restore operations are cleared.

#### Available APIs

The following table lists the APIs used for saving and restoring the canvas state. For details about the usage and parameters, see [drawing_canvas.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drawing-canvas-h).

| API | Description |
| --- | --- |
| void OH_Drawing_CanvasSave(OH_Drawing_Canvas *canvas) | Saves the current canvas state (canvas matrix) to the top of a stack. |
| void OH_Drawing_CanvasRestore(OH_Drawing_Canvas *canvas) | Restores the canvas state (canvas matrix) saved at the top of the stack. |
| void OH_Drawing_CanvasRestoreToCount(OH_Drawing_Canvas *canvas, uint32_t saveCount) | Restores the canvas state (canvas matrix) to a specified save count. |

#### How to Develop

```
// Create a pen object.
OH_Drawing_Pen* pen = OH_Drawing_PenCreate();
// Set the stroke color of the pen.
OH_Drawing_PenSetColor(pen, OH_Drawing_ColorSetArgb(RGBA_MAX, RGBA_MAX, RGBA_MIN, RGBA_MIN));
// Set the pen width to 20.
OH_Drawing_PenSetWidth(pen, 20);
// Set the pen for the canvas.
OH_Drawing_CanvasAttachPen(canvas, pen);
// Save the current canvas state. Currently, no scale-up operation is performed. The original state is saved.
OH_Drawing_CanvasSave(canvas);
OH_Drawing_Matrix *matrix = OH_Drawing_MatrixCreateScale(2, 2, 2, 2);
// Scale up the canvas.
OH_Drawing_CanvasConcatMatrix(canvas, matrix);
OH_Drawing_Point* point = OH_Drawing_PointCreate(value300_, value300_);
// Draw a circle. Because the scale-up operation has been performed, a large circle is drawn.
OH_Drawing_CanvasDrawCircle(canvas, point, value200_);
// Restore the canvas to the original state.
OH_Drawing_CanvasRestore(canvas);
// Draw a circle. Because the original state is restored, a small circle is drawn.
OH_Drawing_CanvasDrawCircle(canvas, point, value200_);
// Remove the pen from the canvas.
OH_Drawing_CanvasDetachPen(canvas);
// Destroy the pen object and reclaim the memory occupied by the object.
OH_Drawing_PenDestroy(pen);
OH_Drawing_PointDestroy(point);
OH_Drawing_MatrixDestroy(matrix);
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/F532BneCQJiJDgG5GUqgJA/en-us_image_0000002800270062.png?HW-CC-KV=V1&HW-CC-Date=20261205T130452Z&HW-CC-Expire=31536000000&HW-CC-Sign=2607A1B3E8C00BC2E5F10BE36339359694C1AD6DA61455E469358A00C81A11AA)

#### Sample Code

- Drawing (C/C++)
