---
title: "Gradient Styles"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-service-widget-common-gradient
fileName: js-service-widget-common-gradient
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript Service Widget UI Components > Universal Components"
updated: "2026-12-02 11:59:53"
---
# Gradient Styles

Gradient styles are commonly supported and can be set in the **style** attribute or a **.css** file. Gradients enable smooth transition between two or more specified colors.

The initial APIs of this module are supported since API version 8. Updates will be marked with a superscript to indicate their earliest API version.

This framework supports two gradient styles: linear gradient and repeating linear gradient.

#### Linear Gradient/Repeating Linear Gradient

To use the gradient style, you must specify the transition direction and transition color.

#### Transition Direction

The available values are as follows:

- **direction**: gradient by direction.
- **angle**: gradient by angle.

```
background: linear-gradient(direction/angle, color, color, ...);
background: repeating-linear-gradient(direction/angle, color, color, ...);
```

#### Transition Color

The color can be specified in any of the following formats: #ff0000, #ffff0000, rgb(255, 0, 0), and rgba(255, 0, 0, 1). At least two colors must be specified.

**Parameters**

| Name | Type | Default Value | Mandatory | Description |
| --- | --- | --- | --- | --- |
| direction | to <side-or-corner> <side-or-corner> = [left \| right] \|\| [top \| bottom] | to bottom (gradient from top to bottom) | No | Transition direction. For example, **to left** (gradient from right to left) or **to bottom right** (gradient from upper left corner to lower right corner). |
| angle | <deg> | 180deg | No | Transition direction, which is the angle between the gradient line and the y-axis (in the clockwise direction), with the geometric center of the element being the origin of coordinates and the horizontal axis being the x-axis. |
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
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/ROQy6Ly4TJCMEuff1lhkBQ/en-us_image_0000002800271820.png?HW-CC-KV=V1&HW-CC-Date=20261205T130537Z&HW-CC-Expire=31536000000&HW-CC-Sign=25A6C4906C55730F03A7AD39EC86BED8152BF6DCE01A490FD65FCBD6F08646B7)
2. Gradient at an angle of 45°
  ```
  /* Gradient at an angle of 45°, changing from red to green */
  background: linear-gradient(45deg, rgb(255, 0, 0),rgb(0, 255, 0));
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/KEAPq7oIQ3-PEYd2ctRjhw/en-us_image_0000002800111886.png?HW-CC-KV=V1&HW-CC-Date=20261205T130537Z&HW-CC-Expire=31536000000&HW-CC-Sign=FA46F001D485AE2F6F0ED0743342B9B4FB39C343CE60181D2FEE81B9AC835110)
3. Gradient from left to right
  ```
  /* Gradient from left to right, which is available in the 270 px width between the left 90 px and the left 360 px (600*0.6) */
  background: linear-gradient(to right, rgb(255, 0, 0) 90px, rgb(0, 255, 0) 60%);
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/bhU_BPE3Q5uT2t9qzGHDgA/en-us_image_0000002828551775.png?HW-CC-KV=V1&HW-CC-Date=20261205T130537Z&HW-CC-Expire=31536000000&HW-CC-Sign=7954FCFFD62E3F03179D0F2C16C92CE11F2DAA795BFA2A7913A74D86E52BD750)
4. Repeating gradient
  ```
  /* Repeating gradient from left to right, the area of which is 30 vp (60 – 30) and the opacity is 0.5 */
  background: repeating-linear-gradient(to right, rgba(255, 255, 0, 1) 30vp,rgba(0, 0, 255, .5) 60vp);
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/pTXdyyh_Ssia3pLnj4dfXg/en-us_image_0000002828671711.png?HW-CC-KV=V1&HW-CC-Date=20261205T130537Z&HW-CC-Expire=31536000000&HW-CC-Sign=F8758E39A3B9467921982E143882C8A3AB98A56AB20BF355C98D7C1F31AFB9A0)
