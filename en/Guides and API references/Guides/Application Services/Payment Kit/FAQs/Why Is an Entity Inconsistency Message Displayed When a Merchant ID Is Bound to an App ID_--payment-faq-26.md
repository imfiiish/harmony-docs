---
title: "Why Is an Entity Inconsistency Message Displayed When a Merchant ID Is Bound to an App ID?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-faq-26
fileName: payment-faq-26
lang: en
section: "Guides and API references > Guides > Application Services > Payment Kit > FAQs"
updated: "2026-12-02 11:49:23"
---
# Why Is an Entity Inconsistency Message Displayed When a Merchant ID Is Bound to an App ID?

The possible cause is that the enterprise certificate number (business license registration number) of the merchant app administrator is not correctly maintained on HUAWEI Developers.

1. The merchant app administrator must be verified as an [enterprise developer](https://developer.huawei.com/consumer/en/doc/start/edrna-0000001062678489). (You can sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), choose **Personal info** > **Manage account** > **Real-name authentication** to view the verification information.)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/bdsET6lKRYOeLSf6INhTWg/en-us_image_0000002828550467.png?HW-CC-KV=V1&HW-CC-Date=20261205T130503Z&HW-CC-Expire=31536000000&HW-CC-Sign=AAC80DC57F88DC241CE59BE4F6D2BD3B00597113CB134D2F483D16023090720B)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/c38ziW70ShWb10tTI2iv9Q/en-us_image_0000002828670399.png?HW-CC-KV=V1&HW-CC-Date=20261205T130503Z&HW-CC-Expire=31536000000&HW-CC-Sign=CB2606D77CB61FAB45D3E2F006F77A20B8C7C81CBAD9BEE644051076A5B051BA)
2. Check whether the enterprise certificate number associated with the merchant app administrator is the same as that of the operating entity associated with merchant ID.
