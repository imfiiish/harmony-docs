---
title: "@ohos.arkui.shape (Shape)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-shape
fileName: js-apis-arkui-shape
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > UI"
updated: "2026-12-02 11:58:05"
---
# @ohos.arkui.shape (Shape)

The **Shape** module provides multiple shape definitions such as **CircleShape**, **EllipseShape**, **PathShape**, and **RectShape**, which can be passed to the [clipShape](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sharp-clipping#clipshape12) and [maskShape](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sharp-clipping#maskshape12) APIs to clip and mask components. It is suitable for scenarios where components need to be clipped into specific shapes such as circles, ellipses, and rectangles, or where visual effects are achieved through shape masking, such as avatar clipping and icon masking.

- The initial APIs of this module are supported since API version 12. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The APIs of this module can be used only in the stage model.

#### Modules to Import

```
import { CircleShape, EllipseShape, PathShape, RectShape } from '@kit.ArkUI';
```

#### CircleShape

Represents a circle shape used in the **clipShape** and **maskShape** APIs.

This API inherits from [BaseShape](#baseshape).

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### constructor

constructor(options?: ShapeSize)

A constructor used to create a **CircleShape** object.

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [ShapeSize](#shapesize) | No | Size of the shape, including the **width** and **height** attributes, which is used to set the dimensions of the shape. If not specified, the default size is used, with the default width of 0 vp and default height of 0 vp. |

#### EllipseShape

Represents an ellipse shape used in the **clipShape** and **maskShape** APIs.

This API inherits from [BaseShape](#baseshape).

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### constructor

constructor(options?: ShapeSize)

A constructor used to create an **EllipseShape** object.

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [ShapeSize](#shapesize) | No | Size of the shape, which is used to customize the width and height of the ellipse. If not specified, the default value of **width** and **height** is 0 vp. |

#### PathShape

Represents a path shape used for the **clipShape** and **maskShape** APIs. It inherits from [CommonShapeMethod](#commonshapemethod).

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### constructor

constructor(options?: PathShapeOptions)

A constructor used to create a **PathShape** object.

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [PathShapeOptions](#pathshapeoptions) | No | Path parameters. If not passed in, the path drawing commands default to an empty string, and no path is drawn. |

#### commands

commands(commands: string): PathShape

Sets the path drawing commands, used to define the drawing path of **PathShape**. The commands follow the SVG path data format. For details about the supported drawing commands, see [commands](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-path#commands).

- The commands must be set (either through the PathShapeOptions.commands constructor parameter or through this API) for PathShape to produce a visible clipping or mask effect in the clipShape or maskShape API.
- The PathShape without commands set is an empty path and produces no clipping or mask effect.
- This API sets the same attribute as the PathShapeOptions.commands constructor. The setting called later overrides the earlier one.

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| commands | string | Yes | Path drawing commands. For the format requirements, see the drawing commands supported by [commands](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-drawing-components-path#commands). If invalid commands are passed in, no visible path is generated. |

**Return value**

| Type | Description |
| --- | --- |
| [PathShape](#pathshape) | **PathShape** object with path drawing commands configured, which can be used for chained calls to further configure the path shape. |

#### RectShape

Represents a rectangle shape used in the **clipShape** and **maskShape** APIs.

This API inherits from [BaseShape](#baseshape).

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### constructor

constructor(options?: RectShapeOptions | RoundRectShapeOptions)

A constructor used to create a **RectShape** object.

- radius, radiusWidth, and radiusHeight in the constructor parameters set the same properties as radius(), radiusWidth(), and radiusHeight().
- A method call overrides the corresponding property value set in the constructor.
- You are advised to set the initial parameters through the constructor first, and then perform additional configuration or overriding through the methods.

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [RectShapeOptions](#rectshapeoptions) \| [RoundRectShapeOptions](#roundrectshapeoptions) | No | Rectangle parameters. If not passed in, the default size is used, with a default width of 0 vp, a default height of 0 vp, and a default corner radius of 0 vp. |

#### radiusWidth

radiusWidth(rWidth: number | string): RectShape

Sets the radius width of the rectangle border corners.

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| rWidth | number \| string | Yes | Width of the corner radius of the rectangle shape. If the type is number, the value range is [0, +∞); if the type is string, the value is specified by [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length). Unit: vp If the value is abnormal, 0 vp is used. |

**Return value**

| Type | Description |
| --- | --- |
| [RectShape](#rectshape) | **RectShape** object with the width of the corner radius set, which can be used for chained calls to further configure the rectangle shape. |

#### radiusHeight

radiusHeight(rHeight: number | string): RectShape

Sets the radius height of the rectangle border corners.

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| rHeight | number \| string | Yes | Height of the corner radius of the rectangle shape. If the type is number, the value range is [0, +∞); if the type is string, the value is specified by [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length). Unit: vp. If the value is abnormal, 0 vp is used. |

**Return value**

| Type | Description |
| --- | --- |
| [RectShape](#rectshape) | **RectShape** object with the height of the corner radius set, which can be used for chained calls to further configure the rectangle shape. |

#### radius

radius(radius: number | string | Array<number | string>): RectShape

Sets the radius of the rectangle border corners. After setting, the arc width and height of each corner are equal (circular arc). Unlike **radiusWidth** or **radiusHeight**, which sets the arc width or height separately (allowing the elliptical arc), **radius** can specify the radius values of the four corners separately through an array. Use **radius** when circular corners are required, and use **radiusWidth** and **radiusHeight** when elliptical corners are required.

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| radius | number \| string \| Array<number \| string> | Yes | Corner radius of the rectangle shape. Only the first four elements of the array are accepted, which represent the corner radii of the top-left, top-right, bottom-left, and bottom-right corners of the rectangle, respectively. If the type is number, the value range is [0, +∞); if the type is string, the value is specified by [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length). Unit: vp If the value is abnormal, 0 vp is used. |

**Return value**

| Type | Description |
| --- | --- |
| [RectShape](#rectshape) | **RectShape** object with the corner radius set, which can be used for chained calls to further configure the rectangle shape. |

#### ShapeSize

Provides the size parameters of a shape.

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| width | number \| string | No | Yes | Width of the shape. If the type is number, the value range is [0, +∞); if the type is string, the value is specified by [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length). Unit: vp Default value: **0vp** If an abnormal value is set, **0vp** is used. If not set, the default value **0vp** is used. |
| height | number \| string | No | Yes | Height of the shape. If the type is number, the value range is [0, +∞); if the type is string, the value is specified by [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length). Unit: vp Default value: **0vp** If an abnormal value is set, **0vp** is used. If not set, the default value **0vp** is used. |

#### PathShapeOptions

Represents the parameter of the constructor used to create a **PathShape** object.

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| commands | string | No | Yes | Commands for drawing the path. The default value is an empty string, and no path is drawn when this parameter is not set. |

#### RectShapeOptions

Represents the parameter of the constructor used to create a **RectShape** object.

This API inherits from [ShapeSize](#shapesize).

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| radius | number \| string \| Array<number \| string> | No | Yes | Radius of the rectangle border corners. If the type is number, the value range is [0, +∞); if the type is string, the value is specified by [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length). Unit: vp If the value is invalid, 0 vp is used. |

#### RoundRectShapeOptions

Represents the parameters of the constructor used to create a **RectShape** object with rounded corners.

This API inherits from [ShapeSize](#shapesize).

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| radiusWidth | number \| string | No | Yes | Radius width of the rectangle border corners. If the type is number, the value range is [0, +∞); if the type is string, the value is specified by [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length). Unit: vp Default value: **0vp** If an abnormal value is set, **0vp** is used. |
| radiusHeight | number \| string | No | Yes | Radius height of the rectangle border corners. If the type is number, the value range is [0, +∞); if the type is string, the value is specified by [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length). Unit: vp Default value: **0vp** If an abnormal value is set, **0vp** is used. |

#### BaseShape

This API inherits from [CommonShapeMethod](#commonshapemethod).

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### width

width(width: Length): T

Sets the width of a shape.

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| width | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | Yes | Width of the shape. Unit: vp If the value is invalid, 0 vp is used. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current object, used for chained calls. |

#### height

height(height: Length): T

Sets the height of a shape.

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| height | [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) | Yes | Height of the shape. Unit: vp If the value is invalid, 0 vp is used. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current object, used for chained calls. |

#### size

size(size: SizeOptions): T

Sets the size of a shape, including both the width and height.

- size() is equivalent to calling width() and height() simultaneously to set the width and height.
- A method called later overrides the corresponding property set by a method called earlier. For example, if size({width:100, height:200}) is called first and then width(50) is called, the final width is 50 and the height remains 200.

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| size | [SizeOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#sizeoptions) | Yes | Size of the shape. When the type of **width** and **height** is number, the value range is [0, +∞). When the type is string, the value is specified by [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length). Unit: vp If the value is invalid, 0 vp is used. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current object, used for chained calls. |

#### CommonShapeMethod

A base class that provides common methods such as offset, fill, and position settings for shapes.

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

#### offset

offset(offset: Position): T

Sets the coordinate offset relative to the component's layout position.

- offset() sets a relative offset, while position() sets an absolute position. The two positioning mechanisms are different.
- You are advised to select one of the two positioning methods based on the scenario, and avoid using both at the same time, which may make the positioning result unpredictable.

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| offset | [Position](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#position) | Yes | Coordinate offset relative to the component's layout position. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current object, used for chained calls. |

#### fill

fill(color: ResourceColor): T

Sets the fill color of a shape.

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| color | [ResourceColor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#resourcecolor) | Yes | Opacity of the fill area of the shape. Black indicates fully transparent, and white indicates fully opaque. In the maskShape scenario, the fill color determines the opacity effect of the mask. |

**Return value**

| Type | Description |
| --- | --- |
| T | The current object, used for chained calls. |

#### position

position(position: Position): T

Sets the absolute position of a shape. Unlike **offset** (setting the relative offset), **position** sets absolute coordinates. Use **position** when the shape needs to be precisely positioned, and use **offset** when fine-tuning is needed based on the existing layout position.

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| position | [Position](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#position) | Yes | Position of the shape. |

**Return value**

| Type | Description |
| --- | --- |
| T | The current object for chained calls. |

#### Example

This example demonstrates how to use [clipShape](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sharp-clipping#clipshape12) and [maskShape](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sharp-clipping#maskshape12) to clip and mask images into different shapes.

```
import { CircleShape, EllipseShape, PathShape, RectShape } from '@kit.ArkUI';

@Entry
@Component
struct ShapeExample {
  build() {
    Column({ space: 15 }) {
      Text('CircleShape, position').fontSize(20).width('75%').fontColor('#DCDCDC')
      // Replace $r('app.media.startIcon') with the resource file you use.
      Image($r('app.media.startIcon'))
        .clipShape(new CircleShape({ width: '280px', height: '280px' }).position({ x: '20px', y: '20px' }))
        .width('500px').height('280px')

      Text('EllipseShape, offset').fontSize(20).width('75%').fontColor('#DCDCDC')
      // Replace $r('app.media.startIcon') with the resource file you use.
      Image($r('app.media.startIcon'))
        .clipShape(new EllipseShape({ width: '350px', height: '280px' }).offset({ x: '10px', y: '10px' }))
        .width('500px').height('280px')

      Text('PathShape, fill').fontSize(20).width('75%').fontColor('#DCDCDC')
      // Replace $r('app.media.startIcon') with the resource file you use.
      Image($r('app.media.startIcon'))
        // Use SVG path commands to draw a triangle as the mask shape.
        .maskShape(new PathShape().commands('M100 0 L200 240 L0 240 Z').fill(Color.Red))
        .width('500px').height('280px')
    
      Text('RectShape, width, height, fill').fontSize(20).width('75%').fontColor('#DCDCDC')
      // Replace $r('app.media.startIcon') with the resource file you use.
      Image($r('app.media.startIcon'))
        .maskShape(new RectShape().width('350px').height('280px').fill(Color.Red))
        .width('500px').height('280px')
    }
    .width('100%')
    .margin({ top: 15 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/aXp_r6EwQTK6NqVgrFduuw/en-us_image_0000002828550723.png?HW-CC-KV=V1&HW-CC-Date=20261205T130521Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C169414909E12A564A3FABDBF9FDEC99116BBDBFF1C3C316E89B8D5B7BCD937)
