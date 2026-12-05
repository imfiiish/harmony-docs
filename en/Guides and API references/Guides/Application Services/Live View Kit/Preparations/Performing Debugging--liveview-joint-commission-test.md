---
title: "Performing Debugging"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/liveview-joint-commission-test
fileName: liveview-joint-commission-test
lang: en
section: "Guides and API references > Guides > Application Services > Live View Kit > Preparations"
updated: "2026-12-02 11:49:12"
---
# Performing Debugging

If you need to debug and verify Live View Kit on devices, you can click **Manage debugging device** to add devices for debugging. Devices added to the debugging list will bypass the verification of the local live view creation permission.

The debugging device management function can also be used to let users experience the live view feature before the official rollout by adding their devices as debugging devices.

**After the live view feature is fully tested on the debugging devices, you can apply for the formal permission on Live View Kit.** (Be sure to attach the screenshots of the debugging results when you apply for the formal permission.)

#### Constraints

- The added debugging devices will be processed and take effect within 24 hours. The debugging permission validity period is the same as the push token validity period.
- Debugging devices must be added based on push tokens. You can add up to 100 debugging devices for each app.

#### Adding Debugging Devices

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), click **Development and services**, and find your project in the project list. Then, go to **Grow** > **Push Kit** > **Settings**. The **Settings** page is displayed.
2. Select your app, click **Manage debugging device** next to **Live view**, and add debugging devices based on [push tokens](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-get-token). Then you will be able to perform debugging on these devices.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/FDA4MRRCQdSqV8snJCtlFw/en-us_image_0000002800270386.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=F392B9F0B1087BC1CAD4D058B4F8C3686A02B77BA7250C5C951CA364E904EF09)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e8/v3/OOkDnueSTreUE6qiRWPEXA/en-us_image_0000002800110454.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=5620F0FE606CF025D2D5B5160AE1BA683EB1C831DE1A3102D8AAE5176D81F3DE)
