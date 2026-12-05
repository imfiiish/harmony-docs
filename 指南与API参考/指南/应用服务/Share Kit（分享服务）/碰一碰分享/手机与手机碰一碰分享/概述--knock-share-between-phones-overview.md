---
title: "概述"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/knock-share-between-phones-overview
fileName: knock-share-between-phones-overview
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Share Kit（分享服务） > 碰一碰分享 > 手机与手机碰一碰分享"
updated: "2026-11-30 07:09:00"
---
# 概述

Share Kit推出碰一碰分享，支持用户通过碰一碰发起跨端分享，可实现传输图片、共享Wi-Fi等。

#### 场景介绍

- 宿主应用进入一个可以分享的界面，比如打开或者选中的一个文件、一条备忘录、一个联系人详情，或个人热点/Wi-Fi等。
- 宿主应用可以分享多个内容，如选中的多张图片等。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/5IpV2C7gQyO2FpFuQPyL8A/zh-cn_image_0000002826512941.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=05AEA5F4E333DA55DEEE5159B38260E5438010B77B0BC4547B82E90CD23381DB)

#### 业务流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/GaHmPL5fRauuxyhRnR4B8g/zh-cn_image_0000002826512947.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=6BE273BB4D54E2774537A242F681249B197D1FCD47472AD4017311D98F0B699D)

流程说明：

1. 宿主应用注册碰一碰分享事件，并与亮屏且解锁的对端设备碰一碰。
2. 宿主应用发现设备，调用碰一碰分享事件回调，在回调事件中构造分享数据并发送。
3. 目标设备接收并处理分享数据。
4. 宿主应用解除注册碰一碰分享事件。

#### 使用约束

手机应用发起碰一碰分享时，双端设备需要在**亮屏、且解锁**的状态下并且都已开启华为分享服务（系统默认开启），设备顶部轻碰即可触发。如果用户已手动关闭华为分享服务开关，轻碰事件触发时，用户会接收到系统通知提示开启。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/e-AmAHGrQz2Z18ZwUKINQA/zh-cn_image_0000002798152952.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=149FDEE652A4D30E251F77143B553B954C50DCAF68C1E9D925E875C9EDD96497)

Share Kit的处理机制：

- 任意一端设备不支持碰一碰能力时，轻碰无任何响应。
- 宿主应用无法获得分享结果，Share Kit会通过系统通知消息告知用户对端接收或拒绝。

#### 环境要求

- 支持的手机系统：[HarmonyOS NEXT Release](https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/overview-500#section62333015377)及以上版本，可使用[canIUse](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-syscap#caniuse)判断系统能力是否支持。
  ```
  if (canIUse('SystemCapability.Collaboration.HarmonyShare')) {
    // 支持一碰分享的能力.
  }
  ```
- 集成开发环境：[DevEco Studio NEXT Beta1](https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/overview-500#section1457031563711)及以上版本。
