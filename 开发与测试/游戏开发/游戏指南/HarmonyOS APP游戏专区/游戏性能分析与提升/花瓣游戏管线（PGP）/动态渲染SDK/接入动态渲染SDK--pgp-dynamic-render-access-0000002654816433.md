---
title: "接入动态渲染SDK"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/pgp-dynamic-render-access-0000002654816433
fileName: pgp-dynamic-render-access-0000002654816433
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏性能分析与提升 > 花瓣游戏管线（PGP） > 动态渲染SDK"
updated: "2026-10-26 08:58:56"
---
# 接入动态渲染SDK

请按照不同版本的游戏引擎接入动态渲染SDK。

#### 4.26(含)至5.0(不含)游戏引擎的接入指导

#### 前提条件

- 已安装4.26(含)至5.0(不含)版本的游戏引擎，且游戏引擎已适配OpenHarmony平台（arm64-v8a）。
- 已下载动态渲染dynamicrender-ue4。

#### 第一步：导入插件

将完整**dynamicrender**文件夹复制到如下任一位置**（游戏引擎或游戏工程）**：

- 游戏引擎：Engine/Plugins/dynamicrender-ue4-16.3.1.300
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/viRKL8hmRpKcSS_vz6xe2w/zh-cn_image_0000002722861925.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C57966D626C761F5B321457C697F6F6FC59C00205E16300A1DE52CDDCA098FA)
- 游戏工程：YourProject/Plugins/dynamicrender-ue4-16.3.1.300
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/j8Yfq4m_S3iSEu_SptaSMg/zh-cn_image_0000002722981867.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE2E8B6E98BC5D44C879743633D5A26DFAAC4C8324377F00950D0820D3D8751E)

#### 第二步：启用插件

- 方式一
  打开Editor，选择“Plugins > DynamicRender”，勾选Dynamic Render，启用插件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/uwgWBZFcTxiDuwBY59lhAA/zh-cn_image_0000002721282567.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=DEA5872A7F56F5A3192651ADCCAA3FFAFA9BC160F5E5206F36FBC20F8E8E3097)
- 方式二
  在项目根目录的
  .uproject
  文件中添加插件依赖，启用插件。示例如下：
  ```
  "Plugins": [
  {
    "Name": "DynamicRender",
    "Enabled": true
  }
  ]
  ```

#### 插件配置项说明

DynamicRender插件的配置文件路径在YourProject/config/DefaultDynamicRender.ini路径下。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/IYDB39ioTbmSonXBBE6bxQ/zh-cn_image_0000002691603812.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE130EA516BC8CB8F2F72F0A558A8146CABBE612357865EB5631D07F74109C1F)

| 配置项 | 默认值 | CVar | ini | 说明 |
| --- | --- | --- | --- | --- |
| Enable Dynamic Render | true | r.DynamicRender.Enable | bEnableDynamicRende | 动态渲染总开关。 |
| Detection Interval (Frames) | 6 | r.DynamicRender.FramesToSkip | FramesToSkip | 检测间隔。 默认每6帧检测一次。 |
| Idle | false | r.DynamicRender.System.Idle.Enable | bEnableIdleHeuristic | 挂机检测。 当系统判断当前处于挂机状态降低分辨率和帧率。 需注意当前挂机暂未开放。 |
| Device Motion | true | r.DynamicRender.System.DeviceMotion.Enable | bEnableCameraMotionHeuristic | 设备颠簸检测。 当系统判断当前处于运动中并且在口袋里时降低分辨率和帧率。 |
| Camera Motion | true | r.DynamicRender.System.CameraMotion.Enable | bEnableDeviceMotionHeuristic | 相机运动检测。 当系统判断玩家视角处于快速转动时降低分辨率。 |
| Face Down | true | r.DynamicRender.System.FaceDown.Enable | bEnableFaceDownHeuristic | 倒扣检测。 当系统判断当前处于倒扣状态时，降低分辨率和帧率。 |

