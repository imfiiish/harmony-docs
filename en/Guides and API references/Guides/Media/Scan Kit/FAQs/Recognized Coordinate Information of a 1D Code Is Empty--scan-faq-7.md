---
title: "Recognized Coordinate Information of a 1D Code Is Empty"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scan-faq-7
fileName: scan-faq-7
lang: en
section: "Guides and API references > Guides > Media > Scan Kit > FAQs"
updated: "2026-12-02 11:47:46"
---
# Recognized Coordinate Information of a 1D Code Is Empty

**Problem**

During 1D code recognition, the position information returned upon successful recognition is empty sometimes.

**Solution**

The positions returned are in the same row or column. In the barcode recognition logic, the position information cannot be used to identify the four corners of the recognition rectangle. In this case, you need to handle the problem based on your own service logic.
