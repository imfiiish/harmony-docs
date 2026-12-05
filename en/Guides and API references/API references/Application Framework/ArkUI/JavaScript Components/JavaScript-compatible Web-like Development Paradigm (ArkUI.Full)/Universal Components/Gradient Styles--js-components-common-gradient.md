---
title: "Gradient Styles"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-gradient
fileName: js-components-common-gradient
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript-compatible Web-like Development Paradigm (ArkUI.Full) > Universal Components"
updated: "2026-12-02 11:59:59"
---
# Gradient Styles

Supported since API version 4. Updates will be marked with a superscript to indicate their earliest API version.

Gradient styles are commonly supported and can be set in the **style** attribute or a **.css** file. Gradients enable smooth transition between two or more specified colors.

This framework supports two gradient styles: linear gradient and repeating linear gradient.

#### Linear Gradient/Repeating Linear Gradient

To use the gradient style, you must specify the transition direction and transition color.

#### Transition Direction

The available values are as follows:

- **direction**: gradient by direction.
- **angle**: gradient by angle.

```
// xxx.js
background: linear-gradient(direction/angle, color, color, ...);
background: repeating-linear-gradient(direction/angle, color, color, ...);
```

#### Transition Color

The color can be specified in any of the following formats: #ff0000, #ffff0000, rgb(255, 0, 0), and rgba(255, 0, 0, 1). At least two colors must be specified.

**Parameters**

| Name | Type | Default Value | Mandatory | Description |
| --- | --- | --- | --- | --- |
| direction | to <side-or-corner> <side-or-corner> = [left \| right] \| [top \| bottom] | to bottom (gradient from top to bottom) | No | Transition direction, for example, **to left** (gradient from right to left) or **to bottom right** (gradient from the top left to the bottom right). |
| angle | <deg> | 180deg | No | Transition direction. With the geometric center of the element as the coordinate origin and the horizontal direction as the x-axis, **angle** specifies the angle between the gradient line and the y-axis (clockwise). |
| color | <color> [<length>\|<percentage>] | - | Yes | Colors among which smooth transitions are rendered. |

**Example**

1. Gradient from top to bottom (default)
  ```
  #gradient {
    height: 300px;
    width: 600px;
    /* Gradient starts from red at the top to green at the bottom. */
    background: linear-gradient(red, #00ff00);
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/DIxk5FGFQ46nBqNxw0pnCg/en-us_image_0000002828671461.png?HW-CC-KV=V1&HW-CC-Date=20261205T130534Z&HW-CC-Expire=31536000000&HW-CC-Sign=872E3CF0E60C5036F0AC4D9604665D39C9AA3D0AAA2B328755CE53090517BFE8)
2. Gradient at an angle of 45°
  ```
  /* Gradient at an angle of 45°, changing from red to green */
  background: linear-gradient(45deg, rgb(255,0,0),rgb(0, 255, 0));
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/kfC36M8SS8SnuKZPK74IoQ/en-us_image_0000002800271570.png?HW-CC-KV=V1&HW-CC-Date=20261205T130534Z&HW-CC-Expire=31536000000&HW-CC-Sign=11630B25C740672701BAC5C31D838073E58405620492FAAC430C8DD87F043BA2)
3. Gradient from left to right
  ```
  /* Gradient from left to right, which is available in the 270 px width between the left 90 px and the left 360 px (600*0.6) */
  background: linear-gradient(to right, rgb(255,0,0) 90px, rgb(0, 255, 0) 60%);
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/ZzvVEDYnTTSPiBfXt_LDqg/en-us_image_0000002800111636.png?HW-CC-KV=V1&HW-CC-Date=20261205T130534Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE4ED17EBE172944D40036A0728DCAD525C4D2EBAC466D2EC6653E2C13803577)
4. Repeating gradient
  ```
  /* Repeating gradient from left to right, the area of which is 30 px (60 – 30) and the opacity is 0.5 */
  background: repeating-linear-gradient(to right, rgba(255, 255, 0, 1) 30px,rgba(0, 0, 255, .5) 60px);
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/98uusyQmT3Gxjb1Mt3s7ng/en-us_image_0000002828551529.png?HW-CC-KV=V1&HW-CC-Date=20261205T130534Z&HW-CC-Expire=31536000000&HW-CC-Sign=E7FF96D4058C6C847375027138F02D193FE7B2184D7AEC4969FFE19FDC52AD5B)
