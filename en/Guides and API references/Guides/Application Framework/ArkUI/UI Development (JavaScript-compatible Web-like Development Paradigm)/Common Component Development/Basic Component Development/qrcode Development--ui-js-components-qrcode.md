---
title: "qrcode Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-js-components-qrcode
fileName: ui-js-components-qrcode
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (JavaScript-compatible Web-like Development Paradigm) > Common Component Development > Basic Component Development"
updated: "2026-12-02 11:52:10"
---
# qrcode Development

The **<qrcode>** component is used to generate and display a QR code. For details, see [qrcode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-basic-qrcode).

#### Creating a <qrcode> Component

Create a **<qrcode>** component in the .hml file under **pages/index**.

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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/aF-vw-kOS9-oplxE47T9VQ/en-us_image_0000002800269444.png?HW-CC-KV=V1&HW-CC-Date=20261205T130423Z&HW-CC-Expire=31536000000&HW-CC-Sign=76BC235ADD2395E3698CE521BD63899BF482ACD6C6AA1B13B83A7E66E97ACA50)

The **value** attribute is mandatory and must be specified.

#### Setting the Component Type

Set the **type** attribute to select the QR code type, such as rectangle or circle.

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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/0JzNhGT_ROmLd4Yb1M23ug/en-us_image_0000002800109510.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130423Z&HW-CC-Expire=31536000000&HW-CC-Sign=48F8074E25F8424A2CF71A38100312A150EBC95AA44C59DF5F58E4BBB695CF2F)

#### Setting Styles

Set the **color** and **background-color** attributes to set the color and background color of a QR code.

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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/6EhosnQ5RfSXiRRz0HbrLA/en-us_image_0000002828549403.png?HW-CC-KV=V1&HW-CC-Date=20261205T130423Z&HW-CC-Expire=31536000000&HW-CC-Sign=515A517305F4C95364CB480EBA467414B8E8BCFF271F280323603CCCCEF63715)

- If the values of **width** and **height** are different, the smaller value is used as the length of the QR code. The generated QR code is displayed centrally.
- If either **width** or **height** is set, the value is used as the length of the QR code. If neither of them is set, the default length of 200 px is used.

#### Example Scenarios

In this example, you can bind a QR code to a text box, and change the QR code by replacing the content in the text box.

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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/yBor_8EDQfyvJXdwl50zig/en-us_image_0000002828669329.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130423Z&HW-CC-Expire=31536000000&HW-CC-Sign=89D1118AE88CA4746E239F6164AF777077417A316AD93B65C5AF79435093787B)
