---
title: "Whether the cookie in the WebView can be synchronized with that in the application?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkweb-58
fileName: faqs-arkweb-58
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Web Framework > Web Development (ArkWeb)"
updated: "2026-05-15 01:46:58"
---
# Whether the cookie in the WebView can be synchronized with that in the application?

Generally, application and **Web** component requests use different cookies for authentication and session management because they are different applications and have different domain names and session contexts. If the application adopts **WebView** to load the same source page, the **CookieManager** can be used to synchronize cookies. For example, if a user log in to a website using a web browser and the website has an application, the application may use the same cookie of the web browser to verify user identity and manage sessions.
