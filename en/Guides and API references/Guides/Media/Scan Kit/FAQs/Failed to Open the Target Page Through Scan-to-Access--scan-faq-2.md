---
title: "Failed to Open the Target Page Through Scan-to-Access"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scan-faq-2
fileName: scan-faq-2
lang: en
section: "Guides and API references > Guides > Media > Scan Kit > FAQs"
updated: "2026-12-02 11:47:37"
---
# Failed to Open the Target Page Through Scan-to-Access

**Problem**

The scan-to-access capability fails to redirect a user to the target page via barcode scanning.

**Solution**

Check your configurations in App Linking:

1. Ensure that your configurations in AppGallery Connect are correct.
2. Ensure that your domain name is correctly associated in App Linking.
3. Ensure that your domain name is correctly configured in the module.json5 file of your app.
4. Ensure that the app signature is correct. For details, please refer to [manual signature guide](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-manual).

For details, please refer to the [FAQ](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-linking-startupapp#faqs) of App Linking.
