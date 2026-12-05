---
title: "上架前体检"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-app-analyzer-before-appgallery
fileName: ide-app-analyzer-before-appgallery
lang: cn
section: "工具 > 开发工具 > DevEco Studio（Windows/macOS版） > 编写与调试应用 > 开发自测试 > 应用与元服务体检"
updated: "2026-11-28 01:33:51"
---
# 上架前体检

从DevEco Studio 6.0.0 Beta1版本开始，AppAnalyzer新增上架前体检，针对上架阻塞问题进行快速检测，提前发现可能影响上架的问题，检测完成之后可以选择上传检测结果，用于应用市场上架参考，提升上架效率。

#### 前置操作

1. 通过以下任意一种方式，打开AppAnalyzer。
  - 点击菜单栏Tools > AppAnalyzer，打开AppAnalyzer页面。
  - 在编辑窗口右侧的工具栏，点击AppAnalyzer或![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/WJSGmMfATeuZ4TyUuirG4Q/zh-cn_image_0000002821822907.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E04E839A90DC26EDFCF3071FF8120117D3C357A523F4219A46C578A4D119A7D)，打开AppAnalyzer页面。
2. 确保DevEco Studio与真机设备已连接，并对应用进行签名。
3. 如果使用DevEco Studio 6.0.1版本，未配置Python环境时，请根据界面提示，下载Python及三方库。或者点击AppAnalyzer底部Python 配置按钮进行配置。

#### 进行体检

#### DevEco Studio 6.0.1 Beta1及以上版本

1. 在AppAnalyzer页面，选择上架前体检，点击预置的体检卡片，在弹框中选择待上架的产物和调试签名。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/vQgcqPy8So6v2g11PW3ZsA/zh-cn_image_0000002821742901.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=E223B73E10FE5621BA63D987485C8BA6992C6CD20FF56BBCEE3A872D71B2DAA6)
2. 该体检模式无法自定义测试方式和体检规则，默认勾选所有规则，这些规则是规则体检的子集。单击底部的开始体检按钮，等待AppAnalyzer完成构建、签名、安装等操作。
3. 安装完成后，根据提示登录账号，开始进行测试。在测试过程中，请保持连接的设备为解锁亮屏状态。
4. 测试完成后，查看测试报告如下。
  - 如果测试分数是100分，可点击右上角Sync To AG按钮，确认弹框内容后点击OK，上传本次的检测报告，用于应用市场上架参考。上传报告后，无法再次上传报告。
    如需上传报告，请在体检结束后上传，[历史报告](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-app-analyzer-history-reports)中无法上传报告。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/EY6ISVbXQGO_6SKYk1ffsw/zh-cn_image_0000002793022962.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=F7EF2CB679D69CCCA6A607CB1BCD807194A4934E697E9449206B7014D04A5BBC)
  - 如果测试分数不是100分，无法上传报告，可根据详情报告中的信息，对问题进行分析优化，详情报告的具体内容可参考规则体检。
  从DevEco Studio 6.0.2 Beta1版本开始，如果在体检中遇到问题，可点击报告右上角的**User Feedback**向我们反馈。
  从DevEco Studio 6.1.0 Release版本开始，支持导出报告，以实现报告的共享，具体可查看[导出报告](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-app-analyzer-history-reports#section78017171818)。

#### DevEco Studio 6.0.1 Beta1以下版本

1. 在AppAnalyzer页面，选择上架前体检，弹出上架前检测配置的弹框，选择待上架的产物和调试签名。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/s_Tw2NCjSdeFJrF0YF4ckA/zh-cn_image_0000002792863000.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=8B89612D88BD795353E3F2FFBA12140BDC2C926E8C23DD6434A243C9534A213B)
2. 该体检模式无法自定义测试方式、模块和体检规则，默认勾选所有规则，这些规则是规则体检的子集。单击底部的开始按钮，等待AppAnalyzer完成构建、签名、安装等操作。
3. 安装完成后，根据提示登录账号，开始进行测试。在测试过程中，请保持连接的设备为解锁亮屏状态。
4. 测试完成后点击结束按钮停止测试任务，等待数据解析完成后，查看测试结果如下。
  - 如果测试分数是100分，可点击右上角报告同步按钮，确认弹框内容后点击OK，上传本次的检测报告，用于应用市场上架参考。上传报告后，无法再次上传报告。
    如需上传报告，请在体检结束后上传，[历史报告](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/ide-app-analyzer-history-reports)中无法上传报告。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/LArOzZ0WTJuy0FeXyEcF1A/zh-cn_image_0000002792862996.png?HW-CC-KV=V1&HW-CC-Date=20261205T121128Z&HW-CC-Expire=31536000000&HW-CC-Sign=3CBCC9F1216E006870CC72E4933CCFACDCD553E4F2528DFD6F90BBD0A6A7A329)
  - 如果测试分数不是100分，无法上传报告，可根据详情报告中的信息，对问题进行分析优化，详情报告的具体内容可参考规则体检。
