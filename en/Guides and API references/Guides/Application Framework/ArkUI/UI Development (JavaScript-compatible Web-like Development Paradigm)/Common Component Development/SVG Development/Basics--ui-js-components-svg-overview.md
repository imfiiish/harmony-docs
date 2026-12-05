---
title: "Basics"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-js-components-svg-overview
fileName: ui-js-components-svg-overview
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (JavaScript-compatible Web-like Development Paradigm) > Common Component Development > SVG Development"
updated: "2026-12-02 11:51:27"
---
# Basics

The **<svg>** component is used as the root node of the SVG canvas and can be nested in the SVG. For details, see [svg](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-svg).

The width and height must be defined for the **<svg>** parent component or **<svg>** component. Otherwise, the component is not drawn.

#### Creating an <svg> Component

Create an **<svg>** component in the .hml file under **pages/index**.

```
<!-- xxx.hml -->
<div class="container">
  <svg width="400" height="400">  </svg>
</div>
```

```
/* xxx.css */
.container{
  width: 100%;
  height: 100%;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  background-color: #F1F3F5;
}
svg{
  background-color: blue;
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/kEuCfUsBTBi2jBA2epg_Ig/en-us_image_0000002828549415.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=0DF4FE908EB7ED9C3D4C144F36166C3B8EF3FBEF725DCF1FAA4FCBBDA4B70025)

#### Setting Attributes

Set the **width**, **height**, **x**, **y**, and **viewBox** attributes to define the width, height, x-coordinate, y-coordinate, and SVG viewport of the **<svg>** component.

```
<!-- xxx.hml -->
<div class="container">
  <svg width="400" height="400" viewBox="0 0 100 100">    
    <svg class="rect" width="100" height="100" x="20" y="10">    
    </svg>  
  </svg>
</div>
```

```
/* xxx.css */
.container{
  width: 100%;
  height: 100%;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  background-color: #F1F3F5;
}
svg{
  background-color: yellow;
}
.rect{
  background-color: red;
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/G0vl6dRLSAi5KDTt4S62PQ/en-us_image_0000002828669341.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=0A1ABA770BDB12C943624E13F01851A8667976DC00B040792B8BB267C881A3B5)

- If the **<svg>** component is the root node, the x-axis and y-axis attributes are invalid.
- If the width and height of **viewBox** are inconsistent with those of the **<svg>** component, the view box will be scaled in center-aligned mode.
