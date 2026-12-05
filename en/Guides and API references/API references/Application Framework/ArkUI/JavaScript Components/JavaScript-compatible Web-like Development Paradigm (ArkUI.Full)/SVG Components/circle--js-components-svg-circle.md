---
title: "circle"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-circle
fileName: js-components-svg-circle
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript-compatible Web-like Development Paradigm (ArkUI.Full) > SVG Components"
updated: "2026-12-02 11:59:52"
---
# circle

This component is supported since API version 7. Updates will be marked with a superscript to indicate their earliest API version.

The **<circle>** component is used to draw circles.

#### Required Permissions

None

#### Child Components

The following are supported: [<animate>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-animate), [<animateMotion>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-animatemotion), and [<animateTransform>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-animatetransform).

#### Attributes

The [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-common-attributes) and the attributes listed below are supported.

| Name | Type | Default Value | Mandatory | Description |
| --- | --- | --- | --- | --- |
| id | string | - | No | Unique ID of the component. |
| cx | <length>\|<percentage> | 0 | No | X-coordinate of the circle center. Attribute animations are supported. |
| cy | <length>\|<percentage> | 0 | No | Y-coordinate of the circle center. Attribute animations are supported. |
| r | <length>\|<percentage> | 0 | No | Radius of the circle. Attribute animations are supported. |

#### Example

```
<!-- xxx.hml -->
<div class="container">
  <svg fill="white" width="400" height="400">
    <circle cx="60" cy="200" r="50" stroke-width="4" fill="red" stroke="blue"></circle>
    <circle cx="180" cy="200" r="50" stroke-width="10" stroke="red" stroke-dasharray="10 5" stroke-dashoffset="3"></circle>
  </svg>
</div>
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/X_g8B8NfTreoJ4npqFzSaQ/en-us_image_0000002828671527.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE80C8C3A091E15D1E7CD8C0B497CE5D6E2894B0A5254CCBEC7460F652673CBB)
