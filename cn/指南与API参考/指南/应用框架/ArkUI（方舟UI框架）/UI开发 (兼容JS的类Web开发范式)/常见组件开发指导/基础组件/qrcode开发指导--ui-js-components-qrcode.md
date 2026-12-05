---
title: "qrcode开发指导"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/ui-js-components-qrcode
fileName: ui-js-components-qrcode
lang: cn
section: "指南与API参考 > 指南 > 应用框架 > ArkUI（方舟UI框架） > UI开发 (兼容JS的类Web开发范式) > 常见组件开发指导 > 基础组件"
updated: "2026-11-30 07:13:14"
---
# qrcode开发指导

生成并显示二维码，具体用法请参考[qrcode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-components-basic-qrcode)。

#### 创建qrcode组件

在pages/index目录下的hml文件中创建一个qrcode组件。

```
<!-- xxx.hml-->
<div class="container">
  <qrcode value="Hello"></qrcode>
</div>
```

```
/* xxx.css */
.container {
  width: 100%;
  height: 100%;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  background-color: #F1F3F5;
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/Y_FC9H1nQ-uvnSYQLxAhww/zh-cn_image_0000002798151670.png?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D59A74AFFB9B4FC8E6529771B4647897AD4ECAA3A34387C64BC3AB30A249CD9)

qrcode组件在创建的时候value的值为必填项。

#### 设置组件类型

通过设置qrcode的type属性来选择二维码类型，如定义qrcode为矩形二维码、圆形二维码。

```
<!-- xxx.hml-->
<div class="container">
  <select onchange="settype">
    <option for="{{bcol_list}}" value="{{$item}}">{{$item}}</option>
  </select>
  <qrcode value="Hello" type="{{qr_type}}"></qrcode>
</div>
```

```
/* xxx.css */
.container {
  width: 100%;
  height: 100%;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  background-color: #F1F3F5;
}
select{
  margin-top: 50px;
  margin-bottom: 50px;
}
```

```
// index.js
export default {
  data: {
    qr_type: 'rect',
    bcol_list: ['rect','circle']
  },
  settype(e) {
    this.qr_type = e.newValue
  },
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/-lqHXovKQPW83rG8GVXG0g/zh-cn_image_0000002797991742.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=D916F80024EB2EABDE249FC9784E06071F11D50BAC7EAED0040BB091C321F8E1)

#### 设置样式

通过color和background-color样式为二维码设置显示颜色和背景颜色。

```
<!-- xxx.hml-->
<div class="container">
  <qrcode value="Hello" type="rect"></qrcode>
</div>
```

```
/* xxx.css */
.container {
  width: 100%;
  height: 100%;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  background-color: #F1F3F5;
}
qrcode{
  width: 300px;
  height: 300px;
 color: blue;  background-color: #ffffff;
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/3J80ow0jShKKzBJGWwhB2w/zh-cn_image_0000002826631611.png?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=815C95BEBF64177D4D530B57AF8C7A3DF1882970FA0BDB859F4043DA6398E013)

- width和height不一致时，取二者较小值作为二维码的边长，且最终生成的二维码居中显示。
- width和height只设置一个时，取设置的值作为二维码的边长。都不设置时，使用200px作为默认边长。

#### 场景示例

在本场景中将二维码与输入框绑定，通过改变输入框的内容改变二维码。

```
<!-- xxx.hml-->
<div class="container">
  <input style="margin-bottom: 100px;" onchange="change"></input>
  <qrcode value="{{textVal}}"></qrcode>
</div>
```

```
/* xxx.css */
.container {
  width: 100%;
  height: 100%;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  background-color: #F1F3F5;
}
qrcode{
  width: 400px;
  height: 400px;
}
```

```
// index.js
export default {
  data: {
    textVal: ''
  },
  change(e){
    this.textVal = e.value
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/lao5I3r5RvSYWi0aXUEHyQ/zh-cn_image_0000002826511671.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121145Z&HW-CC-Expire=31536000000&HW-CC-Sign=129FC82E4B6CDCBAE675D3138D8F27CC3470EDC6B2435742068CA98CBD75C9EF)
