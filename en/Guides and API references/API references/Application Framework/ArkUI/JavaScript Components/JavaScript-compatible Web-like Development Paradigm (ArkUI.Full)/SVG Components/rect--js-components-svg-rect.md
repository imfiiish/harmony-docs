---
title: "rect"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-rect
fileName: js-components-svg-rect
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript-compatible Web-like Development Paradigm (ArkUI.Full) > SVG Components"
updated: "2026-12-02 11:59:43"
---
# rect

This component is supported since API version 7. Updates will be marked with a superscript to indicate their earliest API version.

The **<rect>** component is used to draw rectangles and rounded rectangles.

#### Required Permissions

None

#### Child Components

The following are supported: [<animate>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-animate), [<animateMotion>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-animatemotion), and [<animateTransform>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-animatetransform).

#### Attributes

The [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-common-attributes) and the attributes listed below are supported.

| Name | Type | Default Value | Mandatory | Description |
| --- | --- | --- | --- | --- |
| id | string | - | No | Unique ID of the component. |
| width | <length>\|<percentage> | 0 | No | Width of the rectangle. Attribute animations are supported. |
| height | <length>\|<percentage> | 0 | No | Height of the rectangle. Attribute animations are supported. |
| x | <length>\|<percentage> | 0 | No | X-coordinate of the upper left corner of the rectangle. Attribute animations are supported. |
| y | <length>\|<percentage> | 0 | No | Y-coordinate of the upper left corner of the rectangle. Attribute animations are supported. |
| rx | <length>\|<percentage> | 0 | No | Radius of the rectangle rounded corner in the x-axis direction. Attribute animations are supported. |
| ry | <length>\|<percentage> | 0 | No | Radius of the rectangle rounded corner in the y-axis direction. Attribute animations are supported. |

#### Example

```
<!-- xxx.hml -->
<div class="container">
  <svg fill="white" width="400" height="400">
    <rect width="100" height="100" x="10" y="20" stroke-width="4" stroke="blue" id="rectId"></rect>
    <rect width="100" height="100" x="150" y="20" stroke-width="4" stroke="blue" rx="10" ry="10"></rect>
    <rect width="100" height="100" x="10" y="130" stroke-width="10" fill="red" stroke="blue" rx="10" ry="10"></rect>
    <rect width="100" height="100" x="150" y="130" stroke-width="10" stroke="red" rx="10" ry="10" stroke-dasharray="5 3" stroke-dashoffset="3"></rect>
    <rect width="100" height="100" x="20" y="270" stroke-width="4" stroke="blue" transform="rotate(-10)"></rect>
  </svg>
</div>
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f/v3/TtcLKr_7T4KEZEOVzdOgXQ/en-us_image_0000002828551593.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=89634208D9FD53556C334991F2588CE833C655BB34EA037ED15D8B507D22AC5B)
