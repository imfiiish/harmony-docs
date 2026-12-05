---
title: "How do I use a custom PIN (6–16 digits) to unlock a key?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-universal-keystore-8
fileName: faqs-universal-keystore-8
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Security > Key Management (Universal Keystore)"
updated: "2026-05-15 01:46:50"
---
# How do I use a custom PIN (6–16 digits) to unlock a key?

Set **HUKS_TAG_USER_AUTH_TYPE** to **HUKS_USER_AUTH_TYPE_PIN**.

To ensure secure access to keys, user identity authentication is required. Currently, only the lock screen password authentication and biometric authentication are supported.

1. For security-sensitive service keys, lock screen password authentication or biometric authentication is required before the service keys are used. The service key can be used only after the authentication is successful.

2. For security-insensitive service keys, a password (not the lock screen password) verification is required. The application needs to implement the password authentication.

**Reference**

[HuksAuthAccessType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#huksauthaccesstype9)
