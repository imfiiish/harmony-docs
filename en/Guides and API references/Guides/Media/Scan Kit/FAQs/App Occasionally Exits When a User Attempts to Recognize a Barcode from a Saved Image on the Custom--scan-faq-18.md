---
title: "App Occasionally Exits When a User Attempts to Recognize a Barcode from a Saved Image on the Custom Barcode Scanning UI"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scan-faq-18
fileName: scan-faq-18
lang: en
section: "Guides and API references > Guides > Media > Scan Kit > FAQs"
updated: "2026-12-02 11:47:50"
---
# App Occasionally Exits When a User Attempts to Recognize a Barcode from a Saved Image on the Custom Barcode Scanning UI

**Problem**

When a user taps the gallery icon and selects a saved image for barcode recognition on the custom barcode scanning UI, the app may exit unexpectedly.

**Solution**

The custom UI-based barcode scanning API and the API for recognizing barcodes from a saved image cannot be called concurrently.

When a user taps the gallery icon, call the [customScan.stop()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-customscan-api#customscanstop) and [customScan.release()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-customscan-api#customscanrelease) APIs to stop and release the camera stream respectively, and then start saved image barcode recognition.
