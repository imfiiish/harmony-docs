---
title: "Scan Kit Cannot Recognize Multiple Barcodes at a Time"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scan-faq-3
fileName: scan-faq-3
lang: en
section: "Guides and API references > Guides > Media > Scan Kit > FAQs"
updated: "2026-12-02 11:47:39"
---
# Scan Kit Cannot Recognize Multiple Barcodes at a Time

**Problem**

When multiple barcodes are scanned in real time, only one barcode is recognized.

**Solution**

1. Ensure that the **enableMultiMode** parameter in [ScanOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-scanbarcode-api#scanoptions) is set to **true**.
2. Ensure that corresponding barcode types have been set in **scanTypes** of **ScanOptions**.
3. Ensure that Scan Kit supports these barcode types.
4. Currently, at most 4 barcodes can be recognized when multiple barcodes are scanned in real time.
5. If the fault persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). Huawei will get back to you as soon as possible.
