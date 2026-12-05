---
title: "canvas"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-lite-components-canvas-canvas
fileName: js-lite-components-canvas-canvas
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript-compatible Web-like Development Paradigm (ArkUI.Lite) > Canvas Components"
updated: "2026-12-02 11:59:21"
---
# canvas

The **<canvas>** component is used for customizing drawings.

This component is supported since API version 5. Updates will be marked with a superscript to indicate their earliest API version.

#### Child Components

Not supported.

#### Attributes

| Name | Type | Default Value | Mandatory | Description |
| --- | --- | --- | --- | --- |
| id | string | - | No | Unique ID of the component. |
| style | string | - | No | Style declaration of the component. |
| class | string | - | No | Style class of the component, which is used to refer to a style table. |
| ref | string | - | No | Reference information of child elements, which is registered with the parent component on **$refs**. |

#### Events

| Name | Parameter | Description |
| --- | --- | --- |
| click | - | Triggered when the component is clicked. |
| longpress | - | Triggered when the component is long pressed. |
| swipe5+ | [SwipeEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-lite-common-events#swipeevent) | Triggered when a user quickly swipes on the component. |

#### Styles

| Name | Type | Default Value | Mandatory | Description |
| --- | --- | --- | --- | --- |
| width | <length> \| <percentage>5+ | - | No | Component width. If this attribute is not set, the default value **0** is used. |
| height | <length> \| <percentage>5+ | - | No | Component height. If this attribute is not set, the default value **0** is used. |
| padding | <length> | 0 | No | Shorthand attribute to set the padding for all sides. The attribute can have one to four values: - If you set only one value, it specifies the padding for all the four sides. - If you set two values, the first value specifies the top and bottom padding, and the second value specifies the left and right padding. - If you set three values, the first value specifies the top padding, the second value specifies the left and right padding, and the third value specifies the bottom padding. - If you set four values, they respectively specify the padding for top, right, bottom, and left sides (in clockwise order). |
| margin | <length> \| <percentage>5+ | 0 | No | Shorthand attribute to set the margin for all sides. The attribute can have one to four values: - If you set only one value, it specifies the margin for all the four sides. - If you set two values, the first value specifies the top and bottom margins, and the second value specifies the left and right margins. - If you set three values, the first value specifies the top margin, the second value specifies the left and right margins, and the third value specifies the bottom margin. - If you set four values, they respectively specify the margin for top, right, bottom, and left sides (in clockwise order). |
| margin-[left\|top\|right\|bottom] | <length> \| <percentage>5+ | 0 | No | Left, top, right, and bottom margins. |
| border-width | <length> | 0 | No | Shorthand attribute to set the border width for all sides. |
| border-color | <color> | black | No | Shorthand attribute to set the color for all borders. |
| border-radius | <length> | - | No | Radius of border corners. |
| background-color | <color> | - | No | Background color. |
| display | string | flex | No | Whether to display a box containing the element and the layout for its child elements. Available values are as follows: - **flex**: flexible layout - **none**: not rendered |
| [left\|top] | <length> \| <percentage>6+ | - | No | Edge of the element. - The **left** attribute specifies the left edge position of the element. This attribute defines the offset between the left edge of the margin area of a positioned element and the left edge of its containing block. - The **top** attribute specifies the top edge position of the element. This attribute defines the offset between the top edge of a positioned element and that of a block included in the element. |

#### Methods

| Name | Parameter | Description |
| --- | --- | --- |
| getContext | string | Obtains the context of the drawing on a canvas. The parameter can be set only to **2d**. The return value is a 2D drawing object that provides specific 2D drawing operations. For details, see [CanvasRenderingContext2D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-lite-components-canvas-canvasrenderingcontext2d). |
