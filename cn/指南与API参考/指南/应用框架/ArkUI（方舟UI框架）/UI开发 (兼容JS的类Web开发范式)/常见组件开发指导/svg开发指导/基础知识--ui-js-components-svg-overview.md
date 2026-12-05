---
title: "基础知识"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/ui-js-components-svg-overview
fileName: ui-js-components-svg-overview
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > ArkUI（方舟UI框架） > UI开发 (兼容JS的类Web开发范式) > 常见组件开发指导 > svg开发指导"
updated: "2026-11-30 07:12:04"
---
# 基础知识

svg组件主要作为svg画布的根节点使用，也可以在svg中嵌套使用。具体用法请参考[svg](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-components-svg)。

svg父组件或者svg组件需要定义宽高值，否则不进行绘制。

#### 创建svg组件

在pages/index目录下的hml文件中创建一个svg组件。

```
<!-- xxx.hml -->
<div class="container">
  <svg width="400" height="400">  </svg>
</div>
```

```
/* xxx.css */
.container{
  width: 100%;
  height: 100%;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  background-color: #F1F3F5;
}
svg{
  background-color: blue;
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/xE1YxXnLSzOojbkqDsy5xQ/zh-cn_image_0000002826631623.png?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=8559B95DFCF569B1E7964E5A1439F4284F80DB95BFF19577F7E111F0D4C19739)

#### 设置属性

通过设置width、height、x、y和viewBox属性为svg设置宽度、高度、x轴坐标、y轴坐标和svg视口。

```
<!-- xxx.hml -->
<div class="container">
  <svg width="400" height="400" viewBox="0 0 100 100">    
    <svg class="rect" width="100" height="100" x="20" y="10">    
    </svg>  
  </svg>
</div>
```

```
/* xxx.css */
.container{
  width: 100%;
  height: 100%;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  background-color: #F1F3F5;
}
svg{
  background-color: yellow;
}
.rect{
  background-color: red;
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/1vK0zmvsTNOaV2NhNVSWgQ/zh-cn_image_0000002826511685.png?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=BDFF7190EF4AD7315C70D1C5BE408A8CB9046DCC6E151574A9404D1DBFE9333E)

- x和y设置的是当前svg的x轴和y轴坐标，如果当前svg为根节点，x轴和y轴属性无效。
- viewBox的宽高和svg的宽高不一致，会以中心对齐进行缩放。
