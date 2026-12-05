---
title: "polygon"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-polygon
fileName: js-components-svg-polygon
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript-compatible Web-like Development Paradigm (ArkUI.Full) > SVG Components"
updated: "2026-12-02 12:00:11"
---
# polygon

This component is supported since API version 7. Updates will be marked with a superscript to indicate their earliest API version.

The **<polygon>** component is used to draw a polygon.

#### Required Permissions

None

#### Child Components

The following are supported: [<animate>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-animate), [<animateMotion>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-animatemotion), and [<animateTransform>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-animatetransform).

#### Attributes

The [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-common-attributes) and the attributes listed below are supported.

| Name | Type | Default Value | Mandatory | Description |
| --- | --- | --- | --- | --- |
| id | string | - | No | Unique ID of the component. |
| points | string | - | No | Multiple coordinates of the polygon. The format is [x1,y1 x2,y2 x3,y3]. Attribute animations are supported. If the number of coordinates of the animation change value set in the attribute animation is different from the format of the original points, the attribute animation is invalid. |

#### Example

```
<!-- xxx.hml -->
<div class="container">
  <svg fill="white" stroke="blue" width="400" height="400">
    <polygon points="10,110 60,35 60,85 110,10" fill="red"></polygon>
    <polygon points="10,200 60,125 60,175 110,100" stroke-dasharray="10 5" stroke-dashoffset="3"></polygon>
  </svg>
</div>
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/GZO5qyf2Q2aiba-lTGXZ4Q/en-us_image_0000002800271638.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=7C7A1487DDC966F4E7BFB89A8B767C6B1240818F441070B3A94483D2E4DC23F6)
