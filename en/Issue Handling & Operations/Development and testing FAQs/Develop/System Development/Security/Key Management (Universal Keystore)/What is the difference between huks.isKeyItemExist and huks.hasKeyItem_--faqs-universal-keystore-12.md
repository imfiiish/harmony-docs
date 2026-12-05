---
title: "What is the difference between huks.isKeyItemExist and huks.hasKeyItem?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-universal-keystore-12
fileName: faqs-universal-keystore-12
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Security > Key Management (Universal Keystore)"
updated: "2026-05-15 01:46:51"
---
# What is the difference between huks.isKeyItemExist and huks.hasKeyItem?

[huks.isKeyItemExist](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#huksiskeyitemexist9): If the key exists, **data** with the value of **true** is returned. If the key does not exist, **error** indicating that the key does not exist is returned. You can only determine whether the key exists based on the error code. You are advised to use **hasKeyItem**.

[huks.hasKeyItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#hukshaskeyitem11): If the key exists, **true** is returned. Otherwise, **false** is returned.
