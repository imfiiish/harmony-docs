---
title: "Media Query"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-lite-components-common-mediaquery
fileName: js-lite-components-common-mediaquery
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript-compatible Web-like Development Paradigm (ArkUI.Lite) > General Component Information"
updated: "2026-12-02 11:59:57"
---
# Media Query

- The initial APIs of this module are supported since API version 8. Updates will be marked with a superscript to indicate their earliest API version.
- The **media** attribute uses the actual size and physical pixel of the device by default.

Media queries are widely used. You can use them to modify the app style based on the device type or specific features and device parameters (such as the screen size). Specifically, media queries allow you to design a layout style based on the device and app attributes.

#### CSS Syntax Rules

Use **@media** to import query statements. The rule is as follows:

```
@media [media-type] [and|or] [(media-feature)] {
  CSS-Code;
}
```

**@media screen and (round-screen: true) { ... }** : The condition is met when the device screen is round.

**@media (max-height: 454) { ... }**: Range query. CSS level 3 is used.

- The <=, >=, <, and > operators are not supported.
- Starting from API version 9, nested parentheses are supported.
- A media query statement can contain a maximum of 512 characters.
- A media query condition can contain a maximum of 32 characters.

#### Media Type

| Type | Description |
| --- | --- |
| screen | Media query based on screen-related parameters. |

#### Media Logical Operation

You can use media logical operators (**and** and **or9+**) to implement complex media query. The following table describes the available operators.

**Table 1** Media logical operators

| Type | Description |
| --- | --- |
| and | The **and** operator is used to combine multiple media features into one media query, in a logical AND operation. The query is valid only when all media features are true. It can also combine media types and media functions. For example, **screen and (device-type: liteWearable) and (max-height: 454)** evaluates to **true** when the device type is wearable and the maximum height of the application is 454 pixel units. |
| or9+ | The **or** operator is used to combine multiple media features into one media query, in a logical OR operation. The query is valid if a media feature is true. For example, **screen and (max-height: 454) or (round-screen: true)** indicates that the query is valid when the maximum height of the application is 454 pixel units or the device screen is round. |

#### Media Features

| Type | Description |
| --- | --- |
| height | Height of the display area on the application page. |
| min-height | Minimum height of the display area on the application page. |
| max-height | Maximum height of the display area on the application page. |
| width | Width of the display area on the application page. |
| min-width | Minimum width of the display area on the application page. |
| max-width | Maximum width of the display area on the application page. |
| aspect-ratio | Ratio of the width to the height of the display area on the application page. Example: **aspect-ratio: 1/2** |
| min-aspect-ratio | Minimum ratio of the width to the height of the display area on the application page. |
| max-aspect-ratio | Maximum ratio of the width to the height of the display area on the application page. |
| device-type | Type of the device. Available options: **liteWearable** and **smartVision** |
| round-screen | Screen type. The value **true** means that the screen is round, and **false** means the opposite. |

#### Sample Code for the Common Media Feature

The number and type of attributes must be the same among **.container** blocks. Otherwise, display errors will occur.

```
<!-- xxx.hml -->
<div>
  <div class="container">
    <text class="title">Hello World</text>
  </div>
</div>
```

```
/* xxx.css */
.container {
  width: 300px;
  height: 600px;
  background-color: #008000;
}
.title {
    font-size: 30px;
    text-align: center;
}
@media (device-type: smartVision) {
  .container {
    width: 500px;
    height: 500px;
    background-color: #fa8072;
  }
}
@media (device-type: liteWearable) {
  .container {
    width: 300px;
    height: 300px;
    background-color: #008b8b;
  }
}
```
