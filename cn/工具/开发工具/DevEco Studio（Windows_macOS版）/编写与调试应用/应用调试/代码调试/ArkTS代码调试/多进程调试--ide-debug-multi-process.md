---
title: "多进程调试"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-debug-multi-process
fileName: ide-debug-multi-process
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 应用调试 > 代码调试 > ArkTS代码调试"
updated: "2026-11-28 01:34:24"
---
# 多进程调试

部分设备上，UIAbility支持以独立进程的方式运行并调试，详细请参考[动态指定进程](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/isolation-process-development-guideline#动态指定进程)，可按照以下步骤对UIAbility进行调试。

#### 编译构建配置

1. 新建一个Ability，该Ability继承AbilityStage，作为独立进程的入口。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/ZgifYlTGR8GUaEnmsKCgJA/zh-cn_image_0000002821742625.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=391BB190B809F430B4467F1908FA4F6E9B59F58D181985BE02609D40A5535787)
2. 右键ets目录，新建其它需要作为独立进程启动的UIAbility。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/JrC8aYH0QdSEyzTjeM6F4g/zh-cn_image_0000002792862712.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=8BD832E55EEE2B674E9B8F3A506429392CD78E3CC3707CCB34D461D2DDA1AC81)
3. 修改module.json5配置文件，增加独立进程入口及isolationProcess配置项。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/xE3FL7E3SCeqMPeQ8n3PKA/zh-cn_image_0000002793022676.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=29B1FA64BA2928F423BB968A265600FB3EF03509C223524A15583AAB158CE510)

#### 调试

1. 编写跳转UIAbility的代码。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/db/v3/xyJkINqRRviS2PX44wWdFA/zh-cn_image_0000002821742619.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=8F82C9A61959F6E2F6E2FFA1CB345F7F76A77CA13604BDB4EC7A8DC4FDB0B61F)
2. 在跳转的UIAbility中或独立进程入口处设置断点，启动调试。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/wVMDcj3mR6azzRD4zqbJnw/zh-cn_image_0000002793022682.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=8622DF9C8D7E47F2FA5A5269A8558B53C9D74C86B9833B60FFA32437CEEF570D)
  跳转到以独立进程启动的UIAbility时将会新启动一个调试会话窗口。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0a/v3/fN9SpAEuQ--227LHwUjKkQ/zh-cn_image_0000002821822615.png?HW-CC-KV=V1&HW-CC-Date=20261205T121127Z&HW-CC-Expire=31536000000&HW-CC-Sign=6D364376F2E108F40FA241692883C4F429BE37ACBBFB5174EB86F1B47DFCDB71)
