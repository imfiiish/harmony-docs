---
title: "polyline"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-polyline
fileName: js-components-svg-polyline
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript-compatible Web-like Development Paradigm (ArkUI.Full) > SVG Components"
updated: "2026-12-02 12:00:09"
---
# polyline

This component is supported since API version 7. Updates will be marked with a superscript to indicate their earliest API version.

The **<polyline>** component is used to draw a polyline.

#### Required Permissions

None

#### Child Components

The following are supported: [<animate>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-animate), [<animateMotion>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-animatemotion), and [<animateTransform>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-animatetransform).

#### Attributes

The [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-common-attributes) and the attributes listed below are supported.

| Name | Type | Default Value | Mandatory | Description |
| --- | --- | --- | --- | --- |
| id | string | - | No | Unique ID of the component. |
| points | string | - | No | Multiple coordinates of the polyline. The format is [x1,y1 x2,y2 x3,y3]. Attribute animations are supported. If the number of coordinates of the animation change value set in the attribute animation is different from the format of the original points, the attribute animation is invalid. |

#### Example

```
<!-- xxx.hml -->
<div class="container">
  <svg fill="white" stroke="blue" width="400" height="400">
    <polyline points="10,110 60,35 60,85 110,10" fill="red"></polyline>
    <polyline points="10,200 60,125 60,175 110,100" stroke-dasharray="10 5" stroke-dashoffset="3"></polyline>
  </svg>
</div>
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/Wi4QEAFoTkicfkB4Bakigg/en-us_image_0000002828671529.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=B072C831A9542E8736D2504F74C737E97220F996ED5056F6D77B0C109683ED75)
