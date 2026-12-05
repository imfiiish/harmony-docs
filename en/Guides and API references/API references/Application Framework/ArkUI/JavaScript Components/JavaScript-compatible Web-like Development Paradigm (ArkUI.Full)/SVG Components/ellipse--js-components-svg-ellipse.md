---
title: "ellipse"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-ellipse
fileName: js-components-svg-ellipse
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript-compatible Web-like Development Paradigm (ArkUI.Full) > SVG Components"
updated: "2026-12-02 11:59:57"
---
# ellipse

This component is supported since API version 7. Updates will be marked with a superscript to indicate their earliest API version.

The **<ellipse>** component is used to draw oval shapes.

#### Required Permissions

None

#### Child Components

The following are supported: [<animate>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-animate), [<animateMotion>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-animatemotion), and [<animateTransform>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-animatetransform).

#### Attributes

The [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-common-attributes) and the attributes listed below are supported.

| Name | Type | Default Value | Mandatory | Description |
| --- | --- | --- | --- | --- |
| id | string | - | No | Unique ID of the component. |
| cx | <length>\|<percentage> | 0 | No | X-coordinate of the oval shape center. Attribute animations are supported. |
| cy | <length>\|<percentage> | 0 | No | Y-coordinate of the oval shape center. Attribute animations are supported. |
| rx | <length>\|<percentage> | 0 | No | Radius of the oval shape on the x-axis. Attribute animations are supported. |
| ry | <length>\|<percentage> | 0 | No | Radius of the oval shape on the y-axis. Attribute animations are supported. |

#### Example

```
<!-- xxx.hml -->
<div class="container">
  <svg fill="white" width="400" height="400">
    <ellipse cx="60" cy="200" rx="50" ry="100" stroke-width="4" fill="red" stroke="blue"></ellipse>
    <ellipse cx="220" cy="200" rx="100" ry="50" stroke-width="5" stroke="red" stroke-dasharray="10 5" stroke-dashoffset="3"></ellipse>
  </svg>
</div>
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/iIZZQSetQQ24BFny4WyXVA/en-us_image_0000002800271636.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=2EEFFFD0082D6C7EB3E9D66000F0FC96C3D7DBDA777BB9C1C300488ECABC505A)
