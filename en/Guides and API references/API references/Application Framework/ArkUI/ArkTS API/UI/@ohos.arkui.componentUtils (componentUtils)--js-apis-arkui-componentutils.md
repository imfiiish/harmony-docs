---
title: "@ohos.arkui.componentUtils (componentUtils)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-componentutils
fileName: js-apis-arkui-componentutils
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS API > UI"
updated: "2026-12-02 11:56:41"
---
# @ohos.arkui.componentUtils (componentUtils)

The **componentUtils** module provides API for obtaining the coordinates and size of the drawing area of a component. It is applicable to scenarios where the actual drawing area information of a component needs to be queried after the component layout is complete, helping you obtain layout results such as component sizes and positions.

- The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The APIs of this module can be used only in the stage model.
- The functionality of this module depends on UI context. This means that the APIs of this module cannot be used where [the UI context is ambiguous](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-global-interface#ambiguous-ui-context). For details, see [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).

#### Modules to Import

```
import { componentUtils } from '@kit.ArkUI';
```

#### componentUtils.getRectangleById(deprecated)

getRectangleById(id: string): ComponentInfo

Obtains a **ComponentInfo** object based on the component ID and synchronously returns the geometric properties of the component.

- This API is supported since API version 10 and deprecated since API version 18. You are advised to use [getRectangleById](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-componentutils#getrectanglebyid) instead. To use **getRectangleById**, you need to obtain a [ComponentUtils](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-componentutils) object through the [getComponentUtils](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getcomponentutils) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext).
- Since API version 10, you can obtain a [ComponentUtils](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-componentutils) object associated with the current UI context through the [getComponentUtils](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getcomponentutils) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext). After the layout of the target component is complete, you can obtain the component coordinates and size information through this API. You are advised to use this API in the [layout callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-inspector). If a component is dynamically created but not mounted to the component tree, the component coordinates and size information cannot be obtained through this API. This is because a component that is not mounted to the component tree generally has not undergone measurement and layout by the UI framework. In this case, ensure that the component is mounted to the component tree before attempting to obtain the component information.
- The component position returned by this API is the layout position. Certain attribute calculations are not supported, such as position-related attributes like [offset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-location#offset), [markAnchor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-location#markanchor), and [position](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-location#position) of the [Edges](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#edges12) and [LocalizedEdges](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#localizededges12) types, as well as transformation-related attributes like [rotate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-transformation#rotate), [translate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-transformation#translate), [scale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-transformation#scale), and [transform](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-transformation#transform). You can use the alternative API [getPositionToWindowWithTransform](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkui-framenode#getpositiontowindowwithtransform12) to obtain the position offset of a component relative to the window with drawing attributes.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| id | string | Yes | Component ID. The target component must be mounted to the component tree and have completed layout. |

**Return value**

| Type | Description |
| --- | --- |
| [ComponentInfo](#componentinfo) | **ComponentInfo** object, which provides the size, position, translation, scaling, rotation, and affine matrix information of the component. |

**Error codes**

For details about the error codes, see [API Call Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-internal).

| ID | Error Message |
| --- | --- |
| 100001 | UI execution context not found. |

**Example**

```
import { componentUtils } from '@kit.ArkUI';
let modePosition:componentUtils.ComponentInfo = componentUtils.getRectangleById('onClick');
```

#### ComponentInfo

Implements a **ComponentInfo** object, which provides the size, position, translation, scaling, rotation, and affine matrix information of the component.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| size | [Size](#size) | No | No | Component size. |
| localOffset | [Offset](#offset) | No | No | Offset of the component relative to its parent component. |
| windowOffset | [Offset](#offset) | No | No | Offset of the component relative to the window. |
| screenOffset | [Offset](#offset) | No | No | Offset of the component relative to the screen. |
| translate | [TranslateResult](#translateresult) | No | No | Translation of the component. |
| scale | [ScaleResult](#scaleresult) | No | No | Scaling of the component. |
| rotate | [RotateResult](#rotateresult) | No | No | Rotation of the component. |
| transform | [Matrix4Result](#matrix4result) | No | No | Affine matrix of the component, which is a 4 x 4 matrix object created based on the input parameter. |

#### Size

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| width | number | No | No | Component width. Unit: px |
| height | number | No | No | Component height. Unit: px |

#### Offset

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| x | number | No | No | X-coordinate. Unit: px |
| y | number | No | No | Y-coordinate. Unit: px |

#### TranslateResult

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| x | number | No | No | Translation distance along the x-axis. Unit: vp |
| y | number | No | No | Translation distance along the y-axis. Unit: vp |
| z | number | No | No | Translation distance along the z-axis. Unit: vp |

#### ScaleResult

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| x | number | No | No | Scale factor along the x-axis. |
| y | number | No | No | Scale factor along the y-axis. |
| z | number | No | No | Scale factor along the z-axis. |
| centerX | number | No | No | X-axis coordinate of the transform center point. Unit: vp |
| centerY | number | No | No | Y-axis coordinate of the transform center point. Unit: vp |

#### RotateResult

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| x | number | No | No | X-coordinate of the rotation vector. |
| y | number | No | No | Y-coordinate of the rotation vector. |
| z | number | No | No | Z-coordinate of the rotation vector. |
| angle | number | No | No | Rotation angle. Unit: deg |
| centerX | number | No | No | X-axis coordinate of the transform center point. Unit: vp |
| centerY | number | No | No | Y-axis coordinate of the transform center point. Unit: vp |

#### Matrix4Result

type Matrix4Result = [number,number,number,number,number,number,number,number,number,number,number,number,number,number,number,number]

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Type | Description |
| --- | --- |
| [number,number,number,number, number,number,number,number, number,number,number,number, number,number,number,number] | Number array whose length is 16 (4 x 4). For details, see **4 x 4 matrix description**. |

**4 x 4 matrix description**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| m00 | number | Yes | Scale factor along the x-axis. Defaults to **1** for the identity matrix. |
| m01 | number | Yes | The second value, which is affected by the rotation of the x, y, and z axes. |
| m02 | number | Yes | The third value, which is affected by the rotation of the x, y, and z axes. |
| m03 | number | Yes | Meaningless value. |
| m10 | number | Yes | The fifth value, which is affected by the rotation of the x, y, and z axes. |
| m11 | number | Yes | Scale factor along the y-axis. Defaults to **1** for the identity matrix. |
| m12 | number | Yes | The seventh value, which is affected by the rotation of the x, y, and z axes. |
| m13 | number | Yes | Meaningless value. |
| m20 | number | Yes | The ninth value, which is affected by the rotation of the x, y, and z axes. |
| m21 | number | Yes | The tenth value, which is affected by the rotation of the x, y, and z axes. |
| m22 | number | Yes | Scale factor along the z-axis. Defaults to **1** for the identity matrix. |
| m23 | number | Yes | Meaningless value. |
| m30 | number | Yes | Translation value of the x-axis, in px. The default value is **0** for the identity matrix. |
| m31 | number | Yes | Translation value of the y-axis, in px. The default value is **0** for the identity matrix. |
| m32 | number | Yes | Translation value of the z-axis, in px. The default value is **0** for the identity matrix. |
| m33 | number | Yes | Valid in homogeneous coordinates, presenting the perspective projection effect. |

#### Example

#### Example 1: Obtaining the ComponentUtils Object

You are advised to use the [getComponentUtils](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#getcomponentutils) API in [UIContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext) to obtain the **ComponentUtils** object associated with the current UI context.

```
import { matrix4 } from '@kit.ArkUI';

@Entry
@Component
struct Utils {
  @State x: number = 120;
  @State y: number = 10;
  @State z: number = 100;
  @State value: string = '';
  private matrix1 = matrix4.identity().translate({ x: this.x, y: this.y, z: this.z });

  build() {
    Column() {
      // Replace $r("app.media.img") with the image resource file you use.
      Image($r('app.media.img'))
        .transform(this.matrix1)
        .translate({ x: 20, y: 20, z: 20 })
        .scale({ x: 0.5, y: 0.5, z: 1 })
        .rotate({
          x: 1,
          y: 1,
          z: 1,
          centerX: '50%',
          centerY: '50%',
          angle: 300
        })
        .width(300)
        .height(100)
        .key('image_01')
      Button('getRectangleById')
        .onClick(() => {
          this.value = JSON.stringify(this.getUIContext()
            .getComponentUtils()
            .getRectangleById('image_01')); // You are advised to use the this.getUIContext().getComponentUtils() API instead.
        }).margin(10).id('onClick')
      Text(this.value)
        .margin(20)
        .width(300)
        .height(300)
        .borderWidth(2)
    }.margin({ left: 50 })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/bG0u5bNKTeyCgJm_qBbHMw/en-us_image_0000002828550719.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130521Z&HW-CC-Expire=31536000000&HW-CC-Sign=A5980AA9266999CC05DE52D8124ED9C415CE3DC2A5BD193C7EC6DF42F2069E34)
