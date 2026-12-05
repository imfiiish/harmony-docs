---
title: "C#（Native）"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-integratingsdk-csharp-native-0000002393227057
fileName: games-gamemme-integratingsdk-csharp-native-0000002393227057
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > 集成SDK > C#"
updated: "2026-10-26 08:59:25"
---
# C#（Native）

游戏多媒体C# SDK提供了实时语音、实时信令、语音消息、效果音播放和语音转文本功能，支持团结游戏引擎。

#### 开发准备

团结引擎：推荐1.3.0版本（打包HarmonyOS包时使用）

#### 集成步骤

#### 集成C# SDK

1. 下载游戏多媒体SDK压缩包并进行解压，SDK包解压后有以下几个部分。
  | 目录名 | 说明 | 功能 |
  | --- | --- | --- |
  | Plugins | SDK库文件。 | 存放库文件。 |
  | GMMESDK | SDK接口代码文件。 | 提供API接口。 |
2. 将SDK中的GMMESDK整个文件夹复制到Unity工程的“Assets > Scripts”文件夹中。
  在项目代码中通过引入SDK的命名空间，即可使用SDK内部接口。

#### 集成OpenHarmony Plugins

如果您最终打HarmonyOS包，则需要依赖OpenHarmony Plugins。复制SDK中“Plugins > OpenHarmony”文件夹下对应NativeBridge.ets文件到Unity工程的“**Assets > Plugins > OpenHarmony**”文件夹中。

可以根据所需功能选择性的进行初始化操作。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/d8seeLawT-acTWEiWQlNCw/zh-cn_image_0000002405835705.png?HW-CC-KV=V1&HW-CC-Date=20261205T121333Z&HW-CC-Expire=31536000000&HW-CC-Sign=0C8B7EF7076194EA30DD63A79FA1B8DC1DDACA78A531FC197315269EB3453A62)

当您使用团结引擎完成功能开发并准备打HarmonyOS包时，您还需要进行相关配置才能打包成功，具体请参见[打包](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-export-csharp-native-0000002359547198)。
