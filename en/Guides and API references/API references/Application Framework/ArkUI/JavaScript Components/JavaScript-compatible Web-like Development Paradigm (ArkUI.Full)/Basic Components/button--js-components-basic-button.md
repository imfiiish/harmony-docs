---
title: "button"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-basic-button
fileName: js-components-basic-button
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript-compatible Web-like Development Paradigm (ArkUI.Full) > Basic Components"
updated: "2026-12-02 11:59:20"
---
# button

This component is supported since API version 4. Updates will be marked with a superscript to indicate their earliest API version.

The **<button>** component includes capsule, circle, text, arc, and download buttons.

#### Child Components

Not supported

#### Attributes

In addition to the [universal attributes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-attributes), the following attributes are supported.

| Name | Type | Default Value | Mandatory | Description |
| --- | --- | --- | --- | --- |
| type | string | - | No | Button type. Dynamic modification is not supported. By default, a capsule button is displayed. Different from the standard capsule button, the four corners can be specified separately through **border-radius**. Available values are as follows: - **capsule**: capsule button with rounded corners, a background color, and text. - **circle**: circle button that supports placing an icon. - **text**: text button that displays only text. - **arc**: arc button, supported only on wearables. - **download**: download button that additionally provides a download progress bar. |
| value | string | - | No | Text value of the button. |
| icon | string | - | No | Path of the button icon. The supported icon formats are JPG, PNG, and SVG. |
| placement5+ | string | end | No | Position of the button icon in text. This attribute is valid only when **type** is not set. Available values are as follows: - **start**: The button icon is at the beginning of the text. - **end**: The button icon is at the end of the text. - **top**: The button icon is at the top of the text. - **bottom**: The button icon is at the bottom of the text. |
| waiting | boolean | false | No | Waiting status. When this attribute is set to **true**, a loading animation is displayed on the left of the text. If its value is **false**, the loading animation is not displayed. This attribute does not work for download buttons. |

#### Styles

#### When the Button Type Is Not arc

In addition to the [universal styles](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-styles), the following styles are supported.

| Name | Type | Default Value | Mandatory | Description |
| --- | --- | --- | --- | --- |
| text-color | <color> | #007dff | No | Text color of the button. |
| font-size | <length> | 16px | No | Font size of the button. |
| allow-scale | boolean | true | No | Whether the font size changes with the system's font size settings. If the **config-changes** tag of **fontSize** is configured for abilities in the **config.json** file, the setting takes effect without application restart. |
| font-style | string | normal | No | Font style of the button. |
| font-weight | number \| string | normal | No | Font weight of the button. For details, see **font-weight** of the [**<text>** component](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-basic-text#styles). |
| font-family | <string> | sans-serif | No | Font family, in which fonts are separated by commas (,). Each font is set using a font name or font family name. The first font in the family or the specified [custom font](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-customizing-font) is used for the text. |
| icon-width | <length> | - | No | Width of the internal icon of a circle button. The entire circle button is filled by default. This style must be set when the icon uses the SVG image. |
| icon-height | <length> | - | No | Height of the internal icon of a circle button. The entire circle button is filled by default. This style must be set when the icon uses the SVG image. |
| radius | <length> | - | No | Corner radius of the button. For a circle button, this style takes precedence over **width** and **height** in the universal styles. |

#### When the Button Type Is arc

In addition to the **background-color**, **opacity**, **display**, **visibility**, **position**, and **[left|top|right|bottom]** styles in [Universal Styles](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-styles), the following styles are supported.

| Name | Type | Default Value | Mandatory | Description |
| --- | --- | --- | --- | --- |
| text-color | <color> | #de0000 | No | Text color of the arc button. |
| font-size | <length> | 37.5px | No | Font size of the arc button. |
| allow-scale | boolean | true | No | Whether the font size changes with the system's font size settings. The value **true** indicates the font size changes with the system's font size settings, and **false** indicates the opposite. |
| font-style | string | normal | No | Font style of the arc button. |
| font-weight | number \| string | normal | No | Font weight of the arc button. For details, see **font-weight** of the [**<text>**](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-basic-text#styles) component. |
| font-family | <string> | sans-serif | No | Font family of the arc button, in which fonts are separated by commas (,). Each font is set by a font name or font family name. The first font in the family that exists in the system or is specified through [custom font](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-customizing-font) is selected as the text font. |

#### Events

The [universal events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-events) are supported.

#### Methods

The [universal methods](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-methods) are supported.

When the button type is **download**, the following methods are supported.

| Name | Parameters | Description |
| --- | --- | --- |
| setProgress | { progress:percent } | Progress bar of the download button. The value ranges from 0 to 100. The progress bar is displayed if the value is greater than 0. If the value is greater than or equal to 100, the progress bar is not displayed. The text displayed on the progress bar is subject to the **value** settings. |

#### Example

```
<!-- xxx.hml -->
<div class="div-button">
  <button class="first" type="capsule" value="Capsule button"></button>
  <button class="button circle" type="circle" icon="common/ic_add_default.png"></button>
  <button class="button text" type="text">Text button</button>
  <button class="button download" type="download" id="download-btn"
    onclick="progress">{{downloadText}}</button>
  <button class="last" type="capsule" waiting="true">Loading</button>
</div>
```

```
/* xxx.css */
.div-button {
  flex-direction: column;
  align-items: center;
}
.first{
  background-color: #F2F2F2;
  text-color: #0D81F2;
}
.button {
  margin-top: 15px;
}
.last{
  background-color: #F2F2F2;
  text-color: #969696;
  margin-top: 15px;
  width: 280px;
  height:72px;
}
.button:waiting {
  width: 280px;
}
.circle {
  background-color: #007dff;
  radius: 72px;
  icon-width: 72px;
  icon-height: 72px;
}
.text {
  text-color: red;
  font-size: 40px;
  font-weight: 900;
  font-family: sans-serif;
  font-style: normal;
}
.download {
  width: 280px;
  text-color: white;
  background-color: #007dff;
}
```

```
// xxx.js
export default {
  data: {
    count: 5,
    downloadText: "Download"
  },
  progress(e) {
    this.count += 10;
    this.downloadText = this.count + "%";
    this.$element('download-btn').setProgress({ progress: this.count});
    if (this.count >= 100) {
      this.downloadText = "Done";
    }
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/1hJiP9nXSgqYUXdwBu03IQ/en-us_image_0000002800111648.png?HW-CC-KV=V1&HW-CC-Date=20261205T130534Z&HW-CC-Expire=31536000000&HW-CC-Sign=BCAE8169583C4EF2500F471E32E1D2826BDEB95F11026B3733BE7EF1A2EC1B3A)
