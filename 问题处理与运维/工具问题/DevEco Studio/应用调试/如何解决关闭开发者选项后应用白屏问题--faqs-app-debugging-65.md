---
title: "如何解决关闭开发者选项后应用白屏问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-tools-faq/faqs-app-debugging-65
fileName: faqs-app-debugging-65
lang: cn
section: "问题处理与运维 > 工具问题 > DevEco Studio > 应用调试"
updated: "2026-10-27 03:15:01"
---
# 如何解决关闭开发者选项后应用白屏问题

#### 问题现象

手机升级系统后，原先安装在手机上的应用白屏/卡在启动页。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/u7DjzZjWQ0etO3v3ffjqFQ/zh-cn_image_0000002658928627.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=12695D49DFFBAEA9FC8CADB8D1F4DD0C04B88A05490000EAE320A70CC4E27022) ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/39/v3/jlZMrx4OSL6d90lt234Jag/zh-cn_image_0000002628409406.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=856D3FA640A172D34C48E00A9EF556CD26EDA4696DC33EBC9645ACA17FAC9C0E)

#### 背景知识

[开发者选项](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-developer-mode)：HarmonyOS系统上的“设置”包含开发者选项的界面，用于辅助HarmonyOS应用程序开发、测试及优化，面向开发人员提供商业发行版之外的功能（如API能力），提供更多的调试选项及能力；开发者可在该界面中通过配置选项来分析和调试应用。

#### 解决方案

- 方案一：开启开发者选项。
  定位问题时抓取日志，开启[开发者选项](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-developer-mode)后，应用正常打开，问题修复。原因是Debug证书编译打包的应用，仅适用于调试应用，需要真机开启开发者选项。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/H26__pZ_TIWrLGTHSSpN0A/zh-cn_image_0000002658808675.png?HW-CC-KV=V1&HW-CC-Date=20261205T121404Z&HW-CC-Expire=31536000000&HW-CC-Sign=CFD43444C42B5ABA618750AB7341B73D5E7468F96E231A4B0E65159C7E3F8909)
- 方案二：邀请测试。
  问题定位期间，推荐开发者使用[邀请测试](https://developer.huawei.com/consumer/cn/doc/app/agc-help-invite-test-0000002270829393)来测试应用效果，邀请测试需要上传Release模式编译的APP包。

#### 常见FAQ

Q：升级到最新版本之后，使用有异常，比如：左右滑动屏幕时，屏幕上会出现闪烁的黑线。

A：可能存在缓存问题，建议尝试重启手机。

#### 总结

1. 样机升级系统后，建议先开启开发者选项。
2. DevEco Studio识别不了样机，先检查开发者选项，再排查HDC。
