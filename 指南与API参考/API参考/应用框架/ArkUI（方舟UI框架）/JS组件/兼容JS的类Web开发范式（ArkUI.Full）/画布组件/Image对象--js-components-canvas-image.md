---
title: "Image对象"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-components-canvas-image
fileName: js-components-canvas-image
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > ArkUI（方舟UI框架） > JS组件 > 兼容JS的类Web开发范式（ArkUI.Full） > 画布组件"
updated: "2026-11-30 07:23:16"
---
# Image对象

从API version 4开始支持。后续版本如有新增内容，则采用上角标单独标记该内容的起始版本。

图片对象。

#### 属性

| 属性 | 类型 | 默认值 | 必填 | 描述 |
| --- | --- | --- | --- | --- |
| src | string | - | 是 | 图片资源的路径。 |
| width | <length> | 0px | 否 | 图片的宽度。 |
| height | <length> | 0px | 否 | 图片的高度。 |
| onload | Function | - | 否 | 图片加载成功后触发该事件，无参数。 |
| onerror | Function | - | 否 | 图片加载失败后触发该事件，无参数。 |

#### 示例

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
        // 图片路径建议放在common目录下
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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/65LOHPyLRaiXWIWTTRonAQ/zh-cn_image_0000002826634093.png?HW-CC-KV=V1&HW-CC-Date=20261205T121234Z&HW-CC-Expire=31536000000&HW-CC-Sign=EFB6ECA5E2929B0668C8AF5ED39E2CC90D4B8ADFA9E8B67C8997AACF6FD5D9F4)