#### 5.x游戏引擎的接入指导

#### 前提条件

- 已安装5.x版本的游戏引擎，且游戏引擎已适配OpenHarmony平台（arm64-v8a）。
- 已下载动态渲染dynamicrender-ue5。
- 触摸和键盘遮挡启发式需要使用Vulkan后端，否则不生效。

#### 第一步：导入插件

将完整**dynamicrender**文件夹复制到如下任一位置**（游戏引擎或游戏工程）****：**

- 游戏引擎：Engine/Plugins/dynamicrender-ue5-16.3.1.300
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/OP-lhPcURDaUdET078ZGYg/zh-cn_image_0000002693747046.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=238F22F0BB1F28576EEE85CB78CA35E0769308E2830E31E46FF9FFD7176853C6)

- 游戏工程：YourProject/Plugins/dynamicrender-ue5-16.3.1.300
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/K8bnksdFTSOZxUfcQK8FuA/zh-cn_image_0000002723386519.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=0926564CAF6251D8B20CB53C1673081FEE80D19445D6EE37C53F66B8012FF5F0)

#### 第二步：启用插件

- 方式一
  打开Editor，选择“Plugins > DynamicRender”，勾选Dynamic Render，启用插件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d8/v3/XqbeuKiRSW2-GazIRIUFtA/zh-cn_image_0000002693587162.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=B485F8195C7C0D4BD442EB03932EE4B6B27A24B5FB5CB4D370F4124A0D38ACB4)
- 方式二
  在项目根目录的
  .uproject
  文件中添加插件依赖，启用插件。示例如下：
  ```
  "Plugins": [
  {
    "Name": "DynamicRender",
    "Enabled": true
  }
  ]
  ```

#### 插件配置项说明

DynamicRender插件的配置文件路径在YourProject/config/DefaultDynamicRender.ini路径下。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/3ehX9NotRDeKGDGMLpZcJg/zh-cn_image_0000002723266595.png?HW-CC-KV=V1&HW-CC-Date=20261205T121336Z&HW-CC-Expire=31536000000&HW-CC-Sign=DD1E7539021BEADA393BB4B413225DF91D731697748774233946E3F1BC98011F)

| 配置项 | 默认值 | CVar | ini | 说明 |
| --- | --- | --- | --- | --- |
| Enable Dynamic Render | true | r.DynamicRender.Enable | bEnableDynamicRende | 动态渲染总开关。 |
| Detection Interval (Frames) | 6 | r.DynamicRender.FramesToSkip | FramesToSkip | 检测间隔。 默认每6帧检测一次。 |
| Idle | false | r.DynamicRender.System.Idle.Enable | bEnableIdleHeuristic | 挂机检测。 当系统判断当前处于挂机状态降低分辨率和帧率。 需注意当前挂机暂未开放。 |
| Face Down | true | r.DynamicRender.System.FaceDown.Enable | bEnableFaceDownHeuristic | 倒扣检测。 当系统判断当前处于倒扣状态时，降低分辨率和帧率。 |
| Device Motion | true | r.DynamicRender.System.DeviceMotion.Enable | bEnableDeviceMotionHeuristic | 设备颠簸检测。 当系统判断当前处于运动中并且在口袋里时降低分辨率和帧率。 |
| Camera Motion | true | r.DynamicRender.System.CameraMotion.Enable | bEnableCameraMotionHeuristic | 相机运动检测。 当系统判断玩家视角处于快速转动时降低分辨率。 |
| Touch VRS | true | r.DynamicRender.TouchVRS.Enable | bEnableTouchVRSHeuristic | 触控遮挡检测。 当系统判断玩家手指触摸屏幕是降低触控处分辨率 |
| Keyboard VRS | true | r.DynamicRender.KeyboardVRS.Enable | bEnableKeyboardVRSHeuristic | 虚拟键盘检测。 当系统判断弹出虚拟键盘时降低遮挡部分的分辨率 |
