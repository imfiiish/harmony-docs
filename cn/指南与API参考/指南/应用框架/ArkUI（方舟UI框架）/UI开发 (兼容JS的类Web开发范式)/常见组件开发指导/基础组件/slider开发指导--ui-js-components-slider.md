---
title: "slider开发指导"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/ui-js-components-slider
fileName: ui-js-components-slider
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > ArkUI（方舟UI框架） > UI开发 (兼容JS的类Web开发范式) > 常见组件开发指导 > 基础组件"
updated: "2026-11-30 07:13:08"
---
# slider开发指导

slider为滑动条组件，用来快速调节音量、亮度等。具体用法请参考[slider](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-components-basic-slider)。

#### 创建slider组件

在pages/index目录下的hml文件中创建一个slider组件。

```
<!-- xxx.hml -->
<div class="container">
  <slider></slider>
</div>
```

```
/* xxx.css */
.container {
  width: 100%;
  height: 100%;
  background-color: #F1F3F5;
  flex-direction: column;
  justify-content: center;
  align-items: center;
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/aY-HzIsnT72DvjxCNUYYRg/zh-cn_image_0000002797991730.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121144Z&HW-CC-Expire=31536000000&HW-CC-Sign=71A9C712FB4EF0844DC9BCC7A09FE37F8D41823F890B9A0935872C184D91D7D0)

#### 设置样式和属性

slider组件通过color、scrollbar-color、background-color样式分别为滑动条设置背景颜色、滚动条颜色和背景颜色。

```
<!-- xxx.hml -->
<div class="container">
  <slider class= "sli"></slider>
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
.sli{
  color: #fcfcfc;
  scrollbar-color: aqua;
  background-color: #b7e3f3;
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/rD-Kv5cUT9uIIRmdNiKNSw/zh-cn_image_0000002826631599.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121144Z&HW-CC-Expire=31536000000&HW-CC-Sign=1081AB1370610444704E89466289F894341716A63AE1766FD89316A2067358F6)

通过添加min、max、value、step、mode属性分别为滑动条设置最小值、最大值、初始值、滑动步长和滑动条样式。

```
<!-- xxx.hml -->
<div class="container">
  <slider min="0" max="100" value="1" step="2" mode="inset" showtips="true"></slider>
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
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9/v3/yg7a16R7RKuDirnu2CNMhg/zh-cn_image_0000002826511659.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121144Z&HW-CC-Expire=31536000000&HW-CC-Sign=B2A95B23ACE59D7426D61DEE74BC311D658CF0B4B3C87F7D9D11E3655F8E9A69)

mode属性为滑动条样式，可选值为：

- outset：滑块在滑杆上。
- inset：滑块在滑杆内。

#### 绑定事件

向slider组件添加change事件，添加时需要传入ChangeEvent参数。

```
<!-- xxx.hml -->
<div class="container">
  <text>slider start value is {{startValue}}</text>
  <text>slider current value is {{currentValue}}</text>
  <text>slider end value is {{endValue}}</text>
  <slider min="0" max="100" value="{{value}}" onchange="setValue"></slider>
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
```

```
// xxx.js
export default {
  data: {
    value: 0,
    startValue: 0,
    currentValue: 0,
    endValue: 0,
  },
  setValue(e) {
    if (e.mode === "start") {
      this.value = e.value;
      this.startValue = e.value;
    } else if (e.mode === "move") {
      this.value = e.value;
      this.currentValue = e.value;
    } else if (e.mode === "end") {
      this.value = e.value;
      this.endValue = e.value;
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/FnzX8JelS5-e3ELbfX6rtA/zh-cn_image_0000002798151660.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121144Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E89B02F6D3C4FFA433343B9D95328D6A5861791851F82C06EC732EBD15A01D8)

#### 场景示例

开发者可以通过调整滑动条的值来改变图片大小，并且动态打印当前图片的宽和高。

```
<!-- xxx.hml -->
<div class="container">
  <image src="common/landscape3.jpg" style=" width: {{WidthVal}}px;height:{{HeightVal}}px;margin-top: -150px;"></image>
  <div class="text">
    <slider min="0" max="100" value="{{value}}" onchange="setValue"></slider>
    <text>The width of this picture is {{WidthVal}}</text>
    <text>The height of this picture is {{HeightVal}}</text>
  </div>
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
.text{
  flex-direction: column;
  justify-content: center;
  align-items: center;
  position: fixed;
  top: 65%;
}
.text{
  margin-top: 30px;
}
```

```
// xxx.js
export default{
  data: {
    value: 0,
    WidthVal: 200,
    HeightVal: 200
  },
  setValue(e) {
    this.WidthVal = 200 + e.value;
    this.HeightVal = 200 + e.value;
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/Vbb93JUoQbSz5gEUK6_bgg/zh-cn_image_0000002797991732.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121144Z&HW-CC-Expire=31536000000&HW-CC-Sign=8F2C7C9E0C74C47C87EF9A9149F67158CF6DA40E0714B7663E5DD0BB961484BF)
