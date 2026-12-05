---
title: "slider Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-js-components-slider
fileName: ui-js-components-slider
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (JavaScript-compatible Web-like Development Paradigm) > Common Component Development > Basic Component Development"
updated: "2026-12-02 11:52:08"
---
# slider Development

The **<slider>** component is used to quickly adjust settings, such as the volume and brightness. For details, see [slider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-basic-slider).

#### Creating a <slider> Component

Create a **<slider>** component in the .hml file under **pages/index**.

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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/MIxXVc_cQJuYWk9n4x-o0g/en-us_image_0000002828549391.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130423Z&HW-CC-Expire=31536000000&HW-CC-Sign=B2926D97E41CFD04905F832A815F3B5A1D434176BA67525A4985BDDA8102E5AB)

#### Setting Styles and Attributes

The slider component uses the color, scrollbar-color, and background-color styles to set the background color, scrollbar color, and background color of the slider, respectively.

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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ee/v3/uaHJrM8CRXWL0oLjYu8V_g/en-us_image_0000002828669317.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130423Z&HW-CC-Expire=31536000000&HW-CC-Sign=69BE9168A45624DF7EA4682BB1BA506E6E3333214083F8AE1E6E5D3F942BB7CE)

Add the **min**, **max**, **value**, **step**, and **mode** attributes to set the minimum value, maximum value, initial value, step, and style of the slider.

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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/nmTQn89lTZuagTOIYlfcng/en-us_image_0000002800269434.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130423Z&HW-CC-Expire=31536000000&HW-CC-Sign=D8727ABFFE37CD12B6D2CDAA20EF1DA22FF15DDEC6DBF4D6D93F43B6C49BE6FE)

The **mode** attribute indicates the slider style. The options are as follows:

- **outset**: The slider is on the slider bar.
- **inset**: The slider is inside the sliding bar.

#### Binding Events

Add the **change** event to the **<slider>** component and pass the **ChangeEvent** parameter when adding the event.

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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/wHgWMte6SuObI7kh76jaAQ/en-us_image_0000002800109500.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130423Z&HW-CC-Expire=31536000000&HW-CC-Sign=2D5C90FFAF1549ADBB94806649E8B9B6F9F8AE7C058FB250F47952F387DFD74F)

#### Example Scenario

Adjust the value of the slider to change the image size and dynamically print the width and height of the current image.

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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/OJRtAZ8lRWWQjYezCH9WZQ/en-us_image_0000002828549393.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130423Z&HW-CC-Expire=31536000000&HW-CC-Sign=19E7C05C7F8302F4DCB2C88CF6D35DDFA4FAE4EE2BE063957E18A185206564CB)
