---
title: "hdc工具配置"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-binary-optimization-tool-config-0000002343110256
fileName: games-binary-optimization-tool-config-0000002343110256
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏性能分析与提升 > 二进制优化服务 > 准备工作"
updated: "2026-10-26 08:58:58"
---
# hdc工具配置

#### hdc工具配置（Windows）

优化HarmonyOS 5.0及以上系统游戏时，在PC端（Windows系统）安装hdc工具可按如下步骤操作。

1. 获取hdc工具。可以选择以下任意一种方式：
  - 方式一：通过HarmonyOS SDK获取hdc工具。
    HarmonyOS SDK已嵌入
    DevEco Studio
    中，无需额外下载配置。hdc默认安装在如下路径：
    ```
    DevEco Studio/sdk/default/openharmony/toolchains
    ```
  - 方式二：通过Command Line Tools工具中的sdk目录获取相关工具。
    hdc程序默认安装在如下路径：
    ```
    Command Line Tools/sdk/default/openharmony/toolchains
    ```
  hdc支持USB和无线两种连接调试方式。在设备的设置>系统>开发者选项中开启或关闭调试开关 ，无需重启设备即可生效。如果设备未启用“开发者选项”，可参考[开发者选项](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-developer-mode#section530763213432)进行启用。具体调试连接方式及操作步骤请参考[USB连接场景](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hdc#usb连接场景)和[TCP连接场景](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hdc#tcp连接场景)。
2. 添加hdc到系统环境变量。设置方法如下：
  1. 按下Windows键，搜索栏输入“设置”，点击进入设置窗口。
  2. 在搜索栏中搜索“查看高级系统设置”，在环境变量>系统变量>Path>编辑中，将hdc.exe所在目录添加到Path。
  3. 环境变量配置完成后，请重启电脑，即可在命令行窗口执行hdc命令。
