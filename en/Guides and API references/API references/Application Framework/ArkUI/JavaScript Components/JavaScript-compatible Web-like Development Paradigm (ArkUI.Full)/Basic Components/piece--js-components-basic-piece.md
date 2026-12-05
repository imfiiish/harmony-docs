---
title: "piece"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-basic-piece
fileName: js-components-basic-piece
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript-compatible Web-like Development Paradigm (ArkUI.Full) > Basic Components"
updated: "2026-12-02 12:00:16"
---
# piece

This component is supported since API version 5. Updates will be marked with a superscript to indicate their earliest API version.

The **<piece>** component provides an entrance piece that can contain images and text. It is usually used to display receivers, for example, email recipients or message recipients.

#### Child Components

Not supported

#### Attributes

In addition to the [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-attributes), the following attributes are supported.

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| content | string | Yes | Text content of the operational piece. |
| closable | boolean | No | Whether to display the delete icon for the operational piece. When users click the delete icon, it triggers the close event. Default value: **false** |
| icon | string | No | URL of the delete icon for the operational piece. The value can be a local path. |

#### Styles

The [universal styles](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-styles) are supported.

By default, text and images are placed in the middle of the **<piece>** component.

#### Events

In addition to the [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-events), the following events are supported.

| Name | Parameter | Description |
| --- | --- | --- |
| close | - | Triggered when users click the delete icon of the operational piece. You can delete this component by using the **if** directive. |

#### Methods

The [universal methods](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-methods) are supported.

#### Example

```
<!-- xxx.hml-->
<div class="container" >
  <piece if="{{first}}" content="example"></piece>
  <piece if="{{second}}" content="example" closable="true" onclose="closeSecond"></piece>
</div>
```

```
/* xxx.css */
.container {
  width: 100%;
  height: 100%;
  align-items: center;
  justify-content: center;
}
```

```
// xxx.js
export default {
  data: {
    first: true,
    second: true
  },
  closeSecond(e) {
    this.second = false;
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/Nilj5N69T3qJ6yejcmqQwg/en-us_image_0000002828671483.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=0C4F503C64225EC7E1E2ED1F5E5951FEA6CDECA7F487A544F86BC83E2F944282)
