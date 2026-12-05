---
title: "How do I obtain the height of the notch area? Which value in topRect should be used: height, top, or the sum of height and top?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-236
fileName: faqs-arkui-236
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:06"
---
# How do I obtain the height of the notch area? Which value in topRect should be used: height, top, or the sum of height and top?

To obtain the height of the notch area, you can use **Window.getWindowAvoidArea()**. In **topRect**, **top** refers to the pixel value of the notch area's origin (the upper left corner of the rectangle) from the top edge of the screen, **left** refers to the pixel value from the left edge of the screen, and **width** and **height** refer to the width and height of the outer rectangle where the notch is located, respectively. Perform the calculation based on these values.

**Reference**

[getWindowAvoidArea](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#getwindowavoidarea9)

[AvoidArea](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#avoidarea7)

[Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-i#rect7)
