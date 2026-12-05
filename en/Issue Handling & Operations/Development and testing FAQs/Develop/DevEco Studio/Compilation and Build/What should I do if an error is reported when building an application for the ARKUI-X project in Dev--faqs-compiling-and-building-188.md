---
title: "What should I do if an error is reported when building an application for the ARKUI-X project in DevEco Studio 6.0.0 Beta1 and later versions?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-188
fileName: faqs-compiling-and-building-188
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:45"
---
# What should I do if an error is reported when building an application for the ARKUI-X project in DevEco Studio 6.0.0 Beta1 and later versions?

**Symptom**

The error message "Could not open settings generic class cache for settings file" is displayed during application building.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/nT9VkI5YQ4WdI0M8oUYz2g/en-us_image_0000002381980508.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=7BCBAA6E9DECB870AD32E274E23C8BAE1D9F2FADE958B1803E499EC4B8D18185)

**Common Error Scenarios**

The current project is created using DevEco Studio earlier than 6.0.0 Beta1.

**Possible Causes**

The Java version built in DevEco Studio 6.0.0 Beta1 is 21, and the current Gradle version is earlier than the one matching Java 21.

**Solution**

- Method 1: Upgrade the Gradle version
  Modify the **distributionUrl** in **Gradle-wrapper.properties** to upgrade Gradle to 8.4.
  ```
  distributionUrl=https\://repo.huaweicloud.com/gradle/gradle-8.4-bin.zip
  ```

- Method 2: Specify to use Java 17.
  If JDK 17 is installed, you can use the **org.gradle.java.home** variable in the **Gradle.properties** file to specify Java 17.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/6z4kAWHBTK2GMilcgnCfLA/en-us_image_0000002415859685.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E67178BD6E2A8FEBEBF38B8AB24B0009E9C9014EB48F00EB43B9BDA1887F3C5)
