---
title: "打包配置（C#）"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/packaging-configuration-csharp-0000002395350565
fileName: packaging-configuration-csharp-0000002395350565
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 联机对战 > 联机对战附录"
updated: "2026-10-26 08:59:17"
---
# 打包配置（C#）

集成游戏联机对战C# SDK进行代码开发后，如果帧同步过程中使用UDP协议，您需要在游戏引擎导出的Android Studio工程（UDP协议当前仅支持Android平台下arm64-v8a架构）中进行如下配置。

1. 将SDK中“Plugins > Android > libs”路径下的aar包，拷贝到已导出的Android Studio工程xxxxxLibrary/libs中。如已自动添加，可跳过此步骤。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c7/v3/q0nYPE2JRlCZI1Ae8Um9WA/zh-cn_image_0000002361511052.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C716D91E581D3F15C3CF15D7C5AB95668CC9EB8CD37D81A4A313D6D2A212335)
2. 在工程的“xxxxxLibray > build.gradle > dependencies”中，添加如下依赖。如已自动添加，可跳过此步骤。
  ```
  // 添加NetworkKit依赖
  implementation(name: 'cronet-api-90.0.4430.82-h0.CBGCloud.WiseCloudPanshi.NetworkKit.r290', ext:'aar')
  implementation(name: 'cronet-common-90.0.4430.82-h0.CBGCloud.WiseCloudPanshi.NetworkKit.r290', ext:'aar')
  implementation(name: 'cronet-embedded-90.0.4430.82-h0.CBGCloud.WiseCloudPanshi.NetworkKit.r290', ext:'aar')
  ```
3. 在工程的“xxxxxLibray > src > main > jniLibs > arm64-v8a”中，添加libc++_shared.so动态库。
  libc++_shared.so文件可以在NDK的安装目录（例如{NDK_HOME}/sources/cxx-stl/llvm-libc++/libs/arm64-v8a/libc++_shared.so）下查找。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f/v3/XrXyAg1aSGKSHTVDRttr9A/zh-cn_image_0000002361670912.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=F21B3AD21E0EEF85B3E39665D501092351B5E2D84A41E1B44EDEBE7BD7E2B6C1)
4. 在XxxxxPlayerActivity.java中添加如下代码。
  ```
  static {
      System.loadLibrary("network-common");
      System.loadLibrary("network-hwhttp");
      System.loadLibrary("sparkrtc-rtsa");
  }
  ```
