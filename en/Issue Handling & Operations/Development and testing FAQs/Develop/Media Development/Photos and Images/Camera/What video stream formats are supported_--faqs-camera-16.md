---
title: "What video stream formats are supported?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-camera-16
fileName: faqs-camera-16
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Media Development > Photos and Images > Camera"
updated: "2026-05-15 01:46:52"
---
# What video stream formats are supported?

**Question**

In addition to ArrayBuffer and Uint8Array, Blob is supported. Can these byte data be converted into images in different formats?

**Answer**

There are no other formats at the TS layer. The byte data can be converted into a PixelMap, encoded, and then converted into the JPEG, WebP, or PNG format.
