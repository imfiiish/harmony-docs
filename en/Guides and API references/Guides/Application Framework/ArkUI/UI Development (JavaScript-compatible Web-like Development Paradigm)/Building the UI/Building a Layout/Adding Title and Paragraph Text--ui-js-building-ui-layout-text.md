---
title: "Adding Title and Paragraph Text"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-js-building-ui-layout-text
fileName: ui-js-building-ui-layout-text
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (JavaScript-compatible Web-like Development Paradigm) > Building the UI > Building a Layout"
updated: "2026-12-02 11:51:35"
---
# Adding Title and Paragraph Text

The **<text>** component is most commonly used to display text in title and paragraph areas. You can set attributes and styles for a **<text>** component and add the text to be displayed between the **<text>** and **</text>** tags. For details about the attributes and styles, see [text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-basic-text). The following is an example of adding title and paragraph text on a page:

```
<!-- xxx.hml -->
<div class="container">
  <text class="title-text">{{headTitle}}</text>
  <text class="paragraph-text">{{paragraphFirst}}</text>
  <text class="paragraph-text">{{paragraphSecond}}</text>
</div>
```

```
/* xxx.css */
.container {
  flex-direction: column;
  margin-top: 20px;
  margin-left: 30px;
}
.title-text {
  color: #1a1a1a;
  font-size: 50px;
  margin-top: 40px;
  margin-bottom: 20px;
  font-weight: 700;
}
.paragraph-text {
  width: 95%;
  color: #000000;
  font-size: 35px;
  line-height: 60px;
}
```

```
// xxx.js
export default {
  data: {
    headTitle: 'Capture the Beauty in Moment',
    paragraphFirst: 'Capture the beauty of light during the transition and fusion of ice and water. At the instant of movement and stillness, softness and rigidity, force and beauty, condensing moving moments.',
    paragraphSecond: 'Reflecting the purity of nature, the innovative design upgrades your visual entertainment and ergonomic comfort. Effortlessly capture what you see and let it speak for what you feel.',
  },
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/PA6Fut55RCqEFjhamb9n3w/en-us_image_0000002828549359.png?HW-CC-KV=V1&HW-CC-Date=20261205T130423Z&HW-CC-Expire=31536000000&HW-CC-Sign=B7493BBAB91A6EB80F99E5BCABB03E4ABF292327BE183BB5795D792569736AC8)
