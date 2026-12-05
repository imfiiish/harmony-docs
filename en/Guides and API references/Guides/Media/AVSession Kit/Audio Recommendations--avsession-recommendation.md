---
title: "Audio Recommendations"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avsession-recommendation
fileName: avsession-recommendation
lang: en
section: "Guides and API references > Guides > Media > AVSession Kit"
updated: "2026-12-02 11:47:27"
---
# Audio Recommendations

#### Introduction to Media Controller

The Audio Recommendations service aims to simplify user interactions and deliver tailored content suggestions, enabling users to easily find content of interest and facilitating seamless access to services directly from system-level access points.

This service optimizes the allocation of recommendation slots based on how users engage with audio applications, prioritizing visibility for the applications frequently used.

In addition, it leverages users' music preferences for precise content recommendations, with content providers contributing their material to Media Controller via cloud-based interfaces.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/s-V0oBwhRUO8bhxGGe8Wng/en-us_image_0000002800110036.png?HW-CC-KV=V1&HW-CC-Date=20261205T130447Z&HW-CC-Expire=31536000000&HW-CC-Sign=1FA0FE8516021FA70594CF03FD8F71BF448E21C18259DE5367579036D5DE27CE)

#### Recommendation Slot Allocation Rules

As a public system-level entry, the Audio Recommendations service of Media Controller is designed to ensure equitable distribution of resources that align with user expectations.

- Target applications: applications that fall into the "Entertainment - Music" and "Entertainment - Radio" categories on AppGallery.
- Allocation rules: The allocation is determined by the total usage time of applications by users over the past 30 days. Applications that are used more frequently and for longer durations will be allocated more slots. For example, if a user predominantly uses application A, then application A will be granted the most prominent slots for increased visibility.

#### Constraints

This service is available only in the Chinese mainland.

#### How to Access

Access to the Audio Recommendations service is limited and requires prior application. To use this service, submit a request via email to Huawei operations team. They will arrange a dedicated contact person to assist you within 5 working days.

- Email address: [support@huawei.com](mailto:support@huawei.com)
- Email title: [Apply for using the Audio Recommendations service]-[Company name]-[Application ID or package name]. For details about how to query the application ID or package name, see [Viewing App Basic Information](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-appinfo-0000001100014694).
