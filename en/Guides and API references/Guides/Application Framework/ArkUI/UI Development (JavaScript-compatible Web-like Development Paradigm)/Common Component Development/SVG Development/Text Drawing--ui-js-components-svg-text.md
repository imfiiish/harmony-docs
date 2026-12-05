---
title: "Text Drawing"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-js-components-svg-text
fileName: ui-js-components-svg-text
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (JavaScript-compatible Web-like Development Paradigm) > Common Component Development > SVG Development"
updated: "2026-12-02 11:51:52"
---
# Text Drawing

The **svg** component can also be used to draw text.

#### Text

- The text content must be written in the **<text>** area. The **<tspan>** child element label can be nested.
- **<text>** can be nested only by the parent element label **svg**.
- Only the default font **sans-serif** is supported.

Set the following attributes to define text styles: **x** (X coordinate), **y** (Y coordinate), **dx** (x-axis offset of the text), **dy** (y-axis offset of the text), **fill** (font fill color), **stroke** (text border color), and **stroke-width** (text border width).

```
<!-- xxx.hml -->
<div class="container">
  <svg>
    <text x="200" y="300" font-size="80px" fill="blue" >Hello World</text>    <text x="200" y="300" dx="20" dy="80" font-size="80px" fill="blue" fill-opacity="0.5" stroke="red" stroke-width="2">Hello World</text>
    <text x="20" y="550" fill="#D2691E">
      <tspan dx="40" fill="red" font-size="80" fill-opacity="0.4">Hello World </tspan>
    </text>
  </svg>
</div>
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/2N1-IfriRHaAb9B9Q7bwZQ/en-us_image_0000002828549417.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=30028273627CAB2A67919D5BE4260797D14ADAA1FA812367D56F5BBD8CBBF62F)

#### Drawing Text Along the Path

The textpath text is drawn along the path specified by the path attribute.

```
<!-- xxx.hml -->
<div class="container">
  <svg fill="#00FF00" x="100" y="400">
    <path d="M40,360 Q360,360 360,180 Q360,20 200,20 Q40,40 40,160 Q40,280 180,180 Q180,180 200,100" stroke="red" fill="none"></path>
      <text>
        <textpath fill="blue" startOffset="20%" path="M40,360 Q360,360 360,180 Q360,20 200,20 Q40,40 40,160 Q40,280 180,180 Q180,180 200,100" font-size="30px">
          This is textpath test.
        </textpath>
      </text>
  </svg>
</div>
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/PH38Jk1CQ9OXHEx2yF6V_A/en-us_image_0000002828669343.png?HW-CC-KV=V1&HW-CC-Date=20261205T130424Z&HW-CC-Expire=31536000000&HW-CC-Sign=6D6968B1E2F62E6B8DF607961075BCD8BF712C0FF1F196582C2F6FF82FEDE3EA)
