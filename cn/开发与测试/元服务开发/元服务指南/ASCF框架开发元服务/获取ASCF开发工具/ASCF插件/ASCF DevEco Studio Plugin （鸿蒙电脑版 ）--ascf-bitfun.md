---
title: "ASCF DevEco Studio Plugin （鸿蒙电脑版 ）"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/ascf-bitfun
fileName: ascf-bitfun
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ASCF框架开发元服务 > 获取ASCF开发工具 > ASCF插件"
updated: "2026-11-27 07:14:46"
---
# ASCF DevEco Studio Plugin （鸿蒙电脑版 ）

ASCF DevEco Studio Plugin 推出了适配鸿蒙电脑版的版本，旨在为元服务（HarmonyOS元服务）开发者提供高效、便捷的一站式开发体验。该助手集成了项目创建、代码转换、热更新，调试等核心功能。

#### 环境要求

为保证功能正常运行，PC系统及ASCF版本要求如下：

- 鸿蒙PC系统版本：HarmonyOS 6及以上。
- ASCF Toolkit：1.0.16及以上。
- ASCF助手：1.0.9及以上。

#### 安装使用

1. 申请[鸿蒙电脑版DevEco Studio](https://developer.huawei.com/consumer/cn/activity/developerbeta/deveco-studio-preview)体验名额。
  当前鸿蒙电脑版DevEco Studio处于测试阶段，申请通过后即可下载体验。
2. 下载[ASCF助手](https://h5hosting-drcn.dbankcdn.cn/cch5/wallet/ascf-cn/ascf-plugin-bitfun/ascf-plugin-bitfun.bfx)。
3. 点击左侧面板中的插件面板，点击“+”号选择插件，选择下载的ASCF助手进行添加。
4. 在侧边栏出现元服务图标![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/90/v3/iPr32pG-QZumt6h8mqC4uQ/zh-cn_image_0000002796999532.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D8740A47EE02D2F7AA000CE550BAF459B6751FB040B799763E0DDF5966003F6)即安装成功。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/Hh4j_9WDTUygAEUITEHWZg/zh-cn_image_0000002825599439.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=93CACCE6376AE3F12E7C6C671664885B05B7A309FEF6D23BC881DC8904AD98DE)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/rvHtenQhQKqSCHSIbrS42A/zh-cn_image_0000002825519473.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=7CE2E4E62A85926845871E0ED8DD7639E293344F90C4C93DD6BC423DF0806D8C)

#### 新建/导入项目

#### 新建项目

1. 点击新建项目按钮，打开新建项目页。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/ti0nRlZaTCiXvx9H-dx3cw/zh-cn_image_0000002797159474.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=A659AA464C9D14B6E53D03F73597FD565A1B438405BDA470E0F67A987FF95095)
2. 按提示配置项目信息并创建项目。
  参考[ASCF助手配置项目信息](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/ascf-assistant#新建项目)。
3. 签名。
  构建元服务需要先配置好签名，可以使用自动签名或手动方式完成签名，详情请参见[签名](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-signing)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/Nvx51p5WRQCyIP-3c_EyKw/zh-cn_image_0000002796999534.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=BA71A34B3107309CFE6471D5B65B55EDC03DD4184C11E588A6AF9647C8E4E287)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/gkVvOF0oRQyx4oIaOpB_Qg/zh-cn_image_0000002825599441.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=B93BF7D4C6398502B579248AD00245871B2514E4B345D3D4057DCCBB6A650D69)

#### 导入ASCF项目

参考[导入ASCF项目](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/ascf-assistant#导入ascf项目)。

#### 转换小程序项目为ASCF项目

1. 打开新建的ASCF项目，删除其中的ascf/ascf_src目录。
2. 点击转换按钮，选择小程序项目。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/o7ku_sgQT1GioBXtuF7I8Q/zh-cn_image_0000002825519475.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=192E444A78EB37F94616FA82AB0290190DD6F313BCD6322A9560FDDFD90FB2EA)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/TTHJYpkSR7yNqL1s0UtSig/zh-cn_image_0000002797159476.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=FCBFCB88EB4F6A8E2216064185B1A710B989D96E6C49074076DAF92BBEF08171)

#### 开发指导

在开发过程中，ASCF开发助手支持以下特性，能够帮助开发者更便捷、高效地开发元服务。

- ASCF开发助手支持一键创建页面、组件。
  通过在目录文件下右键，选择一键创建页面，即可快速生成页面所需的文件。
- 一键生成元服务图标。
  详细请参考[元服务图标生成工具](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/ascf-assistant#元服务图标生成工具)。

#### 编译元服务

#### 预览器

鸿蒙电脑版DevEco Studio支持在PC上运行元服务，无需额外的设备链接。需要先在系统设置中打开无线调试，然后重启ide。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/9C8jTsjSQ3OxbcVBrNKbkA/zh-cn_image_0000002796999536.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=C2D116956C354D0DB8AE86E11ECFBDCC2FE50D675704D563EAB14F3580CF2067)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/ZqD25KGEQjm1EWwqsL45ZA/zh-cn_image_0000002825599443.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=540049703CA9AFEA96644D62E35A1FBF3E38FF7304059CFB57E49D97A2F990AB)

可以点击鸿蒙电脑版DevEco Studio下方运行按钮，编译元服务。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/GsHIreDCRwShm2JCAeUeqA/zh-cn_image_0000002825519477.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=438BEE9C7CCB62CC18F9936813E5DE9A158DA71B4A655C85FDAE09409CC156FB)

#### 功能按钮介绍

同[功能按钮介绍](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/ascf-assistant#功能按钮介绍)。

#### 元服务图标生成工具

同[元服务图标生成工具](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/ascf-assistant#元服务图标生成工具)。

#### 开发者主页

同[开发者主页](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/ascf-assistant#开发者主页)。

#### 鸿蒙电脑版DevEco Studio顶部搜索框命令

按下快捷鍵Ctrl + Shift + A如图所示，可以执行ASCF相关的命令。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/1cCB7YimTPuSDiX3xL_1FQ/zh-cn_image_0000002797159478.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC9BD9EA5ADB09C67356BDC175FA67E9F2B6568CDCCB43A11187F96E83B858EE)

#### 插件内置命令

同[ASCF插件内置命令](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/ascf-assistant#插件内置命令)。

#### 插件配置

可通过点击左上角图标![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/iPqcBWlgTPyfRdOrcpfVqg/zh-cn_image_0000002796999538.png?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=1371CB70C636904C11C8F1C862713A5A8DB110194B107F10B92B951EBD546A7C)选择“设置” -> 在搜索设置中输入ascf，可设置ASCF助手插件的行为。插件配置同[ASCF插件配置](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/ascf-assistant#插件配置)。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/S5MPBLjyRseNAVbY5SK1tw/zh-cn_image_0000002825599445.jpeg?HW-CC-KV=V1&HW-CC-Date=20261205T121327Z&HW-CC-Expire=31536000000&HW-CC-Sign=7DA18F14B695F3D0987A3FF1C72B1E6BD7C17EEB6680C38D876FE8522346465F)

#### 功能限制说明

在鸿蒙电脑版 DevEco Studio上，存在以下限制：

- 暂不支持视图层调试（webview调试）。
- 暂不支持swc编译。
- 暂不支持全局安装ASCF命令行。
- 暂不支持中英文切换。
- 暂不支持ASCF接口、组件语法提示和代码补全。
- 暂不支持缓存。
