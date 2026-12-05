---
title: "Developing an Atomic Service"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-development-journey
fileName: atomic-development-journey
lang: en
section: "Development and testing > Atomic service development > Guides"
updated: "2026-11-19 02:50:07"
---
# Developing an Atomic Service

The following figure shows the process of developing an atomic service.

**Figure 1**Atomic service development process 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/pbUmsBaHRFuqYqcJ-xruEQ/en-us_image_0000002714364578.png?HW-CC-KV=V1&HW-CC-Date=20261205T130649Z&HW-CC-Expire=31536000000&HW-CC-Sign=916247F634C81EBD54AB594A3C7AC6255F7AAEEF7EC533B6BF39E7D1C0F00289)

Atomic service development includes the following phases:

- Before development
  Before creating an atomic service project, you need to [register a Huawei ID](https://developer.huawei.com/consumer/en/doc/start/registration-and-verification-0000001053628148) and [create your atomic service](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-create-atomic-service-0000002247795706). Next, choose your atomic service development technology stack, [set up the development environment](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-service-start-overview#工具准备), and [create an atomic service project](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-service-create-project) through DevEco Studio.
  - The bundle name of an atomic service is in the format of com.atomicservice.[*appid*]. You can create your atomic service first to obtain the app ID before creating your project.
  - In [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), click Development & services, select your project from the list, and click the atomic service you want to view. Go to Project settings > General information to query the app ID of the atomic service.
  - An atomic service is a tailored solution for the mini-program ecosystem, allowing you to develop atomic services efficiently using development technologies similar to those used for mini-programs. For details, see Overview of ASCF.
  - Developing atomic services with the ASCF framework involves a different technology stack from using ArkTS/ArkUI. Therefore, hybrid development is not supported. For details about the ASCF framework capabilities, see Development Guide.
- Under development
  An atomic service consists of pages, service widgets, and icons. For details, see [Generating Atomic Service Icons](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-service-icon-generation).
  DevEco Studio provides the following capabilities to improve your development experience.
  - Generating atomic service icons: You can upload an image with the specified size and format to quickly generate a service icon.
  - Packaging
    You can use DevEco Studio to quickly pack and generate a release version. This version can be used for closed or open test or release review. For details, see [Packaging for Version Release](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-publish-app).
  - Testing
    You can release a closed test version to gather real-world user feedback, identify potential issues, and make informed improvements.
- Release
  After the atomic service is fully tested and known issues are fixed, you can [release the official version](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-atomic-0000002327731065).
