---
title: "使用方舟异常信息增强检测"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-stability-ark-exception-detection
fileName: bpta-stability-ark-exception-detection
lang: cn
section: "最佳实践 > 应用质量 > 稳定性 > 稳定性检测 > 开发态稳定性检测 > 方舟类问题检测"
updated: "2026-11-30 08:03:54"
---
# 使用方舟异常信息增强检测

#### 概述

在进行ArkTS项目开发中可能存在需要加载native模块的场景，开启方舟native模块加载异常信息增强功能后，可以丰富ArkTS项目中因加载native模块导致的报错信息，以便更准确地进行native问题定位。

#### 启用方舟native模块加载异常信息增强

可以通过以下两种方式启用方舟native模块加载异常信息增强：

- 方式一
  点击**Run > Edit Configurations >** **Diagnostics**，勾选**Enhanced Error Info**。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/MKKBHxvYSyW3dGu_oQFJWg/zh-cn_image_0000002404125161.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=4159D75B95B70CC6A9D9C74AB86296CB9F19FB62D619D99BCF5B51D1FD9290D0)

- 方式二
  通过命令行开启。
  ```
  aa start {abilityName} {bundleName} -E
  ```

#### 启用方舟native模块加载异常信息增强后报错信息显示

1. 运行或调试当前应用。
2. 当程序出现因native模块加载导致的报错信息时，会显示更详细准确的错误信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/7BMfHPQKT4yEzXxrxr-hLw/zh-cn_image_0000002370405608.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=1B1F883BE65A8EACAA1C1AE7DA4F440A7BAE54E3D37240FB0B8296EC1C1F3D52)
