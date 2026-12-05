---
title: "slider"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-basic-slider
fileName: js-components-basic-slider
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript-compatible Web-like Development Paradigm (ArkUI.Full) > Basic Components"
updated: "2026-12-02 12:00:20"
---
# slider

This component is supported since API version 4. Updates will be marked with a superscript to indicate their earliest API version.

The **<slider>** component is used to quickly adjust settings, such as the volume and brightness.

#### Child Components

Not supported

#### Attributes

In addition to the [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-attributes), the following attributes are supported.

| Name | Type | Default Value | Mandatory | Description |
| --- | --- | --- | --- | --- |
| min | number | 0 | No | Minimum value of the slider. |
| max | number | 100 | No | Maximum value of the slider. |
| step | number | 1 | No | Step of each slide. |
| value | number | 0 | No | Initial value of the slider. |
| mode5+ | string | outset | No | Slider style. Available values are as follows: - **outset**: The slider is on the slider track. - **inset**: The slider is in the slider track. |
| showsteps5+ | boolean | false | No | Whether to display slider scales. The value **true** means to display slider scales, and **false** means the opposite. |
| showtips5+ | boolean | false | No | Whether a tooltip is displayed to show the percentage value on the slider. The value **true** means a tooltip is displayed, and **false** means the opposite. |

#### Styles

In addition to the [universal styles](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-styles), the following styles are supported.

| Name | Type | Default Value | Mandatory | Description |
| --- | --- | --- | --- | --- |
| color | <color> | #19000000 | No | Background color of the slider. |
| selected-color | <color> | #ff007dff | No | Selected color of the slider. |
| block-color | <color> | #ffffff | No | Block color of the slider. |

#### Events

In addition to the [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-events), the following events are supported.

| Name | Parameter | Description |
| --- | --- | --- |
| change | ChangeEvent | Triggered when the value changes. |

**Table 1** ChangeEvent

| Attribute | Type | Description |
| --- | --- | --- |
| value5+ | number | Current progress value of the slider. |
| mode5+ | string | Type of the current change event. Available values are as follows: - **start**: The value of the slider starts to change. - **move**: The value of the slider changes with users' dragging. - **end**: The value of the slider stops changing. - **click**: The value of the slider changes upon a touch on the slider. |

#### Example

```
<!-- xxx.hml -->
<div class="container">
    <slider min="0" max="100" value="{{ value }}" mode="outset" showtips="true"></slider>
    <slider class="slider" min="0" max="100" value="{{ value }}" step="20" mode="inset"  showtips="true"></slider>
    <slider class="slider" min="0" max="100" value="{{ value }}" showsteps="true" step="20" mode="inset"  showtips="false"></slider>
</div>
```

```
/* xxx.css */
.container {
    flex-direction: column;
    justify-content: center;
    align-items: center;
}
.slider{
    margin-top: 100px;
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/O7XBHbyoTee-f83UKapfpA/en-us_image_0000002800111662.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=56C25A5E2A2BD5E5017C3EAF0B1C9DB9FE42D4C8CBCC39363F326C78BC84230D)
