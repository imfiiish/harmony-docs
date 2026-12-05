---
title: "menu Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-js-components-menu
fileName: ui-js-components-menu
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (JavaScript-compatible Web-like Development Paradigm) > Common Component Development > Basic Component Development"
updated: "2026-12-02 11:52:10"
---
# menu Development

The <menu> component serves as a temporary pop-up window to display operations that users can perform. For details, see [menu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-basic-menu).

#### Creating a <menu> Component

Create a **<menu>** component in the .hml file under **pages/index** and add the **target**, **type**, and **title** attributes.

```
<!-- xxx.hml-->
<div class="container">
  <text class="title-text" id="textId">show menu</text>
  <menu target="textId" type="click" title="title">
    <option value="Item 1">Item 1</option>
    <option value="Item 2">Item 2</option>
    <option value="Item 3">Item 3</option>
  </menu>
</div>
```

```
/* xxx.css */
.container{
  width: 100%;
  height: 100%;
  flex-direction: column;
  background-color: #F1F3F5;
  align-items: center;
  justify-content: center;
  width: 100%;
}
.title-text{
  font-size: 35px;
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/QNWwquYlSyeZB8lmUl4WKA/en-us_image_0000002800109506.png?HW-CC-KV=V1&HW-CC-Date=20261205T130423Z&HW-CC-Expire=31536000000&HW-CC-Sign=99ADDEB74D0AD980113E06970FCF927D13D2E7E4FFDF20CD325DA1C3C17AA747)

- The **<menu>** component supports only the [option](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-basic-option) child component.
- The **<menu>** component does not support the **focusable** and **disabled** attributes.

#### Setting Styles

Set the style for the **<menu>** component, such as the font color, size, and character spacing.

```
<!-- xxx.hml-->
<div class="container">
  <text class="title-text" id="textId">show menu</text>
  <menu target="textId" type="click" title="title">
    <option value="Item 1">Item 1</option>
    <option value="Item 2">Item 2</option>
    <option value="Item 3">Item 3</option>
  </menu>
</div>
```

```
/* xxx.css */
.container{
  width: 100%;
  height: 100%;
  flex-direction: column;
  background-color: #F1F3F5;
  align-items: center;
  justify-content: center;
  width: 100%;
}
.title-text{
  font-size: 35px;
  background-color: #5a5aee;
  color: white;
  width: 70%;
  text-align: center;
  height: 85px;
  border-radius: 12px;
}
.menu{
  text-color: blue;
  font-size: 35px;
  letter-spacing: 2px;
}
option{
  color: #6a6aef;
  font-size: 30px;
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/o-9_ZvNQREObnmnTYbMa_A/en-us_image_0000002828549399.png?HW-CC-KV=V1&HW-CC-Date=20261205T130423Z&HW-CC-Expire=31536000000&HW-CC-Sign=0AC8EC96A27E02AB0D1E96CF439E59861662CAD52A8419F85C8BE963FCEB0FF6)

#### Binding Events

Bind the **oncancel** event to the **<menu>** component. (The event is triggered when an operation is canceled.)

```
<!-- xxx.hml-->
<div class="container">
  <text  class="title-text" id="textId" onclick="textClick">show menu</text>
  <menu  title="title" oncancel="cancel" id="menuId">
    <option value="Item 1">Item 1</option>
    <option value="Item 2">Item 2</option>
    <option value="Item 3">Item 3</option>
  </menu>
</div>
```

```
/* xxx.css */
.container{
  width: 100%;
  height: 100%;
  flex-direction: column;
  background-color: #F1F3F5;
  width: 100%;
}
.title-text{
  font-size: 35px;
  background-color: #5a5aee;
  color: white;
  width: 70%;
  text-align: center;
  height: 85px;
  border-radius: 12px;
  margin-top: 500px;
  margin-left: 15%;
}
menu{
  text-color: blue;
  font-size: 35px;
  letter-spacing: 2px;
}
option{
  color: #6a6aef;
  font-size: 30px;
}
```

```
// xxx.js
export default {
  cancel() {
    this.getUIContext().getPromptAction().showToast({
      message: "cancel"
    })
  },
  textClick() {
    this.$element("menuId").show({ x: 175,y: 590 });
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/CYIY1xbbRtuCig0GPI3-uQ/en-us_image_0000002828669325.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130423Z&HW-CC-Expire=31536000000&HW-CC-Sign=5EB8982CB3DE0DE02A7B85EC2C4CF8C3A3C308B139323B63967D72EB226FFB3B)
