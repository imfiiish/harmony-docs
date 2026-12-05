---
title: "概述"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/knock-share-pc-phones-overview
fileName: knock-share-pc-phones-overview
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Share Kit（分享服务） > 碰一碰分享 > 手机与PC/2in1碰一碰分享"
updated: "2026-11-30 07:09:01"
---
# 概述

#### 场景介绍

Share Kit支持Phone和PC/2in1之间的碰一碰分享。利用PC/2in1设备的屏幕感知能力，识别Phone轻碰屏幕的动作及位置，实现PC/2in1窗口级的交互。

**从6.1.0(23)版本开始，支持Phone与Tablet设备之间的碰一碰分享。支持机型的产品型号也可以参考[社区问答贴](https://developer.huawei.com/consumer/cn/forum/topic/0204230812498813456?fid=0104164651529951067)。**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/5UqBGfoYQ4qmkh9DKHlHzQ/zh-cn_image_0000002798152946.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=58EE8165482144B5FDBE35164BD83CD48AC8C5780F7063AB8AF23DA03F18B23C)

#### 业务流程

- PC/2in1设备作为数据接收端
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/Mna51LYdS2yJxDBv_KMCjw/zh-cn_image_0000002797993030.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=069E5BA787044A53F7C76DCEE4EBE99B8E9683100D10D7EC4BDD78620EDEA283)
- PC/2in1设备作为数据发送端
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/Y4Ut5wm_RouqLu_GC9nHPg/zh-cn_image_0000002826632897.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=462007E95510A47AC2E2370012226DA779FB7CB07BDB9382A6BE47131A47F42A)

#### 双向分享限制

从6.0.0(20) Beta5版本开始，手机与PC/2in1设备之间不支持双向分享。遵循以下机制：

- 当手机前台有可分享内容时，无论PC/2in1设备前台窗口是否有可分享内容，优先将手机作为发送端，PC/2in1设备作为接收端。
- 当手机前台无可分享内容且PC/2in1设备前台窗口有可分享内容时，PC/2in1设备作为发送端，手机作为接收端。
- 当手机前台和PC/2in1设备前台窗口均无可分享内容时，遵循无内容分享逻辑。

对于6.0.0(20) Beta3及之前的版本，当手机前台和PC/2in1设备前台窗口均有可分享内容时，支持双向分享（发送分享内容的同时也可接收到分享内容）。

#### 使用约束

- 手机与PC/2in1设备间碰一碰分享需登录相同的华为账号。
- 仅支持直板手机或折叠手机直板态与PC/2in1屏幕碰一碰分享。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/GN433sWTQ4O4C7pbh1XM7g/zh-cn_image_0000002826512955.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=D5A0A40B154DD86151DA4DD9A830D7259697BA72B40F1FB8D07F94C064983468)
- 轻碰屏幕交互约束：
  - 手机与PC/2in1屏幕俯视夹角应≤5°。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/mfSHkJmfTwCRmDepA_CgyA/zh-cn_image_0000002798152960.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=F0F557D536D5CD8F373ADC247373BDA358B85992D13BCBD7F1AE25C196500D7F)
  - 手机与PC/2in1屏幕侧视夹角应＞35°。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/CrSqQSmbRtelxZJUT_vmrQ/zh-cn_image_0000002797993032.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=B7F9858B3D9E7DD8C240B51AEAD10E4DAF368F9FE3205F05EC220DE7F32111FE)
  - 手机与PC/2in1屏幕正视夹角应≤25°。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/GHMbr63bSiSgjf42j4pzxQ/zh-cn_image_0000002826632899.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=137732925CEBF2AFFF7AEFFCA2D540731701A2A596193463FDEC47A9BBBF0B41)
  - 手机不能超出PC/2in1设备屏幕。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/QFUehxhUT0mkGxzNmQwB2A/zh-cn_image_0000002826512957.png?HW-CC-KV=V1&HW-CC-Date=20261205T121214Z&HW-CC-Expire=31536000000&HW-CC-Sign=5EF308BD81B0ED89F2AAD80605FB3EEEE55B20A627E9539275F71B4ACDC19EC8)
- 支持官方手机保护壳，不支持过厚的手机外壳。

#### 环境要求

- 支持的PC/2in1系统：[HarmonyOS 6.0.0 Beta1](https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/overview-600#section1836613212578)及以上版本。
- 集成开发环境：[DevEco Studio 6.0.0 Beta1](https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/overview-600#section1836613212578)及以上版本。

#### 代码示例

- PC/2in1作为发送端接入参考：[发送分享数据](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/knock-share-between-phones-content#发送分享数据)
- PC/2in1作为接收端接入参考：[分享内容直达应用界面](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/knock-share-pc-phones-sandbox)
