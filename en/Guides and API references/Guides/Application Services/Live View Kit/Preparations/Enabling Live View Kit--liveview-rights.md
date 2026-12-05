---
title: "Enabling Live View Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/liveview-rights
fileName: liveview-rights
lang: en
section: "Guides and API references > Guides > Application Services > Live View Kit > Preparations"
updated: "2026-12-02 11:48:58"
---
# Enabling Live View Kit

To integrate Live View Kit into your app and complete the debugging, you need to enable Live View Kit in advance.

#### Procedure

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and click **Development and services**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/0oBG-c7-QhS9N9Q2ez_HAg/en-us_image_0000002828670273.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=E163EEC78E70F4E4862BB326BA6D04945AE84B7C3CEABBA6FF4D862B69C11ECC)
2. Find your project and click the app for which you want to enable Live View Kit.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/T6ZkVMU6QCuCWIxpmEZLaw/en-us_image_0000002800270382.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=16F6F95EF4A8445D8E5953EEF7924850A0568830D0FCB5E2F5250E1E82FEDA67)
3. Go to **Project settings** > **Manage open capabilities**, and click **Request** next to **Live View Kit**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/LHmr3Ld6R5q0Khz2HhJpIQ/en-us_image_0000002800110450.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=183F0E8A4B3481F777E50CF041ABC5DD086DA1F453CF72ED6F317CC6529CFCF3)
4. Provide the required information, including the scenarios, scenario description, and attachment, according to the template in **Request reason**, and click **Submit**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/P3gf9f05T3W4FLF3M2XX1Q/en-us_image_0000002828550345.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=CFE0EAB35968A708BA689066B878FE3C6270562FC19C6FACBE0067F13C090CD3)
  - You can use the LiveViewDevelopmentAssistant to design the scenario nodes and solution view based on the Live View Design Specifications. After the design is complete, archive and submit the solution as an attachment to apply for the relevant permission.
5. You will receive the Live View Kit request result within three working days. Please check the service enabling request information in the interaction center.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/xZXbs9n8TdKbXTnb_-XsSg/en-us_image_0000002828670275.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=90CE3EB0B5A599040B31A46214A5F7E0DA247CC7B7D8BA4D7B1C0537724C4D76)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/7PI0mP6ZRmy5q8vSsxnohA/en-us_image_0000002800270384.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=C6F690E059960BE0D80824E771962A9E7F1C46E0EECE0BBBDFDA66CBF9980D58)
6. After your Live View Kit request is approved, sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), go to the **Certificates, app IDs, and profiles** page, click **Profiles** on the left, click **Add** in the upper right corner of the page to generate a new profile, and download the profile to the local path. When [releasing your app](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-publish-app), you need to package the profile into the app package.
  For details about how to generate a profile, please refer to [Managing Profiles](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-profile-0000002270709473). For details about how to package the profile into the app package, please refer to [Configuring Signature Information](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-publish-app#section945904791115).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/3QIrJYA8SJa6XaQHLp6t6g/en-us_image_0000002800110452.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=2C20C24352B311943D7FF3E4DC3F80313BB9EA53F854A4C7F2BAEFF29EA77502)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/IBxSVPWSR_OrwaQwAX59gw/en-us_image_0000002828550347.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=6CB46F2FB810705D79247D2D7C0799613E11BEE92925618FD70DF34755D1B9B0)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/5JbUnTsBQKK-q0eYBPw4wQ/en-us_image_0000002828670277.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=6035939B740A41D94A59A7C969F5E692910CE80C61C8610711FE2652E027936E)
