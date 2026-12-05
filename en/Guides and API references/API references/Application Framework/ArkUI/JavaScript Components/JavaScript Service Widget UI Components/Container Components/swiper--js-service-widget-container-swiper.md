---
title: "swiper"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-service-widget-container-swiper
fileName: js-service-widget-container-swiper
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript Service Widget UI Components > Container Components"
updated: "2026-12-02 12:00:01"
---
# swiper

The **<swiper>** component provides a container that allows users to switch among child components using swipe gestures.

The initial APIs of this module are supported since API version 8. Updates will be marked with a superscript to indicate their earliest API version.

#### Attributes

In addition to the [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-service-widget-common-attributes), the following attributes are supported.

| Name | Type | Default Value | Mandatory | Description |
| --- | --- | --- | --- | --- |
| index | number | 0 | No | Index of the child component currently displayed in the container. |
| indicator | boolean | true | No | Whether to enable the indicator. The value **true** indicates that the indicator is enabled, and **false** indicates the opposite. The default value is **true**. |
| digital | boolean | false | No | Whether to enable the digital indicator. The value **true** indicates that the digital indicator is enabled, and **false** indicates the opposite. The default value is **false**. The digital indicator takes effect only when **indicator** is set to **true**. |
| loop | boolean | true | No | Whether to enable looping. The value **true** indicates that looping is enabled, and **false** indicates the opposite. |
| duration | number | 0 | No | Duration of the autoplay for child component switching. Unit: ms Value range: [0, +∞) |
| vertical | boolean | false | No | Whether vertical swiping is used. The value **true** means vertical swiping, and **false** means horizontal swiping. Use a vertical indicator for vertical swiping. |

#### Styles

In addition to the [universal styles](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-service-widget-common-styles), the following styles are supported.

| Name | Type | Default Value | Mandatory | Description |
| --- | --- | --- | --- | --- |
| indicator-color | <color> | - | No | Fill color of the indicator. |
| indicator-selected-color | <color> | - | No | Color of the currently selected indicator. |
| indicator-size | <length> | 4px | No | Diameter of the indicator. |
| indicator-top\|left\|right\|bottom | <length> \| <percentage> | - | No | Relative position of the indicator in the swiper. |

#### Events

The [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-service-widget-common-events) are supported.

#### Example

```
<!-- xxx.hml -->
<swiper class="container" index="{{index}}">
  <div class="swiper-item primary-item">
    <text>1</text>
  </div>
  <div class="swiper-item warning-item">
    <text>2</text>
  </div>
  <div class="swiper-item success-item">
    <text>3</text>
  </div>
</swiper>
```

```
/* xxx.css */
.container {
  left: 0px;
  top: 0px;
  width: 454px;
  height: 454px;
}
.swiper-item {
  width: 454px;
  height: 454px;
  justify-content: center;
  align-items: center;
}
.primary-item {
  background-color: #007dff;
}
.warning-item {
  background-color: #ff7500;
}
.success-item {
  background-color: #41ba41;
}
```

```
{
  "data": {
    "index": 1
  }
}
```

**4 x 4 widget**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/ZsiSvyo_QMu-xSVUXc1hAQ/en-us_image_0000002800111890.png?HW-CC-KV=V1&HW-CC-Date=20261205T130537Z&HW-CC-Expire=31536000000&HW-CC-Sign=54C383E9CDB8F11D7F7021817004C60569D0471607AC9B299DCEF3CD128CDA0D)
