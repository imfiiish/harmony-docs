---
title: "Data Processing Location Policies"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-datalocation-strategy-0000001283213602
fileName: agc-help-datalocation-strategy-0000001283213602
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Creating Your Project and App"
updated: "2026-04-09 08:54:06"
---
# Data Processing Location Policies

In AppGallery Connect, selecting a proper data processing location for a service is controlled by either of the following policies:

- Manually manage and specify data processing locations: Your app can access all enabled data processing locations.
- Allow apps to access only the default data processing location: Your app can access only the default data processing location.

The following lists the policies applicable to each service.

| Service | Manually manage and specify data processing locations | Allow apps to access only the default data processing location |
| --- | --- | --- |
| Auth Service | √ | - |
| API gateway | √ | - |
| Crash | √ | - |
| APM | - | √ |
| Push Kit | - | √ |
| Remote Configuration | √ | - |
| App Messaging | √ | - |
| App Linking | √ | - |
| Dynamic Tag Manager (DTM) | - | √ |
| Awareness Kit | - | √ |
| Search Kit | - | √ |
| 3D Modeling Kit | - | √ |

To check the policies applicable to each service, go to **Project settings** > **Data processing location**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/Yyws2qvlT5SyZ-6uji-5Qg/en-us_image_0000002568038803.png?HW-CC-KV=V1&HW-CC-Date=20261205T130700Z&HW-CC-Expire=31536000000&HW-CC-Sign=0076EC8F5109F7D755160142DFB867B5C888BC7883E065700473C34F2B357466)
