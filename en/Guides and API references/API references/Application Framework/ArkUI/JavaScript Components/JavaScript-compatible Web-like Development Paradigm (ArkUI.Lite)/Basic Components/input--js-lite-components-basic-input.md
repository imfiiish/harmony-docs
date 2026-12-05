---
title: "input"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-lite-components-basic-input
fileName: js-lite-components-basic-input
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript-compatible Web-like Development Paradigm (ArkUI.Lite) > Basic Components"
updated: "2026-12-02 11:59:53"
---
# input

The **<input>** component provides an interactive interface to receive user input. It can be a radio button, check box, or button.

This component is supported since API version 4. Updates will be marked with a superscript to indicate their earliest API version.

#### Child Components

Not supported.

#### Attributes

| Name | Type | Default Value | Mandatory | Description |
| --- | --- | --- | --- | --- |
| type | string | button | No | Type of the component, which cannot be dynamically modified. The options are as follows: - **button**: a button that can be clicked. - **checkbox**: a check box. - **radio**: a radio button that allows users to select one from multiple others with the same name. - **text**: a text box for text input. The text input screen can only be started on real devices that support input methods. It cannot be started on [UI preview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-ide-previewer). |
| checked | boolean | false | No | Whether the component is selected. **true**: selected; **false**: not selected. This attribute is valid only when **type** is set to **checkbox** or **radio**. |
| name | string | - | No | Name of the **<input>** component. |
| value | string | - | No | Value of the **<input>** component. When **type** is **radio**, this attribute is mandatory and the value must be unique for radio buttons with the same name. |
| id | string | - | No | Unique ID of the component. |
| style | string | - | No | Style declaration of the component. |
| class | string | - | No | Style class of the component, which is used to refer to a style table. |
| ref | string | - | No | Reference information of child elements, which is registered with the parent component on **$refs**. |

#### Events

