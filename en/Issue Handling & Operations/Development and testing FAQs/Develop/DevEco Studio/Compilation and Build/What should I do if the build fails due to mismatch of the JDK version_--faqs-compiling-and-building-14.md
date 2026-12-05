---
title: "What should I do if the build fails due to mismatch of the JDK version?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-14
fileName: faqs-compiling-and-building-14
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:27"
---
# What should I do if the build fails due to mismatch of the JDK version?

**Symptom**

HarmonyOS applications or atomic services fail to be built using command lines, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/vb_ykOfnSJWe9PdDgF7-og/en-us_image_0000002229604033.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A686C01E396A177C97FC2033D8956E57C9F5A491318C9487763E11B7F35DF3B)

**Solution**

JDK version 17 must be used during the build process. To fix it, install JDK 17 as follows:

1. Download and install JDK 17.
2. Change the value of JAVA_HOME to JDK 17. For details about how to use commands to build a service or an application in Linux, see Configuring the JDK.
