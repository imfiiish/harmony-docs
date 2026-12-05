---
title: "How do I store the WebController globally?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkweb-60
fileName: faqs-arkweb-60
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Web Framework > Web Development (ArkWeb)"
updated: "2026-05-15 01:46:58"
---
# How do I store the WebController globally?

**Symptom**

Multiple **WebController** objects need to be stored globally, but it is failed to save the map data to the AppStorage.

**Solution**

Currently, AppStorage does not support the data of the map type because the data cannot be serialized by JSON. You can store data of the array type or convert the map type to the string type because the AppStorage can store only data of the string type.
