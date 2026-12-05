---
title: "How do I implement a swipe-to-exit feature using ArcSwiper during Watch development?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-416
fileName: faqs-arkui-416
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:09"
---
# How do I implement a swipe-to-exit feature using ArcSwiper during Watch development?

The [onGestureRecognizerJudgeBegin()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-gesture-blocking-enhancement#ongesturerecognizerjudgebegin13) function is used to identify the swipe position, which determines the swipe direction by comparing the difference between the touch start coordinates and the move coordinates. For details, see [Example](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-arcswiper#example).
