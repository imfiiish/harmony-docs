---
title: "Must the initial vector (IV) in HUKS be a random number? What is the impact of the IV on the key generated?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-universal-keystore-2
fileName: faqs-universal-keystore-2
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Security > Key Management (Universal Keystore)"
updated: "2026-05-15 01:46:48"
---
# Must the initial vector (IV) in HUKS be a random number? What is the impact of the IV on the key generated?

To ensure the semantic security of keys, the IV must be a random number, and the method for generating a random number must be unpredictable. When a key is generated in HUKS, **HUKS_TAG_IV** is optional. During encryption and decryption, **HUKS_TAG_IV** is mandatory when specific parameters are set.
