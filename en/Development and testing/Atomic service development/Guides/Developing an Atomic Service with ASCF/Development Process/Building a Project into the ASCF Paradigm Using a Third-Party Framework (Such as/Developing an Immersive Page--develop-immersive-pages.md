---
title: "Developing an Immersive Page"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/develop-immersive-pages
fileName: develop-immersive-pages
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > Development Process > Building a Project into the ASCF Paradigm Using a Third-Party Framework (Such as uni-app and Taro)"
updated: "2026-11-19 02:50:14"
---
# Developing an Immersive Page

#### Implementation

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/bsvMJnM0RxmicERxeCo4iA/en-us_image_0000002818195099.png?HW-CC-KV=V1&HW-CC-Date=20261205T130650Z&HW-CC-Expire=31536000000&HW-CC-Sign=1736DA8C13AACD9A81FCDBC76193AEA3AF631317B1F55ADA199AAB4FBD40BE31)

The immersive page of an atomic service is divided into three parts:

- Status bar
- Atomic service page
- Navigation bar

The immersive experience is achieved by extending an atomic service page to the status bar and navigation bar while maintaining their full functionality and preventing conflicts with the page content. Specifically, an area that allows for operations in the atomic-service is defined as a safe area, and content is properly adapted to avoid overlapping with the status bar and navigation bar to achieve immersive rendering.

#### Global Configuration

Before customizing the status bar and navigation bar, change the value of **navigationStyle** in the **app.json** file to **custom**.

```
{
  "pages": ["page/index/index"],
  "window": {
    "navigationStyle": "custom"
  }
}
```

#### Avoidance for Safe Area

The **TabBar** component automatically avoids overlapping with the navigation bar at the bottom.

#### Solution 1: Using Custom Styles of the Status Bar and Navigation Bar

1. Obtain the heights of the status bar and navigation bar through APIs.
  You can call **has.getSystemInfoSync()** or **has.getSystemInfo()** to obtain the height of the status bar at the top (**statusBarHeight**) and the height of the navigation bar at the bottom (**indicatorHeight**) for calculating the safe area. The following uses **has.getSystemInfoSync()** as an example.
  ```
  try {
    let res = has.getSystemInfoSync();
    // Obtain the heights of the status bar and navigation bar.
    console.info(`getSystemInfoSync res.indicatorHeight: ${res?.indicatorHeight}, res.statusBarHeight: ${res?.statusBarHeight}`);
  } catch (err) {
    console.error('getSystemInfoSync fail', err);
  };
  ```
2. Customize styles for avoidance.
  Customize the styles of the status bar and navigation bar. Use the **statusBarHeight** value obtained in step 1 as the height of the status bar and the **indicatorHeight** value as the height of the navigation bar for padding to implement immersive adaptation.

#### Solution 2: Using the **env()** Function

You can use the **env()** function for adaptation with the following four predefined variables:

- **safe-area-inset-top**: distance from the safe area to the top edge
- **safe-area-inset-bottom**: distance from the safe area to the bottom edge
- **safe-area-inset-left**: distance from the safe area to the left edge
- **safe-area-inset-right**: distance from the safe area to the right edge

```
.css_body {
  padding-bottom: env(safe-area-inset-bottom);
  padding-top: env(safe-area-inset-top);
}
```
