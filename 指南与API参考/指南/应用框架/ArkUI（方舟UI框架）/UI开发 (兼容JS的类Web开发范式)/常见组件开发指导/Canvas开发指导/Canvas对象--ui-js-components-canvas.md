---
title: "Canvas对象"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/ui-js-components-canvas
fileName: ui-js-components-canvas
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > ArkUI（方舟UI框架） > UI开发 (兼容JS的类Web开发范式) > 常见组件开发指导 > Canvas开发指导"
updated: "2026-11-30 07:12:04"
---
# Canvas对象

Canvas组件提供画布，用于自定义绘制图形。具体用法请参考[CanvasRenderingContext2D对象](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-components-canvas-canvasrenderingcontext2d)。

#### 创建Canvas组件

在pages/index目录下的hml文件中创建一个Canvas组件。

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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/ls-6AvGYSqSGETVbNWE3dQ/zh-cn_image_0000002797991746.png?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D4A24AA325275CBBCA4E4491C27CB2366366010ABCB5F41AA7BC48264969465)

- Canvas组件默认背景色与父组件的背景色一致。
- Canvas默认宽高为width: 300px，height: 150px。

#### 添加样式

Canvas组件设置宽（width）、高（height）、背景色（background-color）及边框样式（border）。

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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/gZ5StWeSRr27Cf5lGljuuA/zh-cn_image_0000002826631615.png?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=C721EB9728BF86A3837179FDEAA6FA8634AED7A1FBCAEA48F09F25E405143540)

#### 添加事件

Canvas添加长按事件，长按后可获取Canvas组件的dataUrl值（toDataURL方法返回的图片信息），打印在下方文本区域内。

promptAction相关接口参考[弹窗](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-promptaction)。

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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/0GxbtxYpQAmXxRMsODlb7g/zh-cn_image_0000002826511675.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=2205357EA5AC6113EEB6BD34C6F1146521B8C5DD0F131904D736C68CD2C6836B)

画布不支持在onInit和onReady中进行创建。
