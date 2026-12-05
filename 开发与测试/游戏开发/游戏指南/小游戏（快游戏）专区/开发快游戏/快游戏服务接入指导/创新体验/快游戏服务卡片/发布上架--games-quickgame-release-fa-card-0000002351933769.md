---
title: "发布上架"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-release-fa-card-0000002351933769
fileName: games-quickgame-release-fa-card-0000002351933769
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > 小游戏（快游戏）专区 > 开发快游戏 > 快游戏服务接入指导 > 创新体验 > 快游戏服务卡片"
updated: "2026-11-12 01:26:19"
---
# 发布上架

在真机设备上反复验证功能后，您可以正式在HarmonyOS 开发者中心上架元服务，并分发至服务中心，为用户提供对应的游戏服务。

#### 配置签名信息

在DevEco Studio中配置工程的数字签名信息可以保证元服务的完整性和安全性。正式上架元服务仅支持手动签名方式，您需要手动申请并填写证书、文件信息，详细配置步骤请参见[手动配置签名信息](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-signing-manual)。

#### 选择build Variants

打正式发布包前，请在DevEco Studio界面左下角选择“build Variants”，选择“release”。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/ufy7BBEaSb2Ys_Xet_vuSA/zh-cn_image_0000002366335594.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=2638D6724E87E847BC705E06EECDE1619A9E4172F4CE151EBE0399D224732D52)

#### 编译构建

1. 编译构建是将元服务的源代码、资源文件等打包成可以发布的APP上架包。菜单栏选择“Build > Build APP(s)”进行构建APP软件包。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/kK9I06q3QRyZx2gOjP9pwA/zh-cn_image_0000002399695525.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D27C0BDAD6EC7FACC734D82BAE5613C9CA188401897C579917DF61D464DDFD7)
2. 工程目录结构切换为“project”视图后，APP包体存放至工程的“build”文件夹下。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/SkxQLYo5SgaqDps_v9IleQ/zh-cn_image_0000002366175710.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=3A119101A51BB4A5BC9744807DFCC2245487DBE058F1CA175B1DA1FDA0373482)
  APP正式包仅做上架使用，无法本地安装。

#### 上架元服务

前往[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console)配置并上架元服务。详细流程请参见[上架元服务](https://developer.huawei.com/consumer/cn/doc/app/agc-help-harmonyos-releaseservice-0000001946273965)。

上架时请注意，元服务的**应用图标**位置请上传按照216*216尺寸模板设计的元服务图标。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/0LeddSjVSlu9lsdJ3E7nDA/zh-cn_image_0000002399815405.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=53771B8B6B90F4FC3B00820D2E6983BC61FEF2F1F27BAC05980486AE8C496A43)
