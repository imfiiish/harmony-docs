---
title: "text Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-js-components-text
fileName: ui-js-components-text
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (JavaScript-compatible Web-like Development Paradigm) > Common Component Development > Basic Component Development"
updated: "2026-12-02 11:51:26"
---
# text Development

The **<text>** component is used to display a piece of textual information. For details, see [text](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-basic-text).

#### Creating a <text> Component

Create a **<text>** component in the .hml file under **pages/index**.

```
<!-- xxx.hml -->
<div class="container" style="text-align: center;justify-content: center; align-items: center;">
  <text>Hello World</text>
</div>
```

```
/* xxx.css */
.container {
  width: 100%;
  height: 100%;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  background-color: #F1F3F5;
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/rgmNQWEXShOPzEYjPIaCsg/en-us_image_0000002828549375.png?HW-CC-KV=V1&HW-CC-Date=20261205T130423Z&HW-CC-Expire=31536000000&HW-CC-Sign=DC83B853FBB5960AD62E53C85B17E6BDD48046DA4F4AFD6DF38AE2958F8973AD)

#### Setting the Text Style and Attributes

- Adding a text style
  Set the color, font-size, allow-scale, word-spacing, and text-align attributes to add color, size, whether scaling is allowed, spacing between text, and horizontal text alignment to the text, respectively.
  ```
  <!-- xxx.hml -->
  <div class="container" style="background-color:#F1F3F5;flex-direction: column;justify-content: center; align-items: center;">   
    <text style="color: blueviolet; font-size: 40px; allow-scale:true"> 
      This is a passage
    </text>
    <text style="color: blueviolet; font-size: 40px; margin-top: 20px; allow-scale:true;word-spacing: 20px;text-align: center">
      This is a passage
    </text>
  </div>
  ```
  ```
  /* xxx.css */
  .container {
    display: flex;
    width: 100%;
    height: 100%;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    background-color: #F1F3F5;
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/Hi3b-bRFSXGgR1D7dfMmTg/en-us_image_0000002828669301.png?HW-CC-KV=V1&HW-CC-Date=20261205T130423Z&HW-CC-Expire=31536000000&HW-CC-Sign=BFFA4C9FCA8C841B5C6DD822053D7F876EDB4ED5E1E780B50941AAE746AA2622)
- Adding a text decoration
  Set the text-decoration and text-decoration-color attributes to add a decoration and its color to the text. For the text-decoration enumeration values, see the text built-in styles.
  ```
  <!-- xxx.hml -->
  <div class="container" style="background-color:#F1F3F5;">
    <text style="text-decoration:underline">
      This is a passage
    </text>
    <text style="text-decoration:line-through;text-decoration-color: red">
      This is a passage
     </text>
  </div>
  ```
  ```
  /* xxx.css */
  .container {
    width: 100%;
    height: 100%;
    flex-direction: column;
    align-items: center;
    justify-content: center;
  }
  text{
    font-size: 50px;
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/7NNshR55R1eNT1vZpfTz5g/en-us_image_0000002800269418.png?HW-CC-KV=V1&HW-CC-Date=20261205T130423Z&HW-CC-Expire=31536000000&HW-CC-Sign=A0E340C3C3450253E1071CD57121B3A2FBE196FD00D5973060699ECE4E0B6314)
- Hiding text content
  Set the **text-overflow** attribute to **ellipsis** so that overflowed text is displayed as an ellipsis.
  ```
  <!-- xxx.hml -->
  <div class="container">
    <text class="text">
      This is a passage
    </text>
  </div>
  ```
  ```
  /* xxx.css */
  .container {
    width: 100%;
    height: 100%;
    flex-direction: column;
    align-items: center;
    background-color: #F1F3F5;
    justify-content: center;
  }
  .text{
    width: 200px;
    max-lines: 1;
    text-overflow:ellipsis;
  }
  ```
  - text-overflow must be used together with max-lines.
  - max-lines indicates the maximum number of lines in the text.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/30XvVBxbRfKNeHBqmabJNg/en-us_image_0000002800109484.png?HW-CC-KV=V1&HW-CC-Date=20261205T130423Z&HW-CC-Expire=31536000000&HW-CC-Sign=CF611A6F4DCB893462B4AE199C6D56B33D3833FF9459E01034405AE2A1F730B8)
- Setting the [<span>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-basic-span) child component
  ```
  <!-- xxx.hml -->
  <div class="container" style="justify-content: center; align-items: center;flex-direction: column;background-color: #F1F3F5;  width: 100%;height: 100%;">
    <text style="font-size: 45px;">
      This is a passage
    </text>
    <text style="font-size: 45px;">
      <span style="color: aqua;">This </span><span style="color: #F1F3F5;">      1
      </span>   
      <span style="color: blue;"> is a </span>    <span style="color: #F1F3F5;">      1    </span>    
      <span style="color: red;">  passage </span>
    </text>
  </div>
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/NNFh0Q61QQm0lZBBO5cj6w/en-us_image_0000002828549377.png?HW-CC-KV=V1&HW-CC-Date=20261205T130423Z&HW-CC-Expire=31536000000&HW-CC-Sign=80AF87AB033D2D8C950193C06305454580259DB20443B32452D512D208704BC3)
  - When the **<span>** child component is used to form a text paragraph, incorrect **<span>** attribute settings (for example, setting of **font-weight** to **1000**) will result in abnormal display of the text paragraph.
  - When the **<span>** child component is being used, do not include any text you want to show in the **<text>** component, as such text will not be displayed if you do so.

#### Example Scenario

Use the **<text>** component to display text content through data binding. Use the **<span>** child component to hide or display text content by setting the **show** attribute.

```
<!-- xxx.hml -->
<div class="container">
  <div style="align-items: center;justify-content: center;">
    <text class="title">
      {{ content }}
    </text>
    <switch checked="true" onchange="test"></switch>
  </div>
  <text class="span-container" style="color: #ff00ff;">
    <span show="{{isShow}}">  {{ content  }}  </span>
    <span style="color: white;">
        1
    </span>
    <span style="color: #f76160">Hide clip </span>
  </text>
</div>
```

```
/* xxx.css */
.container {
  width: 100%;
  height: 100%;
  align-items: center;
  flex-direction: column;
  justify-content: center;
  background-color: #F1F3F5;
}
.title {
  font-size: 26px;
  text-align:center;
  width: 200px;
  height: 200px;
}
```

```
// xxx.js
export default {
  data: {
    isShow:true,
    content: 'Hello World'
  },
  onInit(){    },
  test(e) {
    this.isShow = e.checked
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/0uNz70T1QfSv3l4v7MyKeA/en-us_image_0000002828669303.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130423Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D302366A96A736920CF24411ECE1AE77AEA4A656BCCE26015B56B9DC4215DF2)
