---
title: "What should I do if the hdc server and client versions are inconsistent?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-performance-analysis-kit-38
fileName: faqs-performance-analysis-kit-38
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Quality > Technical Quality > O&M"
updated: "2026-05-15 01:46:53"
---
# What should I do if the hdc server and client versions are inconsistent?

**Symptom**

The error message "Daemon Session Handshake failed" is displayed in the **hdc.log** file.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/OhPMMgSmQ4iqgJxZiMuo6w/en-us_image_0000002194318252.png?HW-CC-KV=V1&HW-CC-Date=20261205T130702Z&HW-CC-Expire=31536000000&HW-CC-Sign=22FD91B98B1D797A4FDDC1DD79DF89984C21CB973AF0848BF65FB72A36A0C37E)

**Solution**

1. Run the following command to check whether the server version matches the client version:
  hdc checkserver
2. Run the following command to stop servers of other versions:
  hdc kill
