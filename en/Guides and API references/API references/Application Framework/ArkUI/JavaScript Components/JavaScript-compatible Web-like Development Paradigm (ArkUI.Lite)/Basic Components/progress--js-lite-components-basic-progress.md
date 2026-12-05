---
title: "progress"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-lite-components-basic-progress
fileName: js-lite-components-basic-progress
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript-compatible Web-like Development Paradigm (ArkUI.Lite) > Basic Components"
updated: "2026-12-02 12:00:05"
---
# progress

The **<progress>** component is used to provide a progress bar that displays the progress of content loading or operation processing.

This component is supported since API version 4. Updates will be marked with a superscript to indicate their earliest API version.

#### Child Components

Not supported.

#### Attributes

| Name | Type | Default Value | Mandatory | Description |
| --- | --- | --- | --- | --- |
| type | string | horizontal | No | Type of the progress bar, which cannot be changed dynamically. Available values are as follows: - **horizontal**: linear progress bar. - **arc**: arc progress bar. |
| id | string | - | No | Unique ID of the component. |
| style | string | - | No | Style declaration of the component. |
| class | string | - | No | Style class of the component, which is used to refer to a style table. |
| ref | string | - | No | Reference information of child elements, which is registered with the parent component on **$refs**. |

Different types of progress bars support different attributes.

- When the type is **horizontal**, the following attributes are supported.
  | Name | Type | Default Value | Mandatory | Description |
  | --- | --- | --- | --- | --- |
  | percent | number | 0 | No | Current progress. The value ranges from 0 to 100. |
- When the type is **arc**, the following attributes are supported.
  | Name | Type | Default Value | Mandatory | Description |
  | --- | --- | --- | --- | --- |
  | percent | number | 0 | No | Current progress. The value ranges from 0 to 100. |

#### Events

| Name | Parameter | Description |
| --- | --- | --- |
| click | - | Triggered when the component is clicked. |
| longpress | - | Triggered when the component is long pressed. |
| swipe5+ | [SwipeEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-lite-common-events#swipeevent) | Triggered when a user quickly swipes on the component. |

#### Styles

- When **type** is set to **horizontal**, the following styles are supported.
  | Name | Type | Default Value | Mandatory | Description |
  | --- | --- | --- | --- | --- |
  | color | <color> | #6b9ac7 | No | Color of the progress bar. |
  | stroke-width | <length> | 321-4 \| 45+px | No | Stroke width of the progress bar. |
- When **type** is set to **arc**, the following styles are supported.
  | Name | Type | Default Value | Mandatory | Description |
  | --- | --- | --- | --- | --- |
  | color | <color> | - | No | Color of the arc progress bar. |
  | background-color | <color> | - | No | Background color of the arc progress bar. |
  | stroke-width | <length> | - | No | Width of the arc progress bar. A larger width value means that the progress bar is closer to the center of the circle. The width is always within the radius range. |
  | start-angle | <deg> | 240 | No | Start angle of the arc progress bar, which starts from the direction of zero o'clock. The value ranges from 0 to 360 degrees (clockwise). |
  | total-angle | <deg> | 240 | No | Total length of the arc progress bar. The value ranges from –360 to 360. A negative number indicates counterclockwise. |
  | center-x | <length> | - | No | Center position of the arc progress bar (the coordinate origin is the upper-left corner of the component). When this style is used, center-y and radius must also be set. |
  | center-y | <length> | - | No | Center position of the arc progress bar (the coordinate origin is the upper-left corner of the component). When this style is used, center-x and radius must also be set. |
  | radius | <length> | - | No | Radius of the arc progress bar. When this style is used, center-x and center-y must also be set. |

In addition to the preceding styles, the following styles are supported.

| Name | Type | Default Value | Mandatory | Description |
| --- | --- | --- | --- | --- |
| width | <length> \| <percentage>5+ | - | No | Component width. If this attribute is not set, the default value **0** is used. |
| height | <length> \| <percentage>5+ | - | No | Component height. If this attribute is not set, the default value **0** is used. |
| padding | <length> | 0 | No | Shorthand attribute to set the padding for all sides. The attribute can have one to four values: - If you set only one value, it specifies the padding for all the four sides. - If you set two values, the first value specifies the top and bottom padding, and the second value specifies the left and right padding. - If you set three values, the first value specifies the top padding, the second value specifies the left and right padding, and the third value specifies the bottom padding. - If you set four values, they respectively specify the padding for top, right, bottom, and left sides (in clockwise order). |
| padding-[left\|top\|right\|bottom] | <length> | 0 | No | Left, top, right, and bottom padding. |
| margin | <length> \| <percentage>5+ | 0 | No | Shorthand attribute to set the margin for all sides. The attribute can have one to four values: - If you set only one value, it specifies the margin for all the four sides. - If you set two values, the first value specifies the top and bottom margins, and the second value specifies the left and right margins. - If you set three values, the first value specifies the top margin, the second value specifies the left and right margins, and the third value specifies the bottom margin. - If you set four values, they respectively specify the margin for top, right, bottom, and left sides (in clockwise order). |
| margin-[left\|top\|right\|bottom] | <length> \| <percentage>5+ | 0 | No | Left, top, right, and bottom margins. |
| border-width | <length> | 0 | No | Shorthand attribute to set the border width for all sides. |
| border-color | <color> | black | No | Shorthand attribute to set the color for all borders. |
| border-radius | <length> | - | No | Radius of round-corner borders. |
| display | string | flex | No | Whether to display a box containing the element and the layout for its child elements. Available values are as follows: - **flex**: flexible layout - **none**: not rendered |
| [left\|top] | <length> \| <percentage>6+ | - | No | Edge of the element. - The **left** attribute specifies the left edge position of the element. This attribute defines the offset between the left edge of the margin area of a positioned element and left edge of its containing block. - The **top** attribute specifies the top edge position of the element. This attribute defines the offset between the top edge of a positioned element and that of a block included in the element. |

#### Example

```
<!-- xxx.hml -->
<div class="container">
  <progress type="horizontal" percent="{{horizontalVal}}" style="height: 10%;width: 40%;" onclick = "changeHorizontal"></progress>
  <progress type="arc" class="min-progress" percent="{{arcVal}}" on:click="changeArc"></progress>
</div>
```

```
/* xxx.css */
.container {
  flex-direction: column;
  height: 100%;
  width: 100%;
  align-items: center;
}
.min-progress {
  width: 300px;
  height: 300px;
}
```

```
// xxx.js
export default {
  data: {
    arcVal: 0,
    horizontalVal: 0
  },
  changeArc() {
    this.arcVal+= 10;
  },
  changeHorizontal() {
    this.horizontalVal+= 10;
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/qOYsUGelSHODan_CnUVOFA/en-us_image_0000002828671699.png?HW-CC-KV=V1&HW-CC-Date=20261205T130536Z&HW-CC-Expire=31536000000&HW-CC-Sign=1B1A5BCF5FCDA49411E05314E07357A2FADA29C3B3A93A382F180516013E3790)
