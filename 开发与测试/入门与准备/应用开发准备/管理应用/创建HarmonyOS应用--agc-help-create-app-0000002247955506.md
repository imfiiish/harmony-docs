---
title: "创建HarmonyOS应用"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-create-app-0000002247955506
fileName: agc-help-create-app-0000002247955506
lang: cn
section: "开发与测试 > 入门与准备 > 应用开发准备 > 管理应用"
updated: "2026-10-09 13:44:40"
---
# 创建HarmonyOS应用

APP ID是应用开发与发布的关键要素，是识别应用的唯一标识。如需在华为应用市场发布应用，或者使用HarmonyOS 开发者中心提供的各类服务，首先要在HarmonyOS 开发者中心为您的软件包创建对应的HarmonyOS应用，从而为HarmonyOS应用生成一个唯一的APP ID。

每个软件包需要创建一个HarmonyOS应用。如需将一个软件包分发至多个设备类型，可在配置支持设备时勾选多个设备类型，无需创建多个应用。

#### 前提条件

您已[注册华为开发者账号并实名认证](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/hdc-registration-verification-0000002722787594)。

#### 操作步骤

1. 登录HarmonyOS 开发者中心，进入“开发者管理”页面。
2. 左侧导航栏选择“ID、证书和Profile > APP ID”，进入“APP ID列表”页签。
3. 左上角下拉选择“HarmonyOS”，再点击右上角“创建”。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/UThHx5Q3SuuNTnnilMTk7g/zh-cn_image_0000002722959430.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B000750793B0FD882D90394213BE028F5DEA7BE6227E2539D252A3D5BB4329F)
4. 在打开的“新建APP ID”页面，填写应用基础信息。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/Qhm1slUOQWad3j_sZMrOYg/zh-cn_image_0000002722805210.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=46EDD0257BBC230B341D45B26C702DBA5B5FF99C4B81578E9ADFC18998BD6800)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/W1XVBJQqSJmroT6ev4E55w/zh-cn_image_0000002752485071.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=A264A2A8FD4CC4A8D060B240A413B14423505F6E6FB1A3F3BA75C0F60DE6A2B9)
  | 参数 | 说明 |
  | --- | --- |
  | 应用类型 | 选择“HarmonyOS应用”。 |
  | 应用名称 | 应用在华为应用市场详情页展示的名称。 应用名称中不能含有“黄赌毒”等低俗敏感字样，且不能与其他开发者的在架HarmonyOS NEXT应用/元服务相同。 说明： 应用名称属于知识产权范畴，重名可能导致侵权纠纷，给您带来不必要的法律风险。请选择独特且具有辨识度的名称，既能体现应用的特色，又能避免侵权风险。如提示名称已被占用，请更换新的名称。如果发现有人侵权盗版，可通过[互动中心](https://developer.huawei.com/consumer/cn/message-center/myMessage)提起申诉。 |
  | 应用包名 | 说明： 应用包名必须与您DevEco Studio工程中配置的Bundle name一致。应用包名设置后不支持修改，请谨慎填写。 HarmonyOS应用包名需遵守如下规范： 包名必须唯一，不能与其他应用（包括Android应用）包名相同。必须为以点号（.）分隔的字符串，且至少包含三段，每段中仅允许使用英文字母、数字、下划线（_），如“harmony_11.huawei.com”。首段以英文字母开头，非首段以数字或英文字母开头，每一段以数字或者英文字母结尾，如“harmony99.huawei.11_com”。 不允许多个点号（.）连续出现，如“harmony..huawei.com”。 长度为7~128个字符，且不可包含敏感词，不能将保留字符作为独立段呈现。以保留字符harmony为例，包名不能为harmony.huawei.com、com.harmony.huawei、com.huawei.harmony。保留字符包括如下： ohohosharmonyharmonyosopenharmonysystem [联运游戏](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/joint-operation-game-0000002024369570)包名必须以.huawei/.HUAWEI结尾。 |
  | 应用分类 | 说明： 应用分类设置后不支持修改，请谨慎选择。 选择“应用”或“游戏”。 |
  | 支持设备 | 选择应用可分发的设备类型，勾选后对应设备用户才可下载安装。 应用计划分发至中国大陆地区时：支持选择手机、平板、PC/2in1、智慧屏、手表设备。其中，“手表”指代运动手表和智能手表。若勾选“手表”，应用创建完成后，应用详情和应用信息页面的“支持设备”栏都默认勾选智能手表，您可继续添加或切换成运动手表。在应用提交上架前，您可随时[在应用信息页面修改支持设备](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-app-devicetype-0000002271592112)，支持由单设备改为多设备，或多设备改为单设备。但是应用一旦发布，升级版本只支持增加设备，无法删除已选择的设备。 应用计划分发至中国大陆以外的国家或地区时：当前仅智能手表和运动手表应用支持分发至中国大陆以外的国家或地区，因此请勾选“手表”。应用创建完成后，应用详情和应用信息页面的“支持设备”栏都默认勾选智能手表，您可继续添加或切换成运动手表。在应用提交上架前，您可随时[在应用信息页面修改支持设备](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-app-devicetype-0000002271592112)，支持由单设备改为多设备，或多设备改为单设备。但是应用一旦发布，升级版本只支持增加设备，无法删除已选择的设备。 |
  | 默认语言 | 华为应用市场客户端应用详情页中应用相关描述的默认语言，请您根据实际情况选择。 如果该应用没有提供本地化语言的应用信息，则应用信息将以默认语言显示。 |
  | 应用所属项目 | 为应用选择所属的项目。如需将应用添加到已有项目，点击下拉框进行选择。如需将应用添加到新项目，直接在框中填写新项目名称。 |
5. 点击“确认”，应用APP ID创建成功，进入应用详情页。
  - 您可参考页面向导，继续执行后续操作。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/iltsXUYPQzKTnofinBPrFQ/zh-cn_image_0000002722805294.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=43C78DFF3310B99CB89EE034D6A294BFAA14CD91FE3724DD31AE7634BFBFF78A)
  - 您可以在此查看应用的APP ID等详细信息，或者修改应用的名称、支持设备、默认语言等。
    如果您的应用需要集成的华为开放能力（如华为账号服务）依赖公钥指纹，您还需要在应用调试或上架前[配置公钥指纹](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/agc-help-cert-fingerprint-0000002278002933)。
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/RjHr1U_WRm-60eFIPW--nQ/zh-cn_image_0000002722965216.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=33134A6B48FBE7C73AFFAB472A51A784287EFAD7601E44FA3181621D3C4F6163)
6. 返回APP ID列表，创建的应用会展示在列表中。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/JDIDhXgoSzS3CsI6lJta0w/zh-cn_image_0000002752817331.png?HW-CC-KV=V1&HW-CC-Date=20261205T121323Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0DC6031A1A2FA353161F01A4AB8C4724F0A711AAA1B9F3B69880C67B4A85B67)
