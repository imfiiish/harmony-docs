---
title: "Canvas"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-js-components-canvas
fileName: ui-js-components-canvas
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (JavaScript-compatible Web-like Development Paradigm) > Common Component Development > Canvas Development"
updated: "2026-12-02 11:51:27"
---
# Canvas

The **<canvas>** component provides a canvas for drawing customized graphics. For details, see [CanvasRenderingContext2D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-canvas-canvasrenderingcontext2d).

#### Creating a <canvas> Component

Create a **<canvas>** component in the .hml file under **pages/index**.

```
<!-- xxx.hml -->
<div class="container">
  <canvas></canvas>
</div>
```

```
/* xxx.css */
.container {
    width: 100%;
    height: 100%;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    background-color: #F1F3F5;
}

canvas {
    background-color: #00ff73;
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9/v3/0lc28yKSQcyOxH4USlfMeA/en-us_image_0000002800109514.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=199B3EDF87AE5FFD5D68837886AAA547914A28423E29593080958CB01FB59E9E)

- The default background color of the **<canvas>** component is the same as that of the parent component.
- The default width and height of **<canvas>** are 300 px and 150 px, respectively.

#### Adding Styles

Set **width**, **height**, **background-color**, and **border** of the **<canvas>** component.

```
<!-- xxx.hml -->
<div class="container">
  <canvas></canvas>
</div>
```

```
/* xxx.css */
.container {
    flex-direction: column;
    justify-content: center;
    align-items: center;
    background-color: #F1F3F5;
    width: 100%;
    height: 100%;
}

canvas {
    width: 500px;
    height: 500px;
    background-color: #fdfdfd;
    border: 5px solid red;
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/NJOe2bwoQTSHTYCOram9cA/en-us_image_0000002828549407.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=29182995EB9C1B5DEADFA7C3E09E804A0382ED00421B72C45A61374350998B93)

#### Adding Events

Add the long press event to the **<canvas>** component. When the event is triggered, the value of **dataUrl** (image information returned by the **toDataURL** method) of the **<canvas>** component can be obtained and printed in the text area below.

For details about the APIs related to **promptAction**, see [@ohos.promptAction (Prompt)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction).

```
<!-- xxx.hml -->
<div class="container">
    <canvas ref="canvas1" onlongpress="getUrl"></canvas>
    <text>dataURL</text>
    <text class="content">{{ dataURL }}</text>
</div>
```

```
/* xxx.css */
.container {
    width: 100%;
    height: 100%;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    background-color: #F1F3F5;
}

canvas {
    width: 500px;
    height: 500px;
    background-color: #fdfdfd;
    border: 5px solid red;
    margin-bottom: 50px;
}

.content {
    border: 5px solid blue;
    padding: 10px;
    width: 90%;
    height: 400px;
    overflow: scroll;
}
```

```
// xxx.js
import promptAction from '@ohos.promptAction';

export default {
    data: {
        dataURL: null,
    },
    onShow() {
        let el = this.$refs.canvas1;
        let ctx = el.getContext("2d");
        ctx.strokeRect(100, 100, 300, 300);
    },
    getUrl() {
        let el = this.$refs.canvas1;
        let dataUrl = el.toDataURL();
        this.dataURL = dataUrl;
        promptAction.showToast({ duration: 2000, message: "long press,get dataURL" });
    }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/XK0qDVSjSZaHRtqiZc42dQ/en-us_image_0000002828669333.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=D5C0C08D43A8B50729224DDFA1882D813D82058F946116F788F7FE2B1EE3432E)

The **<canvas>** component cannot be created in **onInit** or **onReady**.
