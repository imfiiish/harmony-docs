---
title: "What should I do if 'Provision number exceeds limit' is displayed during automatic signing of a HarmonyOS application?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-debugging-4
fileName: faqs-app-debugging-4
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Debugging Your App"
updated: "2026-05-15 01:46:23"
---
# What should I do if "Provision number exceeds limit" is displayed during automatic signing of a HarmonyOS application?

**Symptom**

When the automatic signing function is used to sign a HarmonyOS application, the error message "Provision number exceeds limit" is displayed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/RvS2DB9lSPKYTTPGHuQY5w/en-us_image_0000002194318424.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=C9A916FB9C8DC23F77CFD028EA16FEBD6C94A7E20F9AA35D6A2865550240FCDC)

**Solution**

AppGallery Connect limits the use of automatic signing to a maximum of 150 times per developer account within a 30-day period.

To resolve this issue, try the following methods:

- Method 1: Use the same set of signing files for applications with the same BundleName on a device. Do not sign the applications repeatedly.
- Method 2: Log in with another developer account and sign the app.
- Method 3: Wait until the signing limit is reset, and then try again.
