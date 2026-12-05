---
title: "Does the WebView component of atomic services need to verify the service domain name?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-product-23
fileName: faqs-product-23
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > FAQs > Product"
updated: "2025-11-18 08:00:02"
---
# Does the WebView component of atomic services need to verify the service domain name?

Since HarmonyOS 5.0.0.135, the WebView component of atomic services verifies only the primary domain name and the primary domain name of embedded iframes. Domain names referenced by resources loaded on web pages (HTTPS and WebSocket requests) are not verified. In versions earlier than HarmonyOS 5.0.0.135, service domain names referenced by the resources loaded on the web page must be configured. You need to design a proper compatibility scheme.

**Solution**

Solution 1: If the OS version is earlier than HarmonyOS 5.0.0.135, configure the service domain name for the released atomic service to avoid white screen in HTML5 page loading.

Solution 2: If the OS version is earlier than HarmonyOS 5.0.0.135 and you cannot configure the service domain name for the atomic service, prompt users to upgrade the operating system.
