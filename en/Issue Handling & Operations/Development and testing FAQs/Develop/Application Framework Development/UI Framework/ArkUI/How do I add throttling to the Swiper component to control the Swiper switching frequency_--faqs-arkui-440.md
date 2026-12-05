---
title: "How do I add throttling to the Swiper component to control the Swiper switching frequency?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-440
fileName: faqs-arkui-440
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:09"
---
# How do I add throttling to the Swiper component to control the Swiper switching frequency?

**Question**

Can throttling be added to the Swiper component? Quickly swiping may cause page freezing. How do I add throttling to control the Swiper switching frequency?

**Solution**

During quickly swiping, **onAnimationEnd** is triggered each time the hand is released. In this case, the target index can be identified. You can set the intercepted index in [onContentWillScroll](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper#oncontentwillscroll15) to control the **Swiper** from swiping, thereby achieving throttling. After a certain period of time, stop intercepting. Ignore all swipe events during throttling to avoid queue stacking.
