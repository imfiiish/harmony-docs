---
title: "接入流程"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-access-process-0000002755508060
fileName: games-quickgame-access-process-0000002755508060
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > 小游戏（快游戏）专区 > 开发快游戏 > 快游戏服务接入指导"
updated: "2026-10-26 08:58:27"
---
# 接入流程

华为快游戏服务接入流程如下所示：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/ixAkvnlrQhKilIuqO-h_bA/zh-cn_image_0000002757581556.png?HW-CC-KV=V1&HW-CC-Date=20261205T121338Z&HW-CC-Expire=31536000000&HW-CC-Sign=5CC435E77D9F3D151B82BAA52A45ABD2FC86E9746F9A6C765F9912ED069E645F)

1. 上架至华为渠道的快游戏必须接入华为快游戏提供的登录服务。
2. 如果您的游戏是IAP游戏，则必须接入支付服务；如果您的游戏是IAA游戏，则必须接入广告服务。
3. 您还可以根据游戏需要选择接入其他的快游戏服务。
  | 服务名称 | 简介 |
  | --- | --- |
  | [登录](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-runtime-login-0000002317894832)（必选） | 上架至华为渠道的快游戏必须接入的华为能力，为您的快游戏提供简单、安全的登录授权功能，支持用户使用华为账号登录快游戏。 |
  | [支付](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-runtime-iap-kit-0000002351933649)（推荐） | 若快游戏内有商品购买需求，您需要接入支付能力。通过应用内支付服务，用户可以方便地购买各种虚拟商品。 |
  | [广告](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-runtime-ad-kit-0000002351933661)（推荐） | 若想实现游戏内的广告流量变现，您可以接入广告能力。依托华为强大的终端平台和数据能力，您可以在快游戏中向用户展示精准、精美、高价值的广告内容，并从中获取广告收益。 |
  | [快游戏直玩](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-direct-play-0000002784988627)（推荐） | 快游戏直玩是一种激励广告的新形式，用户可以在激励广告中直接游玩您的游戏，并积累激励广告时长获取奖励。您可以直接使用您的游戏作为广告素材，减少素材制作成本。 |
  | [嵌入式运行](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-runtime-embedded-operation-0000002694821709)（推荐） | 小游戏可以在任意尺寸的容器内运行，且支持随意切换游戏尺寸。 |
  | [直达礼包](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-runtime-direct-gifts-kit-0000002318054684)（推荐） | 您可以接入快游戏的直达礼包能力，为用户提供方便快捷的礼包领取体验，同时降低了礼包被刷的风险。 |
  | [联机对战](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-runtime-gameobe-service-0000002318054720) | 具备优质的联网和服务端能力，可帮助开发者快速构建游戏应用的联机对战功能。 |
  | [近场联机](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-runtime-game-nearby-playing-0000002351933705) | 为无网专区小游戏提供了在无网环境（如飞机、高铁）通过蓝牙实现联机对战的功能。您的游戏只需要接入近场联机服务即可快速实现无网联机对战，提升玩家游戏体验，并降低游戏开发成本。 |
  | [游戏多媒体](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-runtime-gamemme-service-0000002317894888) | 可为您的游戏提供实时语音对讲、语音转文本、即时消息等能力，降低开发难度，提升玩家的游戏体验。 |
  | [Deeplink](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-runtime-deeplink-0000002317894848) | Deeplink链接可跳转至指定网站、快游戏。 |
  | [分享](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-runtime-share-0000002351933669) | 该能力支持玩家分享游戏中的数据至三方平台。 |
  | [碰一碰分享/隔空传送](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-runtime-share-0000002351933669#section1513121041313) | 该能力支持玩家通过碰一碰/隔空传送的方式分享游戏内容。 |
  | [快游戏试玩](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-playable-subpackage-0000002351893469) | 快游戏试玩是一种独立于快游戏之外的形式，您可以截取游戏内的第一关或者最具吸引力、上手难度小的玩法，制作成游戏的试玩包，让用户提前体验游戏的玩法。 |
  | [订阅消息](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-runtime-subscribe-notification-0000002624500471) | 可以根据您选择的订阅模板向登录华为账号的玩家发起订阅请求，当玩家同意订阅后，快游戏会向登录华为账号的玩家推送订阅模板对应的消息。 |
  | [弹出APK游戏安装页](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-runtime-collection-kit-0000002318054724) | 该能力支持RPK游戏中推广APK游戏，玩家可在RPK游戏中直接打开APK游戏的安装页。 |
  | [打开APK游戏预约页](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-runtime-pre-orders-kit-0000002351933709) | 在RPK游戏中打开处于预约阶段的APK游戏的预约详情页。 |
  | [创新互动卡片](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-interact-card-0000002317894952) | 该能力支持玩家在桌面卡片上完成游戏内容的互动，为用户带来更多的创新交互玩法。 |
  | [快游戏无网专区](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-no-wired-connection-0000002318054680) | 将无网络环境下可玩的游戏以无网专区合集的方式呈现给游戏用户。如果想要在无网的情况下游玩无网快游戏，需要玩家先选择对应的快游戏缓存，缓存完成后才可在无网的情况下进行游玩。 |
  | [快游戏服务卡片](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-dev-fa-card-0000002351893569) | 快游戏的服务卡片直接面向快游戏用户，用户仅需点击卡片即可直达快游戏界面，大大减少了应用层级的跳转，为快游戏的高效转化带来了新的增长空间。 |
