---
title: "选择待发布软件包"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-atomic-choose-pkg-0000002327731073
fileName: agc-help-release-atomic-choose-pkg-0000002327731073
lang: cn
section: "上架分发与运营 > 上架 > 发布应用 > 发布元服务"
updated: "2026-10-09 13:45:31"
---
# 选择待发布软件包

从上传的版本中选择需要发布的软件包。

#### 前提条件

已[上传软件包](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-atomic-upload-pkg-0000002293811142)，且软件包同时满足如下条件：

- “使用场景”为“测试和正式上架”。
- 合法性检测结果为“已达标”。

#### 操作步骤

1. 登录HarmonyOS 开发者中心，进入“应用管理”页面。
2. 左上角筛选要发布的元服务。
3. 左侧导航选择“元服务上架 > 版本信息”下待发布的版本。
4. 进入“软件版本”区域，点击“版本选取”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/D3rXiYbsSbGVlLSKE9oosA/zh-cn_image_0000002748610147.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=E1C3E31F5E0ED0379D169347B8A56ECF478DFAA345EDE29C5F2DE90F0D165FE4)
5. 弹出窗口将展示已上传的、通过合法性检测的软件包，选择待发布的软件包，点击“选取”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/jriPLlMeREKGvxrW8S2Mfw/zh-cn_image_0000002719090166.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=A60E11BE851832ABDA5307E51F0ACD7B83C47DA1D3D003085425CC8B50785339)
6. 当您发布软件包的API Level ≥ 11时，可以设置是否对软件包进行加密。加密的影响、效果详细参见应用加密。
  - 加密：用户在客户端安装的软件包为加密的，安全性较高。
  - 不加密：用户在客户端安装的软件包为不加密的，应用的启动速率较快。
  如果元服务的设备仅包含运动手表，则不支持加密。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/S9yE1n-oRE2O2yowgQqlKA/zh-cn_image_0000002718930250.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=E29C169FD035773ED133771F314BC140A844D0A14C676D345C5CDCFE4FA7F46D)
7. 当您的元服务正式版本下架之后，再次上架时，选取软件包的版本号要高于历史发布过的全网版本号。不满足要求的软件包无法选择，如下图：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/81ThtToCTeSeV9hoK6I-MA/zh-cn_image_0000002748530075.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=02A0DA5F3DCA82B9F4AB48EEC8AC112CC675F24A3F70A680A121FE4D2DDA28CC)
