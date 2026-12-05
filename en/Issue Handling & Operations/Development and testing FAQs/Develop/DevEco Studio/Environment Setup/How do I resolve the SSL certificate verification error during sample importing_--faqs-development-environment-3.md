---
title: "How do I resolve the SSL certificate verification error during sample importing?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-development-environment-3
fileName: faqs-development-environment-3
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Environment Setup"
updated: "2026-05-15 01:46:18"
---
# How do I resolve the SSL certificate verification error during sample importing?

**Symptom**

During sample importing, the error message "SSL certificate problem: unable to get local issuer certificate" is displayed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/HicMBOv9QgOmz8fMNgUdAw/en-us_image_0000002194318052.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=39D219D0B036C6D589AF2F0B65BA8026DA2BB309C4D40915660C09B7830BEAAC)

**Solution**

This issue occurs when your network is being attacked or your network provider's policy blocks related operations. If you confirm that the network environment is secure, you can temporarily disable certificate verification.

1. Go to the Git installation directory, which is **C:\Program Files\Git** by default, and double-click the **git-cmd.exe** file.
2. In the displayed CLI, disable SSL certificate verification.
  Disabling SSL certificate verification may bring security risks. Enable it back once the sample importing is complete. To enable certificate verification, change **false** to **true**.
  ```
  git config --global http.sslVerify false
  ```
3. When you are done, try again to import the sample.
