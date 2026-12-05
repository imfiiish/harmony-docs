---
title: "Image"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-canvas-image
fileName: js-components-canvas-image
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript-compatible Web-like Development Paradigm (ArkUI.Full) > Canvas Components"
updated: "2026-12-02 11:59:43"
---
# Image

This component is supported since API version 4. Updates will be marked with a superscript to indicate their earliest API version.

The **Image** object is an image on the canvas.

#### Attributes

| Name | Type | Default Value | Mandatory | Description |
| --- | --- | --- | --- | --- |
| src | string | - | Yes | Image resource path. |
| width | <length> | 0px | No | Image width. |
| height | <length> | 0px | No | Image height. |
| onload | Function | - | No | Function called when an image is successfully loaded. This function has no parameter. |
| onerror | Function | - | No | Function called when an image fails to be loaded. This function has no parameter. |

#### Example

```
<!-- xxx.hml -->
<div>
  <canvas ref="canvas" style="width: 500px; height: 500px; "></canvas>
</div>
```

```
// xxx.js
export default {
    onShow() {
        const el = this.$refs.canvas;
        var ctx = el.getContext('2d');
        var img = new Image();
        // It is recommended that the image be stored in the common directory.
        img.src = 'common/images/example.jpg';
        img.onload = function () {
            console.info('Image load success');
            ctx.drawImage(img, 0, 0, 360, 250);
        };
        img.onerror = function () {
            console.error('Image load fail');
        };
    }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/ogERUnxJS0uQ-O5BzwNg7w/en-us_image_0000002828551583.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=C227F0C4D072846EDB692F042D38F9728E9846F1C4A84C47FD94B905FFFAF17C)
