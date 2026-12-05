---
title: "Defining Page Routes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-js-building-ui-routes
fileName: ui-js-building-ui-routes
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (JavaScript-compatible Web-like Development Paradigm) > Building the UI"
updated: "2026-12-02 11:51:09"
---
# Defining Page Routes

An application generally consists of more than one page. For example, a music application may come with a music list page and a playback page. You need to link these pages through the page router to implement redirection as required.

The page router finds the target page based on the page URI. The following describes how to implement redirection between two pages:

1. In the **Project** window, open **src** > **main** > **MainAbility**, right-click the **pages** folder, and choose **NewJS Page **from the shortcut menu to create a details page.
2. Call **router.push()** to navigate users to the **detail** page.
3. Call **router.back()** to navigate users to the **index** page.

#### Building the Page Layout

The **index** and **detail** pages each contains a **<text>** component that specifies the current page, and a **<button>** component that implements the switching between two pages. Example code in **.hml** files is as follows:

```
<!-- index.hml -->
<div class="container">
  <text class="title">This is the index page.</text>
  <button type="capsule" value="Go to the second page" class="button" onclick="launch"></button>
</div>
```

```
<!-- detail.hml -->
<div class="container">
  <text class="title">This is the detail page.</text>
  <button type="capsule" value="Go back" class="button" onclick="launch"></button>
</div>
```

#### Setting Page Styles

Set styles for the **index** and **detail** pages. Center the **<text>** and **<button>** components and space the two components with 50 pixels. The CSS code for the two pages is as follows:

```
/* index.css */
/* detail.css */
.container {
  width: 100%;
  height: 100%;
  flex-direction: column;
  justify-content: center;
  align-items: center;
}

.title {
  font-size: 50px;
  margin-bottom: 50px;
}
```

#### Implementing Redirection

To make the **launch** method of the **<button>** component take effect, the redirection logic needs to be implemented in the **.js** file of the page. Call **router.push()** to add the page URI to the route stack, that is, to jump to the page specified by the URI. You need to import the **router** module before calling the **router** method. The sample code is as follows:

```
// index.js
import router from '@ohos.router';
export default {
  launch() {
    router.push ({
      url: 'pages/detail/detail',
    });
  },
}
```

```
// detail.js
import router from '@ohos.router';
export default {
  launch() {
    this.getUIContext().getRouter().back();
  },
}
```

The figure below shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/VxucWNL8QgSEdzqJ6T9gpw/en-us_image_0000002828669287.png?HW-CC-KV=V1&HW-CC-Date=20261205T130423Z&HW-CC-Expire=31536000000&HW-CC-Sign=39D631B821D51C09902FAA2F8C186109F20407FC299E154D8CBAB4497EE65167)
