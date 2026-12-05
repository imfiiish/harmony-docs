---
title: "Transformation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-transformation
fileName: ts-universal-attributes-transformation
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Universal Attributes > Visual Effects and Blur"
updated: "2026-12-02 11:59:25"
---
# Transformation

Transformation attributes allow you to rotate, translate, scale, or transform a component.

The initial APIs of this module are supported since API version 7. Updates will be marked with a superscript to indicate their earliest API version.

#### rotate

rotate(value: RotateOptions): T

Rotates the component.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [RotateOptions](#rotateoptions) | Yes | How the component is rotated within the [component coordinate system](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkui-glossary#component-coordinate-system), which takes the upper-left corner of the component as the origin (as shown in the figure below). (x, y, z) specifies a vector as the axis of rotation. The axis and center of rotation are set based on the coordinate system, which remains where it is when the component is moved. Default value: When **x**, **y**, and **z** are not specified, their default values are **0**, **0**, and **1**, respectively. If any of **x**, **y**, and **z** is specified, the default value for the unspecified one is **0**. { centerX: '50%', centerY: '50%', centerZ: 0, perspective: 0 } Unit: vp ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/pndBKxBSTCuMMhnN2J4uNg/en-us_image_0000002800269532.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A94A14BC58C33EC8F70C94F9617C9456FF7CA137AFBECBB1A2AFED07DC6EE03) |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### rotate18+

rotate(options: Optional<RotateOptions>): T

Rotates the component. Compared with [rotate](#rotate), this API supports the **undefined** type.

**Widget capability**: This API can be used in ArkTS widgets since API version 18.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [Optional](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-custom-property#optionalt)<[RotateOptions](#rotateoptions)> | Yes | How the component is rotated within the [component coordinate system](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkui-glossary#component-coordinate-system), which takes the upper-left corner of the component as the origin (as shown in the figure below). (x, y, z) specifies a vector as the axis of rotation. The axis and center of rotation are set based on the coordinate system, which remains where it is when the component is moved. Default value: When **x**, **y**, and **z** are not specified, their default values are **0**, **0**, and **1**, respectively. If any of **x**, **y**, and **z** is specified, the default value for the unspecified one is **0**. { centerX: '50%', centerY: '50%', centerZ: 0, perspective: 0 } Unit: vp ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/eED1Th4xQxKKSyKgVpa0hQ/en-us_image_0000002800269532.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=BAEB2DD3DDC1E84D912FD746A30C4353C57C5487B23CE4DF6459954BAE2A97C1) If **options** is **undefined**, the component reverts to its original state with no rotation. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### rotate20+

rotate(options: Optional<RotateOptions | RotateAngleOptions>): T

Sets the component rotation effect. Compared with [rotate](#rotate18), this API supports the **RotateAngleOptions** type for the **options** parameter.

**Widget capability**: This API can be used in ArkTS widgets since API version 20.

**Atomic service API**: This API can be used in atomic services since API version 20.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [Optional](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-custom-property#optionalt)<[RotateOptions](#rotateoptions) \| [RotateAngleOptions](#rotateangleoptions20)> | Yes | **RotateOptions**: How the component rotates in the coordinate system (as shown below) with the upper left corner of the component as the coordinate origin. (x, y, z) specifies a vector as the axis of rotation. The rotation axis and center point are defined based on the [component coordinate system](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkui-glossary#component-coordinate-system). When the component moves, the coordinate system does not follow it. Default value: When **x**, **y**, and **z** are not specified, their default values are **0**, **0**, and **1**, respectively. If any of **x**, **y**, and **z** is specified, the default value for the unspecified one is **0**. { centerX: '50%', centerY: '50%', centerZ: 0, perspective: 0 } **RotateAngleOptions**: How the component rotates in the coordinate system (as shown below) with the upper left corner of the component as the coordinate origin. angleX, angleY, angleZ specifies the rotation angle on the three axes. Default value: { angleX:0, angleY:0, angleZ:0, centerX: '50%', centerY: '50%', centerZ: 0, perspective: 0 } ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/YuWBzwjoQguijDdFTaNluw/en-us_image_0000002800269532.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=719CB19C8F5054985611FCB0D025390294C2843000B4119F8A3894C07B9BD73C) If **options** is **undefined**, the component reverts to its original state with no rotation. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### translate

translate(value: TranslateOptions): T

Translates the component.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [TranslateOptions](#translateoptions) | Yes | How the component is translated within the [component coordinate system](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkui-glossary#component-coordinate-system), which takes the upper-left corner of the component as the origin (as shown in the figure below). Values of **x**, **y**, and **z** indicate the translation distance along the respective axis. A positive value indicates a forward movement towards the respective axis, and a negative value indicates a backward movement towards the respective axis. The translation distance can be a number or a string (for example, **'10px'** or **'10%'**). Default value: { x: 0, y: 0, z: 0 } Unit: vp ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/qD-QEj-cQHG26RQ6yMWe_A/en-us_image_0000002800269532.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=D5F2D573DD6FDD7733C70CB7C8482F01ED48E03752A49AE076389A8EF9C27184) **NOTE** When the component is translated along the z-axis, the position of the observation point remains unchanged. As such, the component appears larger when the value of **z** places it closer to the observation point and smaller when the value of **z** places it further away from the observation point. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/mbXLFIVnSjSgk1krhCW2hw/en-us_image_0000002800110958.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B1E29DFA7AEED62B2773458271713C53026663F5D607DC593B790D9129D5624) |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### translate18+

translate(translate: Optional<TranslateOptions>): T

Translates the component. Compared with [translate](#translate), this API supports the **undefined** type.

**Widget capability**: This API can be used in ArkTS widgets since API version 18.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| translate | [Optional](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-custom-property#optionalt)<[TranslateOptions](#translateoptions)> | Yes | How the component is translated within the [component coordinate system](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkui-glossary#component-coordinate-system), which takes the upper-left corner of the component as the origin (as shown in the figure below). Values of **x**, **y**, and **z** indicate the translation distance along the respective axis. A positive value indicates a forward movement towards the respective axis, and a negative value indicates a backward movement towards the respective axis. The translation distance can be a number or a string (for example, **'10px'** or **'10%'**). Default value: { x: 0, y: 0, z: 0 } Unit: vp ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/8QSRSZuBRmyobr8z0zr8gw/en-us_image_0000002800269532.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=B0FE75455DAE5F7B315F9A248FC43644233C905CA38BDDF10862C117B253AADA) **NOTE** When the component is translated along the z-axis, the position of the observation point remains unchanged. As such, the component appears larger when the value of **z** places it closer to the observation point and smaller when the value of **z** places it further away from the observation point. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/3FP1HmaWTBKrf-ZNY1VTGw/en-us_image_0000002800110958.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=98F331B2DFA30355BFFC057F890D2FA8E9EF683FCFEE27EA527B22B5743557A3) If **translate** is **undefined**, the component reverts to its original state with no translation. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### scale

scale(value: ScaleOptions): T

Scales the component.

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [ScaleOptions](#scaleoptions) | Yes | Scale ratio along the x-, y-, and z-axis. The default value is **1**. **centerX** and **centerY** are used to set the scale center point. Default value: { x: 1, y: 1, z: 1, centerX:'50%', centerY:'50%' } |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### scale18+

scale(options: Optional<ScaleOptions>): T

Scales the component. Compared with [scale](#scale), this API supports the **undefined** type.

**Widget capability**: This API can be used in ArkTS widgets since API version 18.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [Optional](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-custom-property#optionalt)<[ScaleOptions](#scaleoptions)> | Yes | Scale ratio along the x-, y-, and z-axis. The default value is **1**. **centerX** and **centerY** are used to set the scale center point. Default value: { x: 1, y: 1, z: 1, centerX:'50%', centerY:'50%' } If **options** is **undefined**, the component reverts to its original state with no scaling. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### transform

transform(value: object): T

Displays the matrix transformation when 2D transformation is performed. If 3D transformation is included, the [transform3D](#transform3d20) API is required.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | object | Yes | Transformation matrix of the component. Only the [Matrix4Transit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-matrix4) object type is supported. |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### transform18+

transform(transform: Optional<object>): T

Displays the matrix transformation when 2D transformation is performed. If 3D transformation is included, the [transform3D](#transform3d20) API is required. Compared with [transform](#transform), the transform18+ parameter supports the undefined type.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| transform | [Optional](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-custom-property#optionalt)<object> | Yes | Transformation matrix of the component. Only the [Matrix4Transit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-matrix4) object type is supported. If **transform** is **undefined**, the component reverts to the identity matrix (no transformation). |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### transform3D20+

transform3D(transform: Optional<Matrix4Transit>): T

Sets the 3D transformation matrix of the component. When 3D transformation with the perspective effect is involved, the display effect of the transform interface may be incorrect. In this case, the transform3D interface is recommended.

**Atomic service API**: This API can be used in atomic services since API version 20.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| transform | [Optional](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-custom-property#optionalt)<[Matrix4Transit](#matrix4transit20)> | Yes | 3D transformation matrix. If **transform** is **undefined**, the component reverts to the identity matrix (no transformation). |

**Return value**

| Type | Description |
| --- | --- |
| T | Current component. |

#### Matrix4Transit20+

type Matrix4Transit = Matrix4Transit

**Atomic service API**: This API can be used in atomic services since API version 20.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Type | Description |
| --- | --- |
| [Matrix4Transit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-matrix4#matrix4transit) | Identity matrix object. |

#### RotateOptions

Defines component rotation parameters.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| x | number | No | Yes | X coordinate of the rotation axis vector. **Widget capability**: This API can be used in ArkTS widgets since API version 9. |
| y | number | No | Yes | Y coordinate of the rotation axis vector. **Widget capability**: This API can be used in ArkTS widgets since API version 9. |
| z | number | No | Yes | Z coordinate of the rotation axis vector. **Widget capability**: This API can be used in ArkTS widgets since API version 9. |
| angle | number \| string | No | No | Angle to rotate. A positive angle indicates a clockwise rotation, and a negative angle indicates a counterclockwise rotation. The value can be of the string type, for example, **'90deg'**. **Widget capability**: This API can be used in ArkTS widgets since API version 9. |
| centerX | number \| string | No | Yes | X coordinate of the transformation center point (anchor). The value can be of the string type, for example, **'50'** and **'50%'**. Unit: vp **Widget capability**: This API can be used in ArkTS widgets since API version 9. |
| centerY | number \| string | No | Yes | Y coordinate of the transformation center point (anchor). The value can be of the string type, for example, **'50'** and **'50%'**. Unit: vp **Widget capability**: This API can be used in ArkTS widgets since API version 10. |
| centerZ10+ | number | No | Yes | Z-axis anchor, that is, the z-component of the 3D rotation center point. Default value: **0**. Unit: px **Widget capability**: This API can be used in ArkTS widgets since API version 10. |
| perspective10+ | number | No | Yes | Z-axis coordinate of the camera. The value indicates the viewing distance, that is, the distance between the camera and the z=0 plane. The positive and negative values of the parameter determine the camera observation direction. When perspective is set to 0, the system automatically calculates a proper camera Z-axis position. The value is negative. The rotation axis and center point are defined based on the [component coordinate system](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkui-glossary#component-coordinate-system). When the component moves, the coordinate system does not follow it. Default value: **0**. Unit: px **Widget capability**: This API can be used in ArkTS widgets since API version 10. |

#### RotateAngleOptions20+

Rotation parameter option of the rotation angle on each axis.

**Widget capability**: This API can be used in ArkTS widgets since API version 20.

**Atomic service API**: This API can be used in atomic services since API version 20.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| angleX | number \| string | No | Yes | Rotation angle along the x-axis. A positive value indicates clockwise rotation relative to the rotation axis, and a negative value indicates counterclockwise rotation. The value can be of the string type, for example, **'90deg'**. Default value: **0**. Value range: (-∞, +∞). |
| angleY | number \| string | No | Yes | Rotation angle along the y-axis. A positive value indicates clockwise rotation relative to the rotation axis, and a negative value indicates counterclockwise rotation. The value can be of the string type, for example, **'90deg'**. Default value: **0**. Value range: (-∞, +∞). |
| angleZ | number \| string | No | Yes | Rotation angle along the z-axis. A positive value indicates clockwise rotation relative to the rotation axis, and a negative value indicates counterclockwise rotation. The value can be of the string type, for example, **'90deg'**. Default value: **0**. Value range: (-∞, +∞). |
| centerX | number \| string | No | Yes | X coordinate of the transformation center point (anchor). Unit: vp Default value: **'50%'**. Value range: (-∞, +∞). |
| centerY | number \| string | No | Yes | Y coordinate of the transformation center point (anchor). Unit: vp Default value: **'50%'**. Value range: (-∞, +∞). |
| centerZ | number | No | Yes | Z-axis anchor, that is, the z-component of the 3D rotation center point. Default value: **0**. Unit: px Value range: (-∞, +∞). |
| perspective | number | No | Yes | Z-axis coordinate of the camera. The value indicates the viewing distance, that is, the distance between the camera and the z=0 plane. The positive and negative values of the parameter determine the camera observation direction. When perspective is set to 0, the system automatically calculates a proper camera Z-axis position. The value is negative. The rotation axis and center point are defined based on the [component coordinate system](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkui-glossary#component-coordinate-system). When the component moves, the coordinate system does not follow it. Default value: **0**. Unit: px Value range: (-∞, +∞). |

#### TranslateOptions

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| x | number \| string | No | Yes | Translation distance along the x-axis. For the number type, the unit is vp, and the value range is (-∞, +∞). Default value: **0**. For the string type, the value follows the format of [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) string type. |
| y | number \| string | No | Yes | Translation distance along the y-axis. For the number type, the unit is vp, and the value range is (-∞, +∞). Default value: **0**. For the string type, the value follows the format of [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) string type. |
| z | number \| string | No | Yes | Translation distance along the z-axis. For the number type, the unit is vp, and the value range is (-∞, +∞). Default value: **0**. For the string type, the value follows the format of [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) string type. |

#### ScaleOptions

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| x | number | No | Yes | Scale ratio along the x-axis. x > 1: The component is scaled up along the x-axis. 0 < x < 1: The component is scaled down along the x-axis. x < 0: The component is scaled in the reverse direction of the x-axis. |
| y | number | No | Yes | Scale ratio along the y-axis. y > 1: The component is scaled up along the y-axis. 0 < y < 1: The component is scaled down along the y-axis. y < 0: The component is scaled in the reverse direction of the y-axis. |
| z | number | No | Yes | Scale ratio along the z-axis. z > 1: The component is scaled up along the z-axis. 0 < z < 1: The component is scaled down along the z-axis. z < 0: The component is scaled in the reverse direction of the z-axis. |
| centerX | number \| string | No | Yes | X coordinate of the transformation center point (anchor). The value can be of the string type, for example, **'50'** and **'50%'**. Unit: vp |
| centerY | number \| string | No | Yes | Y coordinate of the transformation center point (anchor). The value can be of the string type, for example, **'50'** and **'50%'**. Unit: vp |

If the [rotate](#rotate) and [scale](#scale) attributes are both set for a component, the values of **centerX** and **centerY** conflict. In this case, their values will be determined by the attribute that was set last.

#### Example

#### Example 1: Adding Graphical Transformation Effects

This example applies rotation, translation, scaling, and transformation matrix effects to the component using [rotate](#rotate), [translate](#translate), [scale](#scale), and [transform](#transform).

```
// xxx.ets
import { matrix4 } from '@kit.ArkUI';

@Entry
@Component
struct TransformExample {
  build() {
    Column() {
      Text('rotate').width('90%').fontColor(0xCCCCCC).padding(15).fontSize(14)
      Row()
        .rotate({
          x: 0,
          y: 0,
          z: 1,
          centerX: '50%',
          centerY: '50%',
          angle: 300
        })// The component rotates around the center point of the rotation axis (0, 0, 1) clockwise by 300 degrees.
        .width(100).height(100).backgroundColor(0xAFEEEE)

      Text('translate').width('90%').fontColor(0xCCCCCC).padding(10).fontSize(14)
      Row()
        .translate({ x: 100, y: 10 })// The component translates by 100 along the x-axis and by 10 along the y-axis.
        .width(100)
        .height(100)
        .backgroundColor(0xAFEEEE)
        .margin({ bottom: 10 })

      Text('scale').width('90%').fontColor(0xCCCCCC).padding(15).fontSize(14)
      Row()
        .scale({ x: 2, y: 0.5 })// The height is reduced by half, and the width is doubled. The z‑axis has no effect in 2D.
        .width(100).height(100).backgroundColor(0xAFEEEE)

      Text('Matrix4').width('90%').fontColor(0xCCCCCC).padding(15).fontSize(14)
      Row()
        .width(100).height(100).backgroundColor(0xAFEEEE)
        .transform(matrix4.identity().translate({ x: 50, y: 50 }).scale({ x: 1.5, y: 1 }).rotate({
          x: 0,
          y: 0,
          z: 1,
          angle: 60
        }))
    }.width('100%').margin({ top: 5 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/xRHMHCxfQSG2h-_QAiS9NQ/en-us_image_0000002828550849.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=0ADBFB1D25CF0FB2AD9E7036BBBF3258E8BA2CA0E9F598A8DC487A1E1D41FC9B)

#### Example 2: Setting the Rotation Perspective

This example demonstrates how to set the rotation perspective for a component by using [perspective](#rotateoptions).

```
// xxx.ets
@Entry
@Component
struct Index {
  @State prep: number = 10;

  build() {
    Row() {
      Column() {
        Stack()
          .width(100)
          .height(100)
          .backgroundColor(Color.Red)
          .rotate({ y: 1, angle: 45, perspective: this.prep })
        Button('change prep')
          .margin({ top: 100 })
          .onClick(() => {
            this.getUIContext()?.animateTo({
              duration: 2000,
              curve: Curve.EaseIn,
              iterations: 1,
              playMode: PlayMode.Normal,
              onFinish: () => {
                console.info('play end');
              }
            }, () => {
              this.prep = 500 // Change the component's perspective from 10 to 500.
            })
          })
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7/v3/b6DaXg7pRreKl5gOiAz_GA/en-us_image_0000002828670781.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=1405C22549F8346F6298E73BDDDFCD3B3A8A75C333F1F9EC0CEA6884751189B5)

#### Example 3: Implementing Rotation Around a Center Point

This example shows how to achieve the same rotation effect by setting different parameters for [rotate](#rotate) and [transform](#transform).

```
import { matrix4 } from '@kit.ArkUI';

@Entry
@Component
struct MatrixExample {
  build() {
    Column({ space: 100 }) {
      Text('Hello1')
        .textAlign(TextAlign.Center)
        .width(100)
        .height(60)
        .backgroundColor(0xAFEEEE)
        .borderWidth(1)

      Text('Hello2')
        .textAlign(TextAlign.Center)
        .width(100)
        .height(60)
        .backgroundColor(0xAFEEEE)
        .borderWidth(1)
        .rotate({
          // Rotate 90 degrees around the anchor (100 vp, 60 vp), where the value of centerX and centerY in rotate or scale are the component's anchors.
          z: 1,
          angle: 90,
          centerX: 100,
          centerY: 60
        })

      Text('Hello3')
        .textAlign(TextAlign.Center)
        .width(100)
        .height(60)
        .backgroundColor(0xAFEEEE)
        .borderWidth(1)
        .transform(matrix4.identity()
          .rotate({
            // The component's anchor (centerX, centerY) is (50%, 50%) by default, which is (50 vp, 30 vp).
            // Set (centerX, centerY) of rotate in transform to (50 vp, 30 vp), which is an additional offset from the component's own anchor.
            // This transformation is equivalent to rotating around (100 vp, 60 vp), achieving the same rotation effect as "Hello2."
            z: 1,
            angle: 90,
            centerX: this.getUIContext().vp2px(50),
            centerY: this.getUIContext().vp2px(30)
          }))

      Text('Hello4')
        .textAlign(TextAlign.Center)
        .width(100)
        .height(60)
        .backgroundColor(0xAFEEEE)
        .borderWidth(1)
        .scale({
          // centerX and centerY take effect only when x or y is set.
          // Set the component anchor to (100 vp, 60 vp).
          x: 1,
          y: 1,
          centerX: 100,
          centerY: 60
        })// If centerX and centerY are not specified, the rotation uses the component's own anchor as the center.
          // Here, the component rotates around (100 vp, 60 vp) through the anchor set by scale, achieving the same rotation effect as "Hello2."
        .transform(matrix4.identity().rotate({ z: 1, angle: 90 }))
    }.width('100%')
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/2YNTYkcVT2ea8oNEC9DBZw/en-us_image_0000002800270898.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=C334D1222BA67357ACC90B88BBCA1D3A1F1F4A785D837CCCD0327B7BB5D0C6C9)

#### Example 4: Implementing Graphical Transformation Through transform3D

This example demonstrates how to implement image transformation by setting [transform3D](#transform3d20). This functionality is supported since API version 20.

```
import { matrix4 } from '@kit.ArkUI';

let matrix: matrix4.Matrix4Transit = matrix4.init([
  0.53033, 0, -0.53033, 0.00053033,
  0, 0.75, 0, 0,
  0.707107, 0, 0.707107, -0.000707107,
  0, 0, 0, 1
])

@Entry
@Component
struct Tests {
  build() {
    Column() {
      Stack() {
        Stack()
          .width(200)
          .height(100)
          .backgroundColor(Color.Grey)
        Stack()
          .width(200)
          .height(100)
          .backgroundColor(Color.Blue)
          .transform3D(matrix)
      }
    }.width('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/Uj1GYsvaQvmc7WpzhcKw7w/en-us_image_0000002800110960.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=96576C7A75059DD778EEDDB7F0073998ED928DAEE2301AA426EC34807DDE98A7)

#### Example 5: Rotating an Image Based on Angles of Each Axis

This example demonstrates how to implement rotation by setting the [RotateAngleOptions](#rotateangleoptions20) parameter of **rotate**. This functionality is supported since API version 20.

```
// xxx.ets
@Entry
@Component
struct Index {
  build() {
    Row() {
      Column() {
        Stack()
          .width(100)
          .height(100)
          .backgroundColor(Color.Blue)
          .rotate({ angleZ: -45 })
        Button('rotateAngle')
          .width("40%")
          .margin({ top: 100 })
          .rotate({ angleY: 30, centerX: '90%', perspective: 10 })
        Image($r("app.media.startIcon"))
          .width(200)
          .height(200)
          .rotate({
            angleX: 60,
            angleY: -125,
            angleZ: 75,
            centerX: 100,
            centerZ: 20
          })
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/VV2IWQwaRTqNNE6ZCM9G_A/en-us_image_0000002828550851.png?HW-CC-KV=V1&HW-CC-Date=20261205T130525Z&HW-CC-Expire=31536000000&HW-CC-Sign=C6371A4E1213CB9704BDFF2DD121B85D8BC99994776C68C23880758FACBE2CE7)
