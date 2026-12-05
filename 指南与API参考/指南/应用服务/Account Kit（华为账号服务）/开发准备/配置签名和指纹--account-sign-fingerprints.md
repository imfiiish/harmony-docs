---
title: "配置签名和指纹"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/account-sign-fingerprints
fileName: account-sign-fingerprints
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Account Kit（华为账号服务） > 开发准备"
updated: "2026-11-30 07:07:21"
---
# 配置签名和指纹

请参考“[应用开发准备](https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/application-dev-overview)”章节，完成以下操作步骤：

1. 创建项目和工程（如已完成，请跳过此步骤）。
2. 配置签名信息。针对开发调试场景，从DevEco Studio 26.0.0 Beta2版本开始，新增了更高效的自动签名方案，开发者可以选择以下其中一种方式进行调试阶段的应用签名。
  - [自动签名](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-signing-auto)：
    应用运行的HarmonyOS系统版本低于HarmonyOS 6.0.0(20)时，仅未成年人模式接口支持自动签名。
    应用运行的HarmonyOS系统版本为HarmonyOS 6.0.0(20)及以上时，所有接口均支持使用自动签名方式进行配置。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/Y2_t2mcfQAm0YPWEnVnIFA/zh-cn_image_0000002798152484.png?HW-CC-KV=V1&HW-CC-Date=20261205T121205Z&HW-CC-Expire=31536000000&HW-CC-Sign=979622B8D606B8BEA020493C998B0C5A32A68D7097D1E2C8E8158D1BCA7D2A32)
  - [手动签名](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-signing-manual)：
    所有接口均支持使用手动签名方式配置签名。
3. 添加公钥指纹。
  **发布阶段**，请参考[发布应用](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-publish-app)，重新配置用于应用发布的签名信息、添加公钥指纹（必选）。
  - 检查是否需要配置公钥指纹：应用仅接入未成年人模式或compatibleSdkVersion>=20不需要配置公钥指纹，其他场景均需配置。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/IsNWTvePSauPEH-3yOCWlg/zh-cn_image_0000002797992554.png?HW-CC-KV=V1&HW-CC-Date=20261205T121205Z&HW-CC-Expire=31536000000&HW-CC-Sign=320727C10D016B21F85D854DBA3AA7C4DE09789B7895863DDDC492C77CA3B75D)
  - 检查公钥指纹是否配置成功：请在HarmonyOS 开发者中心的[应用管理](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/app)中，选择对应的应用，检查是否已成功配置该应用的公钥指纹。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/KQg9h2H7RpiccPCir-_PPw/zh-cn_image_0000002826632421.png?HW-CC-KV=V1&HW-CC-Date=20261205T121205Z&HW-CC-Expire=31536000000&HW-CC-Sign=6DD5783EEC497B5B59D27ADFD2CA20883A9D75A2412AA640420E2BDECBBC0F99)
  - 公钥指纹最迟会在25小时后生效。
    **（可选）** 配置公钥指纹10分钟后，您可通过修改应用工程中app.json5配置文件的versionCode触发公钥指纹生效。
    **图1** 修改前
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/Uc1KzwPlTjSAGbOnfzAPpg/zh-cn_image_0000002797992552.png?HW-CC-KV=V1&HW-CC-Date=20261205T121205Z&HW-CC-Expire=31536000000&HW-CC-Sign=D4EE0FF4062F822E719E8FF87D95B328A3FC07A3956281CB55EEBC4B3FA28DD1)
    **图2** 修改后
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b/v3/1ESZwQhTTfGiqno-MYZjRQ/zh-cn_image_0000002826632419.png?HW-CC-KV=V1&HW-CC-Date=20261205T121205Z&HW-CC-Expire=31536000000&HW-CC-Sign=FFC40406562C2A9F86D6C980140AC823BA974AE5E58CBBBC141BC88FC84852F1)
