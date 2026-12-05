---
title: "Adding Interactions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-js-building-ui-interactions
fileName: ui-js-building-ui-interactions
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (JavaScript-compatible Web-like Development Paradigm) > Building the UI"
updated: "2026-12-02 11:50:45"
---
# Adding Interactions

You can make the UI interactive by binding events to components. This topic describes how to associate a click event with **<div>**, **<text>**, and **<image>** components to build a like button, as shown below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/BXJjxlnGSNmV3piKfQYJ3w/en-us_image_0000002828669285.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130423Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C1047976A9BB410DFEEFC22329791375D47FD8EF719FF8CB8E015EAED59CA1B)

The like button is implemented by binding a click event to a **<div>** component, which contains an **<image>** component and a **<text>** component.

- The **<image>** component displays the liked or unliked state. The click event handler toggles the image source between the liked and unliked versions.
- The **<text>** component displays the number of likes, which is updated synchronously in the click event handler.

The click event is defined as a function in the JS file, which changes the state of isPressed to update the displayed image component. If isPressed is false, the number of likes increases by 1. This function takes effect on the corresponding div component in the HML file, and the styles of the child components of the like button are set in the CSS file. The following is an implementation example:

```
<!-- xxx.hml -->
<!-- Like button -->
<div>
  <div class="like" onclick="likeClick">
    <image class="like-img" src="{{likeImage}}" focusable="true"></image>
    <text class="like-num" focusable="true">{{total}}</text>
  </div>
</div>
```

```
/* xxx.css */
.like {
  width: 104px;
  height: 54px;
  border: 2px solid #bcbcbc;
  justify-content: space-between;
  align-items: center;
  margin-left: 72px;
  border-radius: 8px;
}
.like-img {
  width: 33px;
  height: 33px;
  margin-left: 14px;
}
.like-num {
  color: #bcbcbc;
  font-size: 20px;
  margin-right: 17px;
}
```

```
// xxx.js
export default {
  data: {
    likeImage: '/common/unLike.png',
    isPressed: false,
    total: 20,
  },
  likeClick() {
    var temp;
    if (!this.isPressed) {
      temp = this.total + 1;
      this.likeImage = '/common/like.png';
    } else {
      temp = this.total - 1;
      this.likeImage = '/common/unLike.png';
    }
    this.total = temp;
    this.isPressed = !this.isPressed;
  },
}
```

In addition, a variety of form components, such as switches, tags, and pickers, are available to help you create flexible and engaging interactions in your layouts.
