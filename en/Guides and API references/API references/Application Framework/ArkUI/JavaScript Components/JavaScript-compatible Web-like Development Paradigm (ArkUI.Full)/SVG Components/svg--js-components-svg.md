---
title: "svg"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg
fileName: js-components-svg
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript-compatible Web-like Development Paradigm (ArkUI.Full) > SVG Components"
updated: "2026-12-02 11:59:31"
---
# svg

The **<svg>** component is a basic container. It can be used as the root node of an SVG document or be used to nest an SVG fragment into an SVG document.

- This component is supported since API version 7. Updates will be marked with a superscript to indicate their earliest API version.
- The width and height must be defined for the **<svg>** parent component or **<svg>** component. Otherwise, the component is not drawn.

#### Required Permissions

None

#### Child Components

The following are supported: [<svg>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg), [<rect>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-rect), [<circle>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-circle), [<ellipse>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-ellipse), [<path>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-path), [<line](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-line), [<polygon>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-polygon), [<polyline>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-polyline), [<text>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-text), [<animate>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-animate), and [<animateTransform>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-animatetransform).

#### Attributes

The [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg-common-attributes) and the attributes listed below are supported. The configured universal attributes are passed to the child components.

| Name | Type | Default Value | Mandatory | Description |
| --- | --- | --- | --- | --- |
| id | string | - | No | Unique ID of the component. |
| width | <length>\|<percentage> | - | No | Component width. |
| height | <length>\|<percentage> | - | No | Component height. |
| x | <length>\|<percentage> | - | No | X-coordinate of the current **<svg>** component. The setting does not work for the root **<svg>** node. |
| y | <length>\|<percentage> | - | No | Y-coordinate of the current **<svg>** component. The setting does not work for the root **<svg>** node. |
| viewBox | string | - | No | View box of the current **<svg**> component. The supported format is <number number number number>. The four parameters indicate **min-x**, **min-y**, **width**, and **height**, respectively. The width and height of the view box are different from those of the **<svg>** component. The view box is scaled in center-aligned mode. |

#### Example

```
<!-- xxx.hml -->
<div class="container">
  <svg width="400" height="400">
    <svg width="200" height="200" viewBox="0 0 100 100">
      <rect x="10" y="10" width="80" height="80" fill="#00FF00"></rect>
    </svg>
    <rect x="10" y="10" width="80" height="80" fill="red" ></rect>
    <svg x="0" y="0" width="200" height="200" viewBox="0 0 200 200">
      <rect x="10" y="10" width="80" height="80" fill="red"></rect>
    </svg>
    <svg x="0" y="0" width="200" height="200" viewBox="0 0 400 400">
      <rect x="10" y="10" width="80" height="80" fill="blue"></rect>
    </svg>
  </svg>
</div>
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/XSnGHN-qSrSC3_UIjnKzKg/en-us_image_0000002800111702.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=E822D18488861BC4A9B5317406382262D5A1F0BEB58D6A411042B9BA55C348C2)
