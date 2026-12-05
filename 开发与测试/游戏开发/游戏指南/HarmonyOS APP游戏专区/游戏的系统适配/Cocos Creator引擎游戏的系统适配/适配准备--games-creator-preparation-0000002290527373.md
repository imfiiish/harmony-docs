---
title: "适配准备"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-creator-preparation-0000002290527373
fileName: games-creator-preparation-0000002290527373
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 游戏的系统适配 > Cocos Creator引擎游戏的系统适配"
updated: "2026-11-05 04:06:11"
---
# 适配准备

#### 工具准备

#### 升级Cocos Creator

- Cocos Creator 2.X请升级到Cocos Creator 2.4.15及以上。若需定制引擎，请参见2.X引擎定制工作流程。
- Cocos Creator 3.X请升级到Cocos Creator 3.8.7及以上。若需定制引擎，请参见3.X引擎定制工作流程。

#### 安装DevEco Studio

1. 请前往下载中心，登录华为账号后下载最新版本的DevEco Studio（Release）工具，并根据下载中心页面工具完整性指导进行完整性校验。
2. 诊断开发环境。
  您可以在欢迎页面单击Diagnose进行诊断。如果您已经打开了工程开发界面，也可以在菜单栏单击“Help > Diagnostic Tools > Diagnose Development Environment”进行诊断。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/QAGNI4xQSNC6_-vdwnSuQQ/zh-cn_image_0000002635185112.png?HW-CC-KV=V1&HW-CC-Date=20261205T121332Z&HW-CC-Expire=31536000000&HW-CC-Sign=06D2752F8EB080130F508F53F1BB91A4269039D524BEF310EBFDCFA8F33C44D9)

#### 知识准备

#### 学习ArkTS语言

ArkTS是游戏开发的官方高级语言，其中ArkUI（方舟UI框架）更为游戏UI开发提供了完整的基础设施，包括简洁的UI语法、丰富的UI功能。ArkTS语言更多介绍请参见[学习ArkTS语言](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/learning-arkts)。

#### 了解Stage模型

了解Stage模型可以帮助开发者更好地理解应用程序的架构和设计，有助于开发者对不同阶段的应用程序包形态有更加清晰的认知，提升HarmonyOS 5.0及以上系统的开发效率和性能。Stage模型更多介绍请参见[Stage模型开发指导](https://developer.huawei.com/consumer/cn/doc/application-models)。

#### HarmonyOS 开发者中心准备

#### 注册开发者账号

若您还没有实名认证的华为开发者账号，请注册开发者账号并完成实名认证，详细操作请参见[注册认证](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/hdc-registration-0000002723008096)。

#### 创建项目及在项目上添加游戏

前往HarmonyOS 开发者中心创建游戏类应用，具体操作请参见[创建HarmonyOS应用](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-create-app-0000002247955506)。其中：

- “应用类型”：选择“HarmonyOS应用”。
- “应用分类”：选择“游戏”。

正式上架的游戏包名建议不要包含test、dev等信息。

#### 获取游戏包名

1. 登录HarmonyOS 开发者中心，点击“应用管理”，左上角筛选游戏。
2. 左侧导航栏选择“基础信息”后，在右侧点击“基本信息”，查看应用包名。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/j-oPNzUyS0O03STWZMyW6A/zh-cn_image_0000002754433762.png?HW-CC-KV=V1&HW-CC-Date=20261205T121332Z&HW-CC-Expire=31536000000&HW-CC-Sign=110DA54A466DCC9BA7688DC22FDA424E5F6D7004DA72572D49F9124AA62ECB1B)
