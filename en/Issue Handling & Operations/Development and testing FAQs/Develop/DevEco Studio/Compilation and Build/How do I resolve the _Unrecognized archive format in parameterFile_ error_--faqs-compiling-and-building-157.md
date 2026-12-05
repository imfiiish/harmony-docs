---
title: "How do I resolve the 'Unrecognized archive format in parameterFile' error?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-157
fileName: faqs-compiling-and-building-157
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:42"
---
# How do I resolve the "Unrecognized archive format in parameterFile" error?

**Symptom**

The "Unrecognized archive format in parameterFile" error is reported during compilation.

**Possible Causes**

The local dependencies configured using **parameterFile** are neither directories nor .har or .tgz files.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/3bE8Ltp_Rd-7ex3unlVtNg/en-us_image_0000002194318392.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=4BB158C62AB8FCE6C06ADFEE487CBC583AF2707DA246376CDB201FDEEFC5A0BB)

**Solution**

Update the local dependencies to module directories or .har or .tgz files.
