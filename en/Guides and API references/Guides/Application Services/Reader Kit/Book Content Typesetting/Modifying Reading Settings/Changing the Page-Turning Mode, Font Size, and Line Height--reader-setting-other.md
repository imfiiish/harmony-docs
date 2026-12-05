---
title: "Changing the Page-Turning Mode, Font Size, and Line Height"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/reader-setting-other
fileName: reader-setting-other
lang: en
section: "Guides and API references > Guides > Application Services > Reader Kit > Book Content Typesetting > Modifying Reading Settings"
updated: "2026-12-02 11:49:36"
---
# Changing the Page-Turning Mode, Font Size, and Line Height

You can implement real-time change of the page-turning mode, font size, and line height for the reading content on your app through the **flipMode**, **fontSize**, and **lineHeight** attributes of [ReaderSetting](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/reader-read-core#readersetting), respectively.

#### API Description

This function involves one API. See the following table for detailed API information.

| API | Description |
| --- | --- |
| [setPageConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/reader-read-core#setpageconfig)(pageConfig: ReaderSetting): void | Sets or modifies page typesetting attributes. |

#### Preparations

Before changing the page-turning mode, font size, and line height, ensure that you have [built a reader](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/reader-read-page).

#### Development Procedure

1. Change the page-turning mode.
  ```
  this.readerSetting.flipMode = '1'; // 0 indicates simulated page turning and 1 indicates swipe page turning.
  ```
2. Change the font size.
  ```
  this.readerSetting.fontSize = 20;
  ```
3. Change the line height.
  ```
  this.readerSetting.lineHeight = 2;
  ```
4. Call the **setPageConfig** API of **ReaderComponentController** to re-render the UI.
  ```
  this.readerComponentController.setPageConfig(this.readerSetting);
  ```