- When **type** is set to **checkbox** or **radio**, the following events are supported.
  | Name | Parameter | Description |
  | --- | --- | --- |
  | change | { checked:true \| false } | Triggered when the checked status of the **checkbox** or **radio** button changes. |
  | click | - | Triggered when the component is clicked. |
  | longpress | - | Triggered when the component is long pressed. |
  | swipe5+ | [SwipeEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-lite-common-events#swipeevent) | Event object triggered when a user quickly swipes on a component. |
- When **type** is set to **button**, the following events are supported.
  | Name | Parameter | Description |
  | --- | --- | --- |
  | click | - | Triggered when the component is clicked. |
  | longpress | - | Triggered when the component is long pressed. |
  | swipe5+ | [SwipeEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-lite-common-events#swipeevent) | Event object triggered when a user quickly swipes on a component. |

#### Styles

| Name | Type | Default Value | Mandatory | Description |
| --- | --- | --- | --- | --- |
| color | <color> | #ffffff | No | Text color of the button. |
| font-size | <length> | 30px | No | Font size of the button. |
| width | <length> | - | No | The default value is **100px** when **type** is set to **button**. |
| height | <length> | - | No | The default value is **50px** when **type** is set to **button**. |
| font-family | string | SourceHanSansSC-Regular | No | Font. Only the **SourceHanSansSC-Regular** font is supported. |
| padding | <length> | 0 | No | Shorthand attribute to set the padding for all sides. The attribute can have one to four values: - If you set only one value, it specifies the padding for all the four sides. - If you set two values, the first value specifies the top and bottom padding, and the second value specifies the left and right padding. - If you set three values, the first value specifies the top padding, the second value specifies the left and right padding, and the third value specifies the bottom padding. - If you set four values, they respectively specify the padding for top, right, bottom, and left sides (in clockwise order). |
| padding-[left\|top\|right\|bottom] | <length> | 0 | No | Left, top, right, and bottom padding. |
| margin | <length> \| <percentage>5+ | 0 | No | Shorthand attribute to set the margin for all sides. The attribute can have one to four values: - If you set only one value, it specifies the margin for all the four sides. - If you set two values, the first value specifies the top and bottom margins, and the second value specifies the left and right margins. - If you set three values, the first value specifies the top margin, the second value specifies the left and right margins, and the third value specifies the bottom margin. - If you set four values, they respectively specify the margin for top, right, bottom, and left sides (in clockwise order). |
| margin-[left\|top\|right\|bottom] | <length> \| <percentage>5+ | 0 | No | Left, top, right, and bottom margins. |
| border-width | <length> | 0 | No | Shorthand attribute to set the border width for all sides. |
| border-color | <color> | black | No | Shorthand attribute to set the color for all borders. |
| border-radius | <length> | - | No | Radius of border corners. |
| background-color | <color> | - | No | Background color. |
| display | string | flex | No | Whether to display a box containing the element and the layout for its child elements. Available values are as follows: - **flex**: flexible layout - **none**: not rendered |
| [left\|top] | <length> \| <percentage>6+ | - | No | Edge of the element. - The **left** attribute specifies the left edge position of the element. This attribute defines the offset between the left edge of the margin area of a positioned element and left edge of its containing block. - The **top** attribute specifies the top edge position of the element. This attribute defines the offset between the top edge of a positioned element and that of a block included in the element. |

#### Example

1. Common button
  ```
  <!-- xxx.hml -->
  <div class="div-button">
    <input class="button" type="button" value="Input-Button"></input>
  </div>
  ```
  ```
  /* xxx.css */
  .div-button {
    flex-direction: column;
    align-items: center;
    width: 100%;
    height: 100%;
  }
  .button {
    margin-top: 30px;
    width: 280px;
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/SqFK2nmsT_iq5Ig04iqwiQ/en-us_image_0000002828551761.png?HW-CC-KV=V1&HW-CC-Date=20261205T130536Z&HW-CC-Expire=31536000000&HW-CC-Sign=19EB4F7F8F7C2193D77C508CE0838F1F7D0F1F60A9D15CE7FCF9E51F31D4BD55)
2. Check box
  ```
  <!-- xxx.hml -->
  <div class="content">
    <input onchange="checkboxOnChange" checked="true" type="checkbox"></input>
    <text class="text">{{text}}</text>
  </div>
  ```
  ```
  /* xxx.css */
  .content{
    width: 100%;
    height: 100%;
    flex-direction: column;
    align-items: center;
    justify-content: center;
  }
  .text{
    font-size: 30px;
    text-align: center;
    width: 200px;
    margin-top: 20px;
    height: 100px;
  }
  ```
  ```
  // xxx.js
  export default {
    data: {
      text: "text"
    },
    checkboxOnChange(e) {
      this.text = e.checked;
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/mjIGzu-AQYaSSJ43I2_5_w/en-us_image_0000002828671697.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130536Z&HW-CC-Expire=31536000000&HW-CC-Sign=13344A8C14ABB848D35DC03FB8833B24FA4B6C0A8357962658D5A34E488449B5)
3. Radio button
  ```
  <!-- xxx.hml -->
  <div class="container">
    <div class="item">
      <input type="radio" checked="true" name="radioSample" value="radio1" onchange="onRadioChange"></input>
      <text class="text">radio1</text>
    </div>
    <div class="item">
      <input type="radio" checked="false" name="radioSample" value="radio2" onchange="onRadioChange"></input>
      <text class="text">radio2</text>
    </div>
    <div class="item">
      <input type="radio" checked="false" name="radioSample" value="radio3" onchange="onRadioChange"></input>
      <text class="text">radio3</text>
    </div>
  </div>
  ```
  ```
  /* xxx.css */
  .container {
    width: 100%;
    height: 100%;
    justify-content: center;
    align-items: center;
    flex-direction: column;
  }
  .item {
    width: 50%;
    height: 30%;
    justify-content: center;
  }
  .text {
    margin-top: 25%;
    font-size: 30px;
    text-align: center;
    width: 200px;
    height: 100px;
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/Ztnd1RC3Tm6GHNS8-qKbLw/en-us_image_0000002800271808.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130536Z&HW-CC-Expire=31536000000&HW-CC-Sign=1478A7203F86A7EFCFE8AD2EB090EC30AD6BF994B7A1D4DA1E7D713F87EDF766)
