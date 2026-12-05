---
title: "switch"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-basic-switch
fileName: js-components-basic-switch
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript-compatible Web-like Development Paradigm (ArkUI.Full) > Basic Components"
updated: "2026-12-02 12:00:20"
---
# switch

This component is supported since API version 4. Updates will be marked with a superscript to indicate their earliest API version.

The **<switch>** component is used to enable or disable a function.

#### Required Permissions

None

#### Child Components

Not supported

#### Attributes

In addition to the [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-attributes), the following attributes are supported.

| Name | Type | Default Value | Mandatory | Description |
| --- | --- | --- | --- | --- |
| checked | boolean | false | No | Whether the component is checked or not. |
| showtext | boolean | false | No | Whether the component displays text. |
| texton | string | "On" | No | Text displayed when the component is checked. |
| textoff | string | "Off" | No | Text displayed when the component is not checked. |

#### Styles

In addition to the [universal styles](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-styles), the following styles are supported.

| Name | Type | Default Value | Mandatory | Description |
| --- | --- | --- | --- | --- |
| texton-color | <color> | #000000 | No | Text color displayed when the component is checked. This attribute is available only when **texton** and **textoff** are set. |
| textoff-color | <color> | #000000 | No | Text color displayed when the component is not checked. This attribute is available only when **texton** and **textoff** are set. |
| text-padding | number | 0px | No | Distance between the two sides of the longest text in **texton** and **textoff** and the border of the slider. |
| font-size | <length> | - | No | Font size. This attribute is available only when **texton** and **textoff** are set. |
| allow-scale | boolean | true | No | Whether the font size changes with the system's font size settings. If the **config-changes** tag of **fontSize** is configured for abilities in the **config.json** file, the setting takes effect without application restart. |
| font-style | string | normal | No | Font style. This attribute is available only when **texton** and **textoff** are set. For details, see [font-style](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-basic-text#styles) of the **<text>** component. |
| font-weight | number \| string | normal | No | Font weight. This attribute is available only when **texton** and **textoff** are set. For details, see [font-weight](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-basic-text#styles) of the **<text>** component. |
| font-family | string | sans-serif | No | Font family, in which fonts are separated by commas (,). Each font is set using a font name or font family name. The first font in the family or the specified [custom font](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-customizing-font) is used for the text. This attribute is available only when **texton** and **textoff** are set. |

#### Events

In addition to the [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-events), the following events are supported.

| Name | Parameter | Description |
| --- | --- | --- |
| change | { checked: checkedValue } | Triggered when the **checked** state changes. |

#### Methods

The [universal methods](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-methods) are supported.

#### Example

```
<!-- xxx.hml -->
<div class="container">
    <switch @change="normalSwitchChange">
    </switch>
    <switch class="switch" showtext="true" texton="On" textoff="Off" @change="switchChange">
    </switch>
    <switch class="switch text" showtext="true" texton="Switch on" textoff="Switch off" checked="true" @change="switchChange">
    </switch>
</div>
```

```
/* xxx.css */
.container {
    display: flex;
    justify-content: center;
    align-items: center;
}
.switch {
    texton-color: red;
    textoff-color: forestgreen;
}
.text {
    text-padding: 20px;
    font-size: 30px;
    font-weight: 700;
}
```

```
// xxx.js
import promptAction from '@ohos.promptAction';
export default {
    data: {
        title: 'World'
    },
    switchChange(e) {
        if (e.checked) {
            promptAction.showToast({
                message: "Switch on."
            });
        } else {
            promptAction.showToast({
                message: "Switch off."
            });
        }
    },
    normalSwitchChange(e) {
        if (e.checked) {
            promptAction.showToast({
                message: "switch on"
            });
        } else {
            promptAction.showToast({
                message: "switch off"
            });
        }
    }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/BbZe7m-lSVihBqDsXgTdpQ/en-us_image_0000002828671487.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130535Z&HW-CC-Expire=31536000000&HW-CC-Sign=66D8D359C503359FC56FC9F0D3C6959DE503E79714D94B1448B3A91677BF84F9)
