---
title: "stack"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-container-stack
fileName: js-components-container-stack
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript-compatible Web-like Development Paradigm (ArkUI.Full) > Container Components"
updated: "2026-12-02 12:00:14"
---
# stack

This component is supported since API version 4. Updates will be marked with a superscript to indicate their earliest API version.

The **Stack** component provides a stack container where child components are successively stacked and the latter one overwrites the previous one.

#### Required Permissions

None

#### Child Components

Supported

#### Attributes

The [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-attributes) are supported.

#### Styles

The [universal styles](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-styles) are supported.

#### Events

The [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-events) are supported.

#### Methods

The [universal methods](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-methods) are supported.

#### Example

```
<!-- xxx.hml -->
<stack class="stack-parent">
  <div class="back-child bd-radius"></div>
  <div class="positioned-child bd-radius"></div>
  <div class="front-child bd-radius"></div>
</stack>
```

```
/* xxx.css */
.stack-parent {
  width: 400px;
  height: 400px;
  background-color: #ffffff;
  border-width: 1px;
  border-style: solid;
}
.back-child {
  width: 300px;
  height: 300px;
  background-color: #3f56ea;
}
.front-child {
  width: 100px;
  height: 100px;
  background-color: #00bfc9;
}
.positioned-child {
  width: 100px;
  height: 100px;
  left: 50px;
  top: 50px;
  background-color: #47cc47;
}
.bd-radius {
  border-radius: 16px;
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/Jvqjp6epRcGvkAyUycMkTQ/en-us_image_0000002800111646.png?HW-CC-KV=V1&HW-CC-Date=20261205T130534Z&HW-CC-Expire=31536000000&HW-CC-Sign=2B0CCCDB91C8AAA85AFCBA23DFFE590506AB304D5F0A72E016C09AF74735331C)
