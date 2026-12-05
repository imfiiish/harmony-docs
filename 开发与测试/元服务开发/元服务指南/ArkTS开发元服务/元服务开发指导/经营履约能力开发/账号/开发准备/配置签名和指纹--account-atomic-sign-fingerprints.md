---
title: "配置签名和指纹"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/account-atomic-sign-fingerprints
fileName: account-atomic-sign-fingerprints
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ArkTS开发元服务 > 元服务开发指导 > 经营履约能力开发 > 账号 > 开发准备"
updated: "2026-11-27 07:15:14"
---
# 配置签名和指纹

请先参考“ **[元服务开发准备](https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/atomic-dev-preparation)** ”章节，完成以下操作步骤：

1. 创建元服务、使用DevEco Studio创建元服务工程（如已完成，请跳过此步骤）。
2. 配置签名信息。针对开发调试场景，从DevEco Studio 26.0.0 Beta2版本开始，新增了更高效的自动签名方案，开发者可以选择以下其中一种方式进行调试阶段的应用签名。
  - [自动签名](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-signing-auto)：
    元服务运行的HarmonyOS系统版本低于HarmonyOS 6.0.0(20)时，仅未成年人模式接口支持自动签名。
    元服务运行的HarmonyOS系统版本为HarmonyOS 6.0.0(20)及以上时，所有接口均支持使用自动签名方式进行配置。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/v-CfIyd8QpuKxevZXWxl8g/zh-cn_image_0000002797058342.png?HW-CC-KV=V1&HW-CC-Date=20261205T121329Z&HW-CC-Expire=31536000000&HW-CC-Sign=D4CB7526CB60D52110E4A709382C47B5F51510752F571B334AD0A52A38ED10E9)
  - [手动签名](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-signing-manual)：
    所有接口均支持使用手动签名方式配置签名。
3. 添加公钥指纹。
  **发布阶段**，请参考[发布应用](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-publish-app)，重新配置用于元服务发布的签名信息、添加公钥指纹（必选）。
  - 检查是否需要配置公钥指纹：元服务仅接入未成年人模式或compatibleSdkVersion>=20不需要配置公钥指纹，其他场景均需配置。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/mv_S8z1QTXe-04Ucz9v2RQ/zh-cn_image_0000002796898404.png?HW-CC-KV=V1&HW-CC-Date=20261205T121329Z&HW-CC-Expire=31536000000&HW-CC-Sign=4847957EC9C8B80208E54977CFAD637BAB0CAF3508A6F302D52FCFD25854E2BB)
  - 检查公钥指纹是否配置成功：请在[开发与服务](https://developer.huawei.com/consumer/cn/service/josp/agc/index.html#/myProject)中选择对应的项目和元服务，检查是否已成功配置该元服务的公钥指纹。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/dyHLUms0SoeqRRmk17yrmQ/zh-cn_image_0000002825418363.png?HW-CC-KV=V1&HW-CC-Date=20261205T121329Z&HW-CC-Expire=31536000000&HW-CC-Sign=721F6B58B0046D0ED18378ABEEEE10ED91522F51422925E092018920F77A6393)
  - 公钥指纹最迟会在25小时后生效。
    **（可选）** 配置公钥指纹10分钟后，您可通过修改元服务工程 > app.json5中的versionCode触发公钥指纹生效。
    **图1** 修改前
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/zDCWeMLGQACbjEYiYKec0A/zh-cn_image_0000002825418361.png?HW-CC-KV=V1&HW-CC-Date=20261205T121329Z&HW-CC-Expire=31536000000&HW-CC-Sign=6D1FA872091E9E957942A27F31127264C2BD1BDF978B35DFE393493E45F75ABD)
    **图2** 修改后
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/DARTftpbSm6Qhas57hgM3g/zh-cn_image_0000002825338339.png?HW-CC-KV=V1&HW-CC-Date=20261205T121329Z&HW-CC-Expire=31536000000&HW-CC-Sign=D3B50873F99B154132CAF786D3033AA1CFA0AA9D77790F003FAFFC02D3850C93)
