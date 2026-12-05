---
title: "tabs Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-js-component-tabs
fileName: ui-js-component-tabs
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (JavaScript-compatible Web-like Development Paradigm) > Common Component Development > Container Component Development"
updated: "2026-12-02 11:51:57"
---
# tabs Development

The **<tabs>** component is a common UI component for navigation. It allows quick access to different functions of an app. For details, see [tabs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-container-tabs).

#### Creating Tabs

Create a **<tabs>** component in the .hml file under **pages/index**.

```
<!-- xxx.hml -->
<div class="container">
    <tabs>
        <tab-bar>
            <text>item1</text>
            <text>item2</text>
        </tab-bar>
        <tab-content class="tabContent">
            <div class="text">
                <text>content1</text>
            </div>
            <div class="text">
                <text>content2</text>
            </div>
        </tab-content>
    </tabs>
</div>
```

```
/* xxx.css */
.container {
  flex-direction: column;
  justify-content: center;
  align-items: center;
  background-color: #F1F3F5;
}
.tabContent{
  width: 100%;
  height: 100%;
}
.text{
  width: 100%;
  height: 100%;
  justify-content: center;
  align-items: center;
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/Td4FXLvZQTqx8IrB2LXYiA/en-us_image_0000002800109478.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130423Z&HW-CC-Expire=31536000000&HW-CC-Sign=FBFCAEC3BE9F95BDDA149F492404CBBC951F8F7987A649EEF58F000243B7DA32)

#### Setting Styles

Set the background color, border, and tab-content layout of the tabs.

```
<!-- xxx.hml -->
<div class="container">
  <tabs class="tabs">
    <tab-bar class="tabBar">
      <text class="tabBarItem">item1</text>
      <text class="tabBarItem">item2</text>
    </tab-bar>
    <tab-content class="tabContent">
      <div class="tabContent">
        <text>content1</text>
      </div>
      <div class="tabContent" >
        <text>content2</text>
      </div>
    </tab-content>
  </tabs>
</div>
```

```
/* xxx.css */
.container {
  flex-direction: column;
  justify-content: flex-start;
  align-items: center;
 background-color:#F1F3F5;
}
.tabs{
  margin-top: 20px;
 border: 1px solid #2262ef;
  width: 99%;
  padding: 10px;
}
.tabBar{
  width: 100%;
  border: 1px solid #78abec;
}
.tabContent{
  width: 100%;
  margin-top: 10px;
  height: 300px;
  color: blue;
  justify-content: center;
  align-items: center;
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/e67W1-_pRWGYdUX9JiutrA/en-us_image_0000002828549371.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130423Z&HW-CC-Expire=31536000000&HW-CC-Sign=E944375D54A3B6033AA01D5B3E548B7FB778150302D0CEEAEE42920E7F883C1A)

#### Displaying the Tab Index

Add the **change** event for the **<tabs>** component to display the index of the current tab after tab switching.

```
<!-- xxx.hml -->
<div class="container" style="background-color:#F1F3F5;">
  <tabs class="tabs" onchange="tabChange">
    <tab-bar class="tabBar">
      <text class="tabBarItem">item1</text>
      <text class="tabBarItem">item2</text>
    </tab-bar>
    <tab-content class="tabContent">
      <div>
        <image src="common/images/bg-tv.jpg" style="object-fit: contain;"> </image>
      </div>
      <div>
        <image src="common/images/img1.jpg" style="object-fit: contain;"> </image>
      </div>
    </tab-content>
  </tabs>
</div>
```

```
// xxx.js
import promptAction from '@ohos.promptAction';
export default {
  tabChange(e){
    promptAction.showToast({
      message: "Tab index: " + e.index
    })
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/ewx0Rs82TR61XgVaxSOLXg/en-us_image_0000002828669297.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130423Z&HW-CC-Expire=31536000000&HW-CC-Sign=DD99553C5735C2CF64D732BB3A940DDB20181A24738E2866957A7658B0E9A75F)

The **tabs** child component supports only one [<tab-bar>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-container-tab-bar) and one [<tab-content>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-container-tab-content).

#### Example Scenario

In this example, you can switch between tabs and the active tab has the title text in red with an underline below.

Use the **<tabs>**, **<tab-bar>**, and **<tab-content>** components to implement tab switching. Then define the arrays and attributes. Add the **change** event to change the attribute values in the arrays so that the active tab has a different font color and an underline.

```
<!-- xxx.hml -->
<div class="container">
  <tabs onchange="changeTabactive">
    <tab-content>
      <div class="item-container" for="data.list">
        <div if="{{$item.title=='List1'?true:false}}">
          <image src="common/images/bg-tv.jpg" style="object-fit: contain;"> </image>
        </div>
        <div if="{{$item.title=='List2'?true:false}}">
          <image src="common/images/img1.jpg" style="object-fit: none;"> </image>
        </div>
        <div if="{{$item.title=='List3'?true:false}}">
          <image src="common/images/img2.jpg" style="object-fit: contain;"> </image>
        </div>
      </div>
    </tab-content>
    <tab-bar class="tab_bar mytabs" mode="scrollable">
      <div class="tab_item" for="data.list">
        <text style="color: {{$item.color}};">{{$item.title}}</text>
        <div class="underline-show" if="{{$item.show}}"></div>
        <div class="underline-hide" if="{{!$item.show}}"></div>
      </div>
    </tab-bar>
  </tabs>
</div>
```

```
/* xxx.css */
.container{
width: 100%;
height: 100%;
background-color:#F1F3F5;
}
.tab_bar {
  width: 100%;
  height: 150px;
}
.tab_item {
  height: 30%;
  flex-direction: column;
  align-items: center;
}
.tab_item text {
  font-size: 32px;
}
.item-container {
  justify-content: center;
  flex-direction: column;
}
.underline-show {
  height: 2px;
  width: 160px;
  background-color: #FF4500;
  margin-top: 7.5px;
}
.underline-hide {
  height: 2px;
  margin-top: 7.5px;
  width: 160px;
}
```

```
// xxx.js
export default {
  data() {
    return {
      data: {
        color_normal: '#878787',
        color_active: '#ff4500',
        show: true,
        list: [{
          i: 0,
          color: '#ff4500',
          show: true,
          title: 'List1'
        }, {
          i: 1,
          color: '#878787',
          show: false,
          title: 'List2'
        }, {
           i: 2,
           color: '#878787',
           show: false,
           title: 'List3'
        }]
      }
    }
  },
  changeTabactive (e) {
    for (let i = 0; i < this.data.list.length; i++) {
      let element = this.data.list[i];
      element.show = false;
      element.color = this.data.color_normal;
      if (i === e.index) {
        element.show = true;
        element.color = this.data.color_active;
      }
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/AeHy8p2BTSmtumAF6e3QZQ/en-us_image_0000002800269414.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130423Z&HW-CC-Expire=31536000000&HW-CC-Sign=F54DC4B3531F6065557D386C59A3EB0664EE4E1205095538403516D03FD55DCF)
