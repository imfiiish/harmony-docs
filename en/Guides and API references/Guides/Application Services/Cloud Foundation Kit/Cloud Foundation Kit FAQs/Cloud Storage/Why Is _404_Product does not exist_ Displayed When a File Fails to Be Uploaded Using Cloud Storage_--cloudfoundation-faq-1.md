---
title: "Why Is '404:Product does not exist' Displayed When a File Fails to Be Uploaded Using Cloud Storage?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cloudfoundation-faq-1
fileName: cloudfoundation-faq-1
lang: en
section: "Guides and API references > Guides > Application Services > Cloud Foundation Kit > Cloud Foundation Kit FAQs > Cloud Storage"
updated: "2026-12-02 11:49:24"
---
# Why Is "404:Product does not exist" Displayed When a File Fails to Be Uploaded Using Cloud Storage?

**Problem**

HiLog displays the message "404:Product does not exist" after a file fails to be uploaded using Cloud Storage.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/Gh7geEPpR9iQ3_mYCUitxQ/en-us_image_0000002828670181.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=DEDDD12E6B0D14D7F33544FDCBCBB2D320D9BDB4CF7F7B93A266E839288C2C22)

**Solution**

This error is returned by the Cloud Storage server because the Cloud Storage service is not enabled. Therefore, [enable Cloud Storage](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cloudfoundation-enable-storage).
