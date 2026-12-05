---
title: "Live View Template Use"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/liveview-faq-4
fileName: liveview-faq-4
lang: en
section: "Guides and API references > Guides > Application Services > Live View Kit > FAQs"
updated: "2026-12-02 11:48:58"
---
# Live View Template Use

#### When the Progress Visualization Template Is Used and indicatorType Is Set to INDICATOR_TYPE_OVERLAY, an Overly Wide Image Cannot Fully Overlay the Progress Bar

When **indicatorType** is set to **INDICATOR_TYPE_OVERLAY**, the icon area is 64 x 56 vp. If an image is too wide, it will be scaled proportionally. Therefore, you need to adjust the image size and style for the desired effect.

Expected effect: ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/RFZYsDA5T920fDZUvdFWQQ/en-us_image_0000002800270402.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=94CD856D7760937C5641F881540AE5EF043B3666ED427A500928EAC00D42350A)

#### How to Change the Icon in the Upper Left Corner of a Live View

Only the navigation template provides [currentNavigationIcon](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/liveview-liveviewmanager#navigationlayout) for you to set the icon in the upper left corner of a live view. Other templates display the app logo by default and do not support changing the icon.
