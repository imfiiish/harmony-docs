---
title: "canvas"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-canvas-canvas
fileName: js-components-canvas-canvas
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript-compatible Web-like Development Paradigm (ArkUI.Full) > Canvas Components"
updated: "2026-12-02 11:59:20"
---
# canvas

This component is supported since API version 4. Updates will be marked with a superscript to indicate their earliest API version.

The **<canvas>** component is used for customizing drawings.

#### Required Permissions

None

#### Child Components

Not supported

#### Attributes

The [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-attributes) are supported.

#### Styles

The [universal styles](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-styles) are supported.

#### Events

The [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-events) are supported.

#### Method

In addition to the [universal methods](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-methods), the following methods are supported.

#### getContext

getContext(type: '2d', options?: ContextAttrOptions): CanvasRenderingContext2D

Obtains the canvas drawing context. This API cannot be called in **onInit** or **onReady**.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | The value is set to **'2d'**, indicating that a 2D drawing object is returned. This object can be used to draw rectangles, texts, and images on the canvas component. |
| options6+ | ContextAttrOptions | No | Whether to enable anti-aliasing. By default, anti-aliasing is disabled. |

**Return value**

| Type | Description |
| --- | --- |
| [CanvasRenderingContext2D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-canvas-canvasrenderingcontext2d) | 2D drawing object, which can be used to draw rectangles, images, and texts on a canvas component. |

#### toDataURL6+

toDataURL(type?: string, quality?: number): string

Generates a URL containing image display information.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | No | Image format. The default value is **image/png**. |
| quality | number | No | Image quality, which ranges from 0 to 1, when the image format is **image/jpeg** or **image/webp**. If the set value is beyond the value range, the default value **0.92** is used. |

**Return value**

| Type | Description |
| --- | --- |
| string | Image URL. |

#### ContextAttrOptions6+

Option object used to configure the Canvas rendering context attribute.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| antialias | boolean | No | Yes | Whether to enable anti-aliasing. The value true indicates that the anti-aliasing feature is enabled, and the value false indicates the opposite. Default value: **false**. |

#### Example

```
<!-- xxx.hml -->
<div style="margin: 100; flex-direction: column">
  <canvas ref="canvas1" style="width: 200px; height: 150px; background-color: rgb(213, 213, 213);"></canvas>
  <input type="button" style="width: 180px; height: 60px; margin: 13;" value="fillStyle" onclick="handleClick" />
</div>
```

```
// xxx.js
export default {
  handleClick() {
    const el = this.$refs.canvas1;
    var dataURL = el.toDataURL();
    console.info(dataURL);
    // "data:image/png;base64,xxxxxxxx..."
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/B_n8QnBSQCa9e3llkD5biw/en-us_image_0000002800111666.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=623E311E26F988DF63492FD16779EB50708A26DDEE36F90F1C0A88C3822AC410)
