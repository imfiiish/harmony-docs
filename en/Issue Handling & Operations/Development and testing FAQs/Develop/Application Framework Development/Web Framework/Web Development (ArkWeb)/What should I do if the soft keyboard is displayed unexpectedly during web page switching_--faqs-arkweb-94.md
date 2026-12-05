---
title: "What should I do if the soft keyboard is displayed unexpectedly during web page switching?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkweb-94
fileName: faqs-arkweb-94
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Web Framework > Web Development (ArkWeb)"
updated: "2026-05-15 01:47:03"
---
# What should I do if the soft keyboard is displayed unexpectedly during web page switching?

**Symptom**

When I touch to insert an image in the rich text component and switch to the album page, the soft keyboard is displayed unexpectedly.

**Solution**

During the switchover, the text box on the original web page remains focused, leading the system to mistakenly assume that further input is required. Therefore, the soft keyboard is automatically displayed. You are advised to remove the focus from the web page after starting the album.

**Reference**

[Managing Focus](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-focus)
