---
title: "配置本地化基础信息（游戏名称、游戏图标）"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-release-minigame-name-0000002458282217
fileName: agc-help-release-minigame-name-0000002458282217
lang: cn
section: "上架分发与运营 > 上架 > 发布应用 > 发布小游戏"
updated: "2026-10-09 13:45:30"
---
# 配置本地化基础信息（游戏名称、游戏图标）

请选择小游戏支持的语言，并依次为不同语言配置对应的本地化信息。若不配置，则其他语言的国家或地区只展示默认语言的本地化信息。

例如，小游戏设置“简体中文”为默认语言，且仅配置“简体中文”的本地化信息，则小游戏在发布的国家或地区都展示“简体中文”的本地化信息。若还配置“英式英语”的本地化信息，那么默认语言设置为“英式英语”的用户设备展示“英式英语”的本地化信息，在支持“英式英语”语言但不支持“简体中文”语言的国家或地区，用户设备展示“英式英语”的本地化信息。

#### 前提条件

已按照[元服务信息审核规范](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/50129)和[素材规范](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-app-visual-asset-spec-0000002277607976#section20566531191713)，按照不同设备类型，提前准备支持语言的小游戏图标。

#### 操作步骤

登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console)，进入应用管理页面，点击左上角选择待上架的小游戏。左侧导航栏选择“元服务上架 > 应用信息”，右侧页面进入“可本地化基础信息”区域，根据提示填写信息。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/su27sHs7Q_OR29UgbYlE-A/zh-cn_image_0000002748609795.png?HW-CC-KV=V1&HW-CC-Date=20261205T121349Z&HW-CC-Expire=31536000000&HW-CC-Sign=0D8DB143F95526ED95CF2D96EB9A6F4DB219E3BA5441E0E411F120BE06AB6CEA)

| 配置项 | 说明 |
| --- | --- |
| 语言 | 默认为创建小游戏时选择的语言，该语言用于华为应用市场客户端上展示游戏详情页的相关描述。 支持点击“管理语言列表”追加语言。 若小游戏配置多语言，要求依次为不同语言配置对应的本地化信息。若未配置，系统将使用默认语言的本地化信息。 |
| 应用名称 | 默认为创建小游戏时填写的游戏名称。 若修改小游戏名称，小游戏名称要求满足如下条件： 符合[元服务信息审核规范](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/50129)，且与软件包中的小游戏名称保持一致。小游戏名称不得和其他游戏名称相同。当前，语言检测范围包含以下五种：简体中文、繁体中文（中国台湾）、繁体中文（中国香港特别行政区）、美式英语、英式英语。 说明： 小游戏名称不得同名，若发现其他游戏侵犯了您的合法权益，可以通过[互动中心](https://developer.huawei.com/consumer/cn/message-center/myMessage)提起申诉，或参考[华为应用市场侵权投诉处理指引](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/50120)进行处理。特殊说明：同一开发者开发的同一游戏，如果针对不同类型的设备或系统开发了功能一致的不同版本，则可以使用相同的名称。 |
| 素材管理 | 若小游戏支持多种设备，请切换设备页签分别上传已提前准备好的小游戏图标。小游戏图标必须与软件包中的图标一致，且需符合[元服务信息审核规范](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/50129)与[素材规范](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/agc-help-app-visual-asset-spec-0000002277607976#section9301204111816)。 |
