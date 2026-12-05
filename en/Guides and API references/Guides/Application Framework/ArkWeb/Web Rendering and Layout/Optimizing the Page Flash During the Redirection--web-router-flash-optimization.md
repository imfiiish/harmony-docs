---
title: "Optimizing the Page Flash During the Redirection"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-router-flash-optimization
fileName: web-router-flash-optimization
lang: en
section: "Guides and API references > Guides > Application Framework > ArkWeb > Web Rendering and Layout"
updated: "2026-12-02 11:49:58"
---
# Optimizing the Page Flash During the Redirection

When an app uses a router such as [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation) to navigate to a **Web** component page, flickering may occur at the bottom of the page during web page loading, which affects user experience.

#### Causes

When a router such as the **Navigation** component is used to navigate to a **Web** component page, the application determines whether to hide the system navigation bar based on the callback notification of the web page. If it decides to hide the system navigation bar, the layout of the **Web** component is adjusted accordingly. The layout adjustment process can be simplified into the following four phases:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/a4mMtmd4SKOo0bbW2Zyi6w/en-us_image_0000002800109602.png?HW-CC-KV=V1&HW-CC-Date=20261205T130426Z&HW-CC-Expire=31536000000&HW-CC-Sign=4CB20D571584446FCFB75B1B1AB4F222B1CD68CD0EBDC036404D207E34E8585D)

Description of the four states in the figure (from left to right):

1. The application is routed to the web page. The top of the page is the system navigation bar, and the bottom is the **Web** component. In this case, the web page can be loaded properly.
2. During web page loading, the system invokes a callback to notify the application to hide the system navigation bar and switch to the navigation bar on the web page. In this case, the system navigation bar is hidden, the layout of the **Web** component is adjusted accordingly, and the background color (for example, gray) of the **Web** component is initially displayed at the bottom of the page.
3. The web page continues to be loaded and displayed based on the new size. The background color (for example, white) of the HTML page is displayed first.
4. Finally, the web page content is completely loaded, and the complete HTML web page content is displayed.

In the preceding process, if the background color of the **Web** component is different from that of the web page, flashes may occur during the navigation. The flash probability depends on the complexity of the web page and network conditions.

#### Optimization

To avoid visual flashes and improve user experience, you can set the background color of the **Web** component to the same as that of the web page. For example, when the background color of a **Web** component is set to white

and the background color of the web page is gray, white flashes may occur when a user navigates to a new web page. In this case, you can set the background color of the **Web** component to gray.

Example of setting the background color of the **Web** component to gray (the default background color is white):

```
Web({ src: $rawfile('xxx.html'),  controller: this.webController})
  .backgroundColor(Color.Gray)
```
