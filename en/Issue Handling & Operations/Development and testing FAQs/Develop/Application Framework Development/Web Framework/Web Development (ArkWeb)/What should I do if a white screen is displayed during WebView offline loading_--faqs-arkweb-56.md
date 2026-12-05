---
title: "What should I do if a white screen is displayed during WebView offline loading?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkweb-56
fileName: faqs-arkweb-56
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Web Framework > Web Development (ArkWeb)"
updated: "2026-05-15 01:46:57"
---
# What should I do if a white screen is displayed during WebView offline loading?

**Symptom**

When the **WebView** component loads HTML and calls the full-screen API, a white screen is displayed during the sixth redirection. When the offline component of the latest feature is used, the text tags in the offline component are displayed properly, but the HTML in the **WebView** component is displayed abnormally even though the component tree contains web nodes. If the full-screen API is not called, the page redirection is normal and no white screen is displayed even if the page is redirected for multiple times.

**Solution**

When a **Web** instance is created and **loadurl** is called, set the **onActive** method of **WebController** to activate the **Web** instance. Call related APIs in the application. Since **frameNode** holds the reference of the **Web** component, you must call **frameNode.release()** to release resources first to avoid memory leakage.
