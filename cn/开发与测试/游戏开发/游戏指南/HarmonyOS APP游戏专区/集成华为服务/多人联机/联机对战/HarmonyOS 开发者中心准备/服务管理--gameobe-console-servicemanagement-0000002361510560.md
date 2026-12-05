---
title: "服务管理"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-console-servicemanagement-0000002361510560
fileName: gameobe-console-servicemanagement-0000002361510560
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > HarmonyOS 开发者中心准备"
updated: "2026-10-26 08:59:17"
---
# 服务管理

在服务管理页面，联机对战提供了当前服务状态展示、服务关闭及接入安全加固开启/关闭等功能。

#### 前提条件

您已[开通联机对战服务](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-enable-0000002395350369)。

#### 操作步骤

1. 登录HarmonyOS 开发者中心，选择“应用管理”。
2. 点击应用名称右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/kdr46IHZT2iMArkVWwJ8gg/zh-cn_image_0000002765219124.png?HW-CC-KV=V1&HW-CC-Date=20261205T121334Z&HW-CC-Expire=31536000000&HW-CC-Sign=E42F62131135B8538305C52B4CFD54EDDE85521EFE722A3FB2D5EB8096FD4242)，在列表中选择您的游戏应用。
3. 在左侧导航栏中选择“开放能力配置 > 联机对战服务”或点击顶部搜索按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/ZQbtAeM6TJGiis-Pc-TZag/zh-cn_image_0000002765219126.png?HW-CC-KV=V1&HW-CC-Date=20261205T121334Z&HW-CC-Expire=31536000000&HW-CC-Sign=1F85354D1BF314864CA8CC0DF79D38A0E2157FD56981D66794859312B7FC4CD0)搜索“联机对战服务”，进入联机对战服务页面。

#### 开启安全加固

开启安全加固功能，有助于增强服务的安全性。

1. 在联机对战服务管理页面，通过开关控件，选择开启安全加固功能。
  开启接入安全加固功能后，您还需要生成签名用于初始化SDK完成接入鉴权，具体请参见[使用签名初始化SDK](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-signature-js-0000002395350417)。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/Mx1X82niRw65iJ2jkwYsGg/zh-cn_image_0000002395190873.png?HW-CC-KV=V1&HW-CC-Date=20261205T121334Z&HW-CC-Expire=31536000000&HW-CC-Sign=F2C5C0775D0B65F11B0D20D8FDAF2D4B3A0EA6D4A86F0F5CA4F42B928FF5A384)
2. 在弹出的提示框中，点击“确定”。
  如需停止使用接入安全加固功能，可通过开关控件，关闭该功能。关闭接入安全加固功能后，您的数据安全会存在潜在风险，请谨慎操作。
3. 计算签名需要使用您的游戏私钥，请先前往“开放能力配置 > 游戏服务”开通游戏服务，并记录下“游戏私钥”信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/JWdmZG-ESwm01NXlBD6mIw/zh-cn_image_0000002794577619.png?HW-CC-KV=V1&HW-CC-Date=20261205T121334Z&HW-CC-Expire=31536000000&HW-CC-Sign=FDC93B65347EB246E7CE17DE0A05B766573999660B08ADADBBFC9B3EB5C41F6A)

#### 关闭服务

关闭服务后，联机对战服务将立即停止，但游戏中的玩家在结束游戏前仍可继续进行对战。同时，关闭服务将会导致您的配置信息丢失，请您谨慎操作。

1. 在联机对战服务管理页面，通过开关控件，选择关闭服务。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/47/v3/Ix9eQ_UgQfuDXhT0myzHUw/zh-cn_image_0000002395350737.png?HW-CC-KV=V1&HW-CC-Date=20261205T121334Z&HW-CC-Expire=31536000000&HW-CC-Sign=58031639BEFC4F3E8225B2194420DB7A1C628EA21459DE2DB54EA1FC198E20E4)
2. 在弹出的确认框中，点击“确定”。
