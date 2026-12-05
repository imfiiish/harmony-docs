---
title: "How do I disable click-based switching for Tabs and disable TabContent switching by swiping the content page?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-472
fileName: faqs-arkui-472
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:10"
---
# How do I disable click-based switching for Tabs and disable TabContent switching by swiping the content page?

**Question**

How do I disable click-based switching for TabContent when clicking a tab? In the service scenario where the user has not logged in, switching is not allowed, and clicking the tab should redirect to the login page.

Note: **.scrollable(false)** has been set for **Tabs**. Swiping is not allowed for switching, and only clicking is allowed.

**Solution**

Listen to **onContentWillChange** to intercept the **TabContent** content change. If the return value is false, the content does not change. In this case, you can disable the click-to-switch and swipe-to-switch features.

If you only want to disable the swipe-to-switch feature, you can control it through the **scrollable** API. Set it to **false** to disable the swipe-to-switch feature.
