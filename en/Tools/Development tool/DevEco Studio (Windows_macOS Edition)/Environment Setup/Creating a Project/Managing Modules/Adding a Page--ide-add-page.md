---
title: "Adding a Page"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-add-page
fileName: ide-add-page
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules"
updated: "2026-12-03 06:51:32"
---
# Adding a Page

To an ArkTS project you can add pages – each individual page is a separate document of the app/atomic service. You can design multiple pages for your app/atomic service, manage their files on a per-page basis, and schedule page redirection through routing APIs, so as to implement decoupling of app/atomic service functions. To add a page, perform the following, after which an .ets file is generated in the **pages** folder:

Since DevEco Studio 6.1.0 Beta2, you can add the map page and payment page to automobile head units in projects using API version 23 or later.

#### Procedure

1. In a project directory in the stage model, right-click **pages** in the **ets** folder, choose **New** > **Page** from the shortcut menu, and select any of the following page types:
  - Empty Page: a common page that implements a basic Hello World example.
  - Map Page: a map page that presents map views. This feature is only available on phones and automobile head units.
  - Payment Page: a payment page that can trigger a payment dialog box when the designated button is tapped. This feature is only available on phones and automobile head units.
  - Iap Page: a page for in-app purchases of virtual or digital goods. It follows the IAP Kit scenario-based template and allows for quick generation of related code.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/v6Pfig9uSCieTJNxCh7n-A/en-us_image_0000002821823451.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE8F22F46B2272A5D31FFEA1906B6D4C3C6869F23F8ABE4BFBA3F90677A891F4)
  For projects of API version 10, only common pages can be created. To create other types of pages, switch your project to API version 11 or later first.
2. Enter a page name consisting of uppercase letters, lowercase letters, digits, and underscores (_), and click **Finish**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/mA_GW3mfSri_NWVcyeHsqA/en-us_image_0000002792863536.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=F6DA3B98B16787524D3FCC06D651965537B3FBA5E1601608FE2A9B4082DE9476)
