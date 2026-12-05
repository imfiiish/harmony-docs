---
title: "Custom Font Styles"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-customizing-font
fileName: js-components-common-customizing-font
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript-compatible Web-like Development Paradigm (ArkUI.Full) > Universal Components"
updated: "2026-12-02 12:00:10"
---
# Custom Font Styles

The custom font can be loaded from the font file in a project. The font file must be in .ttf or .otf format.

This component is supported since API version 4. Updates will be marked with a superscript to indicate their earliest API version.

#### Defining @font-face

```
/* xxx.css */
@font-face {
  font-family: font;
  src: url('/common/font.ttf');
}
```

**font-family**

Customize a font.

**src**

Supported sources of custom fonts:

- Font file in the project: specify the path of the font file in the project through **url** (only absolute paths are supported; for details, see [File Access Rules](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/js-framework-file#file-access-rules)).
- You can set only one **src** attribute.

#### Using font-face

You can set **font-face** in **style** and specify the name of the **font-face** using **font-family**.

**Example**

Page layout:

```
<!-- xxx.hml -->
<div>    
  <text class="demo-text">Test the custom font.</text>  
</div>
```

Page style:

```
/*xxx.css*/
@font-face {
  font-family: font;
  src: url("/common/font.ttf");
}
.demo-text {
  font-family: font;
}
```
