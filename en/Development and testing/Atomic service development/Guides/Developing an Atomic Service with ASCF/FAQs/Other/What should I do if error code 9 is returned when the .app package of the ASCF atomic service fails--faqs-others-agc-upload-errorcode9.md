---
title: "What should I do if error code 9 is returned when the .app package of the ASCF atomic service fails to be uploaded to AppGallery Connect?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/faqs-others-agc-upload-errorcode9
fileName: faqs-others-agc-upload-errorcode9
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > FAQs > Other"
updated: "2026-11-19 02:50:11"
---
# What should I do if error code 9 is returned when the .app package of the ASCF atomic service fails to be uploaded to AppGallery Connect?

**Symptom**

When the .app package of the ASCF atomic service fails to be uploaded to AppGallery Connect, error code 9 is returned.

This error code indicates that the package is invalid because the package it depends on is missing.

**Possible causes**

The DevEco Studio version used to build the.app package is not the latest. As a result, the .app package fails to be parsed in AppGallery Connect.

**Solution**

Install the latest version of DevEco Studio.
