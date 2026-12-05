---
title: "Manually Triggering Page Turning"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/reader-flip-page
fileName: reader-flip-page
lang: en
section: "Guides and API references > Guides > Application Services > Reader Kit > Book Content Interaction"
updated: "2026-12-02 11:48:35"
---
# Manually Triggering Page Turning

Reader Kit has integrated the tap and swipe page turning. You can use the manual page-turning API to implement other page-turning methods such as earphone-controlled page turning.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/ATJ6r8lJSfKqg-3Z1mx95g/en-us_image_0000002828550513.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F8ED2263727839B280879EEE1A4D5043E99F9C99593087A96E49D3DF250A2A4)

#### API Description

This function involves one API. See the following table for detailed API information.

| API | Description |
| --- | --- |
| [flipPage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/reader-read-core#flippage)(isNext: boolean): void | Triggers **ReadPageComponent** to turn pages. |

#### Preparations

Before manually triggering page turning, ensure that you have [built a reader](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/reader-read-page).

#### Development Procedure

1. Before calling the page-turning API, construct a scenario where page turning needs to be manually triggered, for example, earphone-controlled page turning.
2. Call the **flipPage** API to implement page turning when page turning is triggered.
  ```
  let isNext: boolean = true; // true indicates the next page, and false indicates the previous page.
  this.readerComponentController.flipPage(isNext);
  ```
