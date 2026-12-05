---
title: "集成SDK"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-integratingsdk-csharp-0000002395350421
fileName: gameobe-integratingsdk-csharp-0000002395350421
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > C# SDK使用指导"
updated: "2026-10-26 08:59:10"
---
# 集成SDK

为了方便Unity开发者接入联机对战服务相关API，我们提供了C# SDK，支持实现匹配组局、消息同步、掉线重连、录像回放等功能。

如果帧同步过程中使用UDP协议，您需要在Unity导出的Android Studio工程（UDP协议当前仅支持Android平台）中进行相关[打包配置](https://developer.huawei.com/consumer/cn/doc/doccenter-games/packaging-configuration-csharp-0000002395350565)。

#### 开发环境

- Unity引擎：推荐2020/2021版本。
- .Net Framework框架：4.5及以上版本。
- .Net Standard：2.1及以上版本。

#### 集成步骤

以Unity游戏开发引擎为例：

1. 下载联机对战SDK压缩包，建议单独创建目录用于存放SDK脚本。
2. 打开您的Unity工程，将SDK压缩包解压到项目的Assets目录下。
3. 删除压缩包中非对应系统版本的依赖库目录（如当前使用的是Windows_x64系统，则需要删除Android、iOS等其他系统的依赖库目录），同时基于所需开发平台保留对应平台的.dll文件（如下），即可完成SDK导入。
  - 基于WebGL开发，则只保留usdk-webGL-release.dll文件。
  - 基于HarmonyOS 5.0及以上系统的开发，则只保留usdk-OHOS-release.dll文件。
  - 基于iOS开发，则只保留usdk-iOS-release.dll文件。
  - 基于Android、Windows、macOS开发，则只保留usdk-release.dll文件。
    如果帧同步过程中不使用[UDP协议](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gameobe-introduction-0000002361670416#ZH-CN_TOPIC_0000002361670416__p152691445434)，你还可以将对应平台文件夹中的rtsacontrol.dll和RtsaDllExport.dll（Android是libRtsaDllExport.so和librtsaControl.so）文件删除，以保持包体最小。
