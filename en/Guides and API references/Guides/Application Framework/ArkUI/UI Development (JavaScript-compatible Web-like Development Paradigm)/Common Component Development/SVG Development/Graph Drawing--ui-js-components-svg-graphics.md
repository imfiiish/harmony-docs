---
title: "Graph Drawing"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-js-components-svg-graphics
fileName: ui-js-components-svg-graphics
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (JavaScript-compatible Web-like Development Paradigm) > Common Component Development > SVG Development"
updated: "2026-12-02 11:51:36"
---
# Graph Drawing

The **svg** component can be used to draw common shapes and line segments, such as rectangles (<rect>), circles (<circle>), and lines (<line>). For details about supported shape styles, refer to [svg](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg).

The following example demonstrates how to draw different shapes and stitch them to form a house graph.

```
<!-- xxx.hml -->
<div class="container">
  <svg width="1000" height="1000">
    <polygon points="100,400 300,200 500,400" fill="red"></polygon>     // Roof
    <polygon points="375,275 375,225 425,225 425,325" fill="orange"></polygon>   // Chimney
    <rect width="300" height="300" x="150" y="400" fill="orange">      // House
    </rect>
    <rect width="100" height="100" x="180" y="450" fill="white">    //Window
    </rect>
    <line x1="180" x2="280" y1="500" y2="500" stroke-width="4" fill="white" stroke="black"></line>     // Window frame
    <line x1="230" x2="230" y1="450" y2="550" stroke-width="4" fill="white" stroke="black"></line>     // Window frame
    <polygon points="325,700 325,550 400,550 400,700" fill="red"></polygon>     // Door
    <circle cx="380" cy="625" r="20" fill="black"></circle>      // Doorknob
  </svg>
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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/M7GEEL9AQiSj1WzHH19ing/en-us_image_0000002800269460.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=232887504079A97FDE788F5FE23AB5B1451674BB75C5B1718BDF4F7B58C7F239)
