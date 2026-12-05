---
title: "Adding an Image"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-js-building-ui-layout-image
fileName: ui-js-building-ui-layout-image
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (JavaScript-compatible Web-like Development Paradigm) > Building the UI > Building a Layout"
updated: "2026-12-02 11:51:44"
---
# Adding an Image

Images are commonly implemented using the [<image>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-basic-image)component, whose usage is similar to that of the [<text>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-basic-text) component.

It is recommended that you place image resources in the **js/default/common** directory. Note that the **common** directory must be created manually. For details about directory structure, see [Directory Structure](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/js-framework-file#directory-structure). The sample code is as follows:

```
<!-- xxx.hml -->
<image class="img" src="{{middleImage}}"></image>
```

```
/* xxx.css */
.img {
  margin-top: 30px;
  margin-bottom: 30px;
  height: 385px;
}
```

```
// xxx.js
export default {
  data: {
    middleImage: '/common/ice.png',
  },
}
```
