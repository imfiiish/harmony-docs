---
title: "订阅消息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-runtime-subscribe-notification-0000002624500471
fileName: games-quickgame-runtime-subscribe-notification-0000002624500471
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > 小游戏（快游戏）专区 > 开发快游戏 > 快游戏服务接入指导 > 运营推广"
updated: "2026-10-26 08:59:00"
---
# 订阅消息

#### 功能介绍

为了向玩家提供更好的服务和更优的体验，快游戏提供了基于账号的消息订阅能力。

快游戏可以根据您选择的订阅模板向登录华为账号的玩家发起订阅请求，当玩家同意订阅后，快游戏会向登录华为账号的玩家推送订阅模板对应的消息。

服务通知支持在锁屏、通知中心等位置展示，效果图如下，真实样式请以实际效果为准：

| 锁屏 | 通知中心 |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/bZctyBSHQ1KZqy-c4fMlhg/zh-cn_image_0000002789321495.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=14C0576716138B90C44439D25BDF56FA6A145BCE131A1F5296C7A7E8A2F6356F) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cc/v3/CDmWr13cQwSscU8NvRD16Q/zh-cn_image_0000002789481291.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=39F2CCDF42A03A973DA74A0BA79013078335E2FBCB5AE29BC4B7FC1CED5A430D) |

#### 服务通知订阅消息分类

#### 一次性订阅消息

一次性订阅消息用于解决玩家游玩快游戏，后续游戏动态的通知问题。玩家订阅后，您可不限时间地下发一条对应的服务通知消息；每条消息可单独订阅或退订。当玩家勾选 “总是保持以上选择” 之后，订阅消息会被添加到玩家的快游戏设置页，下次发起订阅请求时将不会再向玩家弹窗，保持之前的选择，修改选择需要打开快游戏通知管理设置页进行修改 。

玩家订阅界面示例如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c/v3/oqS8OfCFRfCS52MniegurQ/zh-cn_image_0000002760082576.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=33A3171D3C822BB152D9F4683EF5390A7C4145E7340346B9F27ACF203E63E9FB)

#### 长期订阅消息

为了满足部分提醒需要多次发送的需求，快游戏提供了长期订阅消息，玩家订阅一次后，您可以长期下发多条消息。在玩家订阅长期订阅消息后，订阅消息会被添加到玩家的快游戏设置页，修改选择需要打开快游戏通知管理设置页进行修改。

玩家订阅界面示例如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/FCzq5PWtRFaYpPb189xXMg/zh-cn_image_0000002624500543.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=7EC4B11A3DAFE90E4ACFDE34459D674F484D1AE098CC599C26E095CFFB126D6F)

#### 前提条件

如在2026年5月前使用订阅消息能力，您不需要自行配置订阅模板，只需提供[APP ID](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-enable-account-kit-0000002317894820#section1148753814717)、应用名称、[项目ID](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-enable-account-kit-0000002317894820#section67511056134110)和[应用的Client ID](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-enable-account-kit-0000002317894820#section33514260433)给相关运营人员。

- 已在HarmonyOS 开发者中心开通推送服务。
- 已联系相关运营人员获取订阅模板ID。

#### 开发指导

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7/v3/RpEwJ8SsSXSHmPA9L0l1Lw/zh-cn_image_0000002594220938.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=5866CDB81BF562C066195F43F97A1A24843847E24962FB5E6FFD40A2A4FFE494)

1. 快游戏启动时调用qg.gameLoginWithReal发起防沉迷登录，玩家登录后返回playerId。
2. 调用qg.canIUse('MiniGame.SubscribePushMsg')判断当前客户端是否支持订阅消息能力。
3. 调用qg.requestSubscribeMessage拉起快游戏订阅消息界面，玩家选择是否订阅消息及订阅的消息类型。
4. 玩家选择订阅消息后，返回订阅模板ID和订阅结果等信息。
5. 调用批量查询openId接口，通过playerId查询得到openId。
6. 调用服务通知接口，通过msgId、openId、appId和订阅模板ID发送通知给玩家。
