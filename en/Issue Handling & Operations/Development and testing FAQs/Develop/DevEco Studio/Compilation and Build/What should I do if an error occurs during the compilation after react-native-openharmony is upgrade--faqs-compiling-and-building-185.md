---
title: "What should I do if an error occurs during the compilation after react-native-openharmony is upgraded?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-185
fileName: faqs-compiling-and-building-185
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:45"
---
# What should I do if an error occurs during the compilation after react-native-openharmony is upgraded?

**Symptom**

An error occurs during the compilation after **react-native-openharmony** is upgraded. The error information is similar to the following:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/3MTwIwA8TH68JMzwl6CAjA/en-us_image_0000002304734606.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=A6F128BBCF1629305AA49FF3FED7D0E031BE6F6FD5824E3F48EA2589ADB6C3DB)

**Possible Causes**

The cache of the earlier **react-native-openharmony** version still exists. As a result, some links cannot be found.

**Solution**

Delete the **.cxx** and **build** directories in the root directory of the module to be compiled, and then trigger the compilation again.
