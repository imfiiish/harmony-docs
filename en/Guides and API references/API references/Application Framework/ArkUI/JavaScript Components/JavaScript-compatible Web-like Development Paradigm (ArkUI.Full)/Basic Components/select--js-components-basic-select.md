---
title: "select"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-basic-select
fileName: js-components-basic-select
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript-compatible Web-like Development Paradigm (ArkUI.Full) > Basic Components"
updated: "2026-12-02 12:00:19"
---
# select

The **<select>** component provides a drop-down list that allows users to select among multiple options.

This component is supported since API version 4. Updates will be marked with a superscript to indicate their earliest API version.

#### Child Components

The **[<option>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-basic-option)** child component is supported.

#### Attributes

The [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-attributes) are supported.

#### Styles

In addition to the [universal styles](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-styles), the following styles are supported.

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| font-family | string | No | Font family, in which fonts are separated by commas (,). The first font style that exists in the system or is specified by a [custom font](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-customizing-font) in the family is selected as the font style of the current text. Default value: **sans-serif** |

#### Events

In addition to the [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-events), the following events are supported.

| Name | Parameter | Description |
| --- | --- | --- |
| change | {newValue: newValue} | Triggered when an option is selected from the drop-down list to return an object. The value of **newValue** is the value of the selected option. |

The **<select>** component does not support the **click** event.

#### Methods

The [universal methods](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-methods) are supported.

#### Example

```
<!-- xxx.hml -->
<div class="container">
    <select>
        <option for="{{ array }}" value="{{ $item.value }}">
            {{ $item.name }}
        </option>
    </select>
</div>
```

```
/* xxx.css */
.container {
    display: flex;
    justify-content: center;
    align-items: center;
    width: 100%;
    height: 100%;
}
```

```
// xxx.js
export default {
    data: {
        array: [
            {
                "value": "Option 0", "name": "Option 0"
            },
            {
                "value": "Option 1", "name": "Option 1"
            },
            {
                "value": "Option 2", "name": "Option 2"
            },
            {
                "value": "Option 3", "name": "Option 3"
            },
        ]
    }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8/v3/W3Sky_KRSDyuf3IsaqW9PA/en-us_image_0000002800271594.png?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=A084815EBA45B3784AB7F10D7A0F20C41B97D738C94687A569EA42C13E47A4B8)
