---
title: "使用了新API打包的APP包如何兼容安装在老系统和其他不兼容该API的设备"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/project-management-faq-0003
fileName: project-management-faq-0003
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 工程管理 > 常见问题"
updated: "2026-11-11 06:52:22"
---
# 使用了新API打包的APP包如何兼容安装在老系统和其他不兼容该API的设备

**Q：应用使用了新的API（如6.0.0(20)的hdsEffect），根据"一次开发，多端部署"规范，将手机/平板/电脑/手表打包进同一个APP内供上架审核时遇到以下问题：**

1. 在同一个APP包中只能有一个targetSdkVersion和compatibleSdkVersion，直接修改compatibleSdkVersion为17/18/19版本会导致应用闪退。
2. 若手表等设备不支持该API，则应用分发到手表后也会导致无法使用。

A

：此问题相关知识：

1. 影响应用兼容性的关键信息：
  compileSdkVersion：编译应用的SDK版本。
  targetSdkVersion：应用运行的目标SDK版本。
  compatibleSdkVersion：应用运行的最低SDK版本。
  在应用的工程配置中，三个SDK版本属性之间的大小关系为：compatibleDBleSdkVersion值≤targetSdkVersion值≤compileSdkVersion值，如果配置不符合这个规则，会有报错提示。
2. 应用和设备系统兼容性原则说明：
  - 基于老版本HarmonyOS SDK开发的应用，在上架华为应用市场后，默认可分发到新版本的HarmonyOS设备，并正常运行。
    例外情况：API在不断演进迭代过程中，因体验优化或安全等因素，可能会发生行为变更，并对已上架应用产生影响，针对这部分变更会专门在版本说明中详细阐述，请开发者在升级API版本时候，关注版本说明。
  - 针对基于新版本HarmonyOS SDK开发的应用，使用了新版本API，开发者对这些新版本API进行兼容性判断保护后，应用在老HarmonyOS设备上使用新API部分功能降级，并运行正常。

1. 什么是SystemCapability（SysCap）：SysCap，全称SystemCapability，即系统能力，指操作系统中每一个相对独立的特性，如蓝牙，WIFI，NFC，摄像头等，都是系统能力之一。HarmonyOS定义了API接口canIUse判断SysCap是否可调用，帮助开发者来判断该设备是否支持某个特定的SysCap。

解决方案：

1. 配置build-profile.json5设置应用开发过程使用的SDK版本：假如应用使用并适配了API版本6.0.0(20)，同时希望应用能够运行5.0.5(17)，那么可以在应用工程的build-profile.json5文件中设置"targetSdkVersion": "6.0.0(20)"，"compatibleSdkVersion": "5.0.5(17)"。
2. 通过distributionOSApiVersion和sdkApiVersion接口消除：假如某个新特性的API是在SDK版本6.0.0(20)提供，为了让应用兼容在基于API版本5.0.5(17)的老设备正常运行，开发者可以使用如下兼容性判断。
  - 针对HarmonyOS设备独有特性接口，即接口标记为since M.F.S(N)（文档中标记"起始版本：M.F.S(N)"，SDK物理包中hms路径下所包含的接口），使用distributionOSApiVersion接口进行兼容性判断保护。例如判断"deviceInfo.distributionOSApiVersion >= 60000"时，调用6.0.0(20)的API新接口，否则使用降级方案，其中"60000"是由新接口的since字段"M*10000+F*100+S"转换而来，即60000=6*10000+0*100+0。
  - 针对OpenHarmony底座接口，即接口标记为since N（文档中标记"起始版本：N"，SDK物理包中openharmony路径下所包含的接口），使用sdkApiVersion接口进行兼容性判断保护。例如判断"deviceInfo.sdkApiVersion >= 20"时，调用6.0.0(20)的API新接口，否则使用降级方案。

1. 使用canIUse判断SysCap是否可调用：HarmonyOS定义了API接口canIUse帮助开发者来判断该设备是否支持某个特定的SysCap。

- 查询hdsEffect接口的API文档，查出其系统能力为"SystemCapability.UIDesign.HDSComponent.Core"；
- 通过判断"canIUse('SystemCapability.UIDesign.HDSComponent.Core')"检查该设备是否可以使用hdsEffect接口。
