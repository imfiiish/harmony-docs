---
title: "配置策略"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-policy-configuration-0000002395190469
fileName: gameobe-policy-configuration-0000002395190469
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > HarmonyOS 开发者中心准备"
updated: "2026-10-26 08:59:19"
---
# 配置策略

联机对战服务为每款游戏提供了房间管理功能，您可以在控制台对房间延时解散、玩家掉线重连时间进行设置。

#### 前提条件

- 您已开通联机对战服务。
- 您已规划房间延时解散和玩家掉线重连时长。
  时长可设置范围为0秒~180秒，“延时解散时长”应大于“允许掉线重连时长”。

#### 解散策略

为了防止程序运行过程中存在大量的空闲房间实例，您可以在HarmonyOS 开发者中心设置房间的解散策略。当房间内玩家全部掉线时，超过设置的延时解散时长，房间将自动解散并释放。

1. 登录HarmonyOS 开发者中心，选择“应用管理”。
2. 点击应用名称右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/54/v3/CnXIL-WxQaqIRU4JfT_HcA/zh-cn_image_0000002765379054.png?HW-CC-KV=V1&HW-CC-Date=20261205T121334Z&HW-CC-Expire=31536000000&HW-CC-Sign=A225D05638099835439B304BCC38E91FC81E904C900E7A3C9D9918BCD347F82D)，在列表中选择您的游戏应用。
3. 在左侧导航栏中选择“开放能力配置 > 联机对战服务”或点击顶部搜索按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/vrhBohJKSp6OKN1N-GmdJQ/zh-cn_image_0000002794657843.png?HW-CC-KV=V1&HW-CC-Date=20261205T121334Z&HW-CC-Expire=31536000000&HW-CC-Sign=F72B52309EDE177D39F63833D221CB739824C28DC4032F82ECB374984A0667F0)搜索“联机对战服务”，进入联机对战服务页面。
4. 选择“房间管理 > 解散策略”，点击房间对应“操作”列的“编辑”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/T624Xi30RSm378ZLZFC_5w/zh-cn_image_0000002510959640.png?HW-CC-KV=V1&HW-CC-Date=20261205T121334Z&HW-CC-Expire=31536000000&HW-CC-Sign=A5C36411A9275D7C3916BDAFD39FFF46C08657BB05053541005868FD8CD0B395)
5. 设置“延时解散时长”，完成后点击“提交”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/0CVl96lbSdSp1M1bwF4wcg/zh-cn_image_0000002511119642.png?HW-CC-KV=V1&HW-CC-Date=20261205T121334Z&HW-CC-Expire=31536000000&HW-CC-Sign=478C4E497A9E78D76CBAB217360DD957FB5AAE3FA55CA93B224AAA893FB66E50)
  - “延时解散时长”默认为0秒，当房间内玩家全部掉线时，房间将自动立即解散并释放。最长可设置为180秒。
  - “延时解散时长”应大于重连策略中设置的“允许掉线重连时长”。

#### 重连策略

在游戏过程中，因网络状况、操作不当等原因，可能会导致玩家掉线。为此，您可以在HarmonyOS 开发者中心定义玩家掉线重连的延时时间。当房间内玩家掉线后，在设置的允许掉线重连时长内，仍可以重新回到房间继续游戏。

1. 登录HarmonyOS 开发者中心，选择“应用管理”。
2. 点击应用名称右侧的![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/5MSz5T14RZGPjjpaAvr52w/zh-cn_image_0000002794657847.png?HW-CC-KV=V1&HW-CC-Date=20261205T121334Z&HW-CC-Expire=31536000000&HW-CC-Sign=05762E4DCD40DC69B64B625106D55169B615043C1358B0C5DFD546420F6C50AA)，在列表中选择您的游戏应用。
3. 在左侧导航栏中选择“开放能力配置 > 联机对战服务”或点击顶部搜索按钮![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/xyANJqsuQKmRCXeihTzOcA/zh-cn_image_0000002794577623.png?HW-CC-KV=V1&HW-CC-Date=20261205T121334Z&HW-CC-Expire=31536000000&HW-CC-Sign=B4DE8557FE0F5A438F5EB39D3C025D07366FB215A4642872B24E4A0C11552E63)搜索“联机对战服务”，进入联机对战服务页面。
4. 选择“房间管理 > 重连策略”，点击房间对应“操作”列的“编辑”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/goWESRQcQ8Gv5Mr059OcZQ/zh-cn_image_0000002542719607.png?HW-CC-KV=V1&HW-CC-Date=20261205T121334Z&HW-CC-Expire=31536000000&HW-CC-Sign=A35B6115CEBE748C3A3B7ACBB2B7A9C57A504067B2F8644F9699A6F701517BCE)
5. 设置“允许掉线重连时长”，完成后点击“提交”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/waDciNEbRiiCIL80R2bv_g/zh-cn_image_0000002542599607.png?HW-CC-KV=V1&HW-CC-Date=20261205T121334Z&HW-CC-Expire=31536000000&HW-CC-Sign=90D279699E3D139BFBC7060089BF96610A09E2BA43210A7DD6E02C0AAAAA7630)
  - “允许掉线重连时长”默认为180秒（最长），最短可设置为0秒。超过设置的“允许掉线重连时长”，玩家将无法回到房间继续游戏。如果设置为0秒，则房间内玩家掉线后，无法回到房间继续游戏。
  - “允许掉线重连时长”应小于解散策略中设置的“延时解散时长”，否则玩家将可能无法重连，报错信息为：ROOM_NOT_EXIST。
