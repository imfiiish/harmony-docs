---
title: "What should I do if the ASCF engine is not automatically updated to the latest version?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/faqs-plugin-not-upgraded
fileName: faqs-plugin-not-upgraded
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > FAQs > ASCF Plugin"
updated: "2026-11-19 02:50:14"
---
# What should I do if the ASCF engine is not automatically updated to the latest version?

**Symptom**

The atomic service cannot be opened on the mobile phone.

**Possible causes**

The version of **com.huawei.hms.ascfruntime** on the mobile phone may not be the latest. When you open the atomic service, its ASCF has not been automatically updated to the latest version.

**Solution**

1. Run **hdc shell bm dump-shared -n com.huawei.hms.ascfruntime** to view the current version. Then, check whether the version is the latest by referring to the [ASCF runtime version description](https://developer.huawei.com/consumer/en/doc/atomic-releases/release-note-ascf-runtime).
2. If the ASCF engine is not on the latest version, open AppGallery, choose **Me** &gt **Settings** &gt **Auto-update apps**, and set this option to **WLAN only** or **WLAN or mobile data** to enable automatic ASCF engine update.
