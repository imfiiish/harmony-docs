---
title: "网络游戏登录概述"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/gameservice-network-introduction
fileName: gameservice-network-introduction
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Game Service Kit（游戏服务） > 基础游戏服务（必选） > 游戏登录 > 网络游戏登录"
updated: "2026-11-30 07:09:24"
---
# 网络游戏登录概述

网络游戏是指需要联网的游戏。

接入基础游戏服务后，网络游戏支持用户在联合登录面板选择华为账号登录或游戏官方账号登录。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/faBopMXmTJy6CLWbsWoysQ/zh-cn_image_0000002826632567.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=F287FFF04176C56F72A860E19E429E5F10711BD4EA837281D92270AA7917E72A)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/-bSuD0I6RzOeUJxR78M4nw/zh-cn_image_0000002826512627.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=97B2BD87921E072C662438EA202E4D0FB82DD5B7D434949F658586985C4A6DF6)

#### 网络游戏登录场景介绍

#### 接入华为账号登录

网络游戏必须接入华为账号登录。

接入后，华为平台会将HarmonyOS 4及以下游戏的玩家标识playerId/openId赋值给HarmonyOS 5.0及以上游戏的玩家标识gamePlayerId，为新老系统游戏的账号资产（角色、区服信息、游戏进度等）实现互通。互通前后，华为账号ID不会发生变化，也不涉及开发者服务器和数据库层面的变动。

华为账号的实名认证、未成年人防沉迷由基础游戏服务实现，华为账号的支付合规控制（例如未成年人支付限额）由IAP Kit（应用内支付服务）实现。

#### 接入游戏官方账号登录

若游戏有官包且有官方账号体系，网络游戏还需要接入游戏官方账号登录，且游戏开发者需要正确实现HarmonyOS 5.0及以上系统游戏包与游戏官包之间账号资产的互通。

游戏官方账号的实名认证、未成年人防沉迷、支付合规控制需要游戏开发者自行实现。

用户使用游戏官方账号登录游戏时，设备上基础游戏服务也会基于设备上登录的华为账号实现实名认证、未成年人防沉迷，这属于HarmonyOS 5.0及以上设备的额外要求。游戏官方账号登录游戏时，开发者仍需要基于游戏官方账号实现实名认证、未成年人防沉迷、支付合规控制。

#### 账号关系总览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/2wy5n4ogTq-oJkN3JfxNUg/zh-cn_image_0000002798152632.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=96569548C4D9E9915788297DF619A7F25C2844BC69ECA2F157AB7F1CA1C100EE)

#### 网络游戏用户体验

玩家侧的游戏登录体验。

#### 首次登录

首次启动游戏时，向用户展示联合登录面板。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/KonU2LX2T3m0rhfXG8e_FQ/zh-cn_image_0000002826512627.png?HW-CC-KV=V1&HW-CC-Date=20261205T121208Z&HW-CC-Expire=31536000000&HW-CC-Sign=BBB5CC45D7CFBE7D77270140BBF4D858627F991D8529AA8B38638614D003A9D3)

- 点击游戏官方账号，弹出游戏官方账号的登录界面，用户正确输入账号后进入游戏。
- 点击华为账号，用户使用华为账号进入游戏，顶部展示欢迎横幅。

#### 非首次登录

用户非首次启动游戏时，游戏会沿用之前的登录账号。涉及切换账号再登录等特殊场景的接入方式请参见[游戏内切换账号](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/gameservice-gameplayer-official#游戏内切换账号)。
