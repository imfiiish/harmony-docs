---
title: "游戏接入系统服务相关参考"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-reference-0000002789572803
fileName: games-api-reference-0000002789572803
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考"
updated: "2026-10-26 08:59:34"
---
# 游戏接入系统服务相关参考

本章节罗列了部分的HarmonyOS系统游戏相关服务，更多HarmonyOS系统服务请参见[HarmonyOS系统服务](https://developer.huawei.com/consumer/cn/doc/harmonyos-references/api/ability-api)。

#### 游戏登录（必选）

游戏登录能为游戏快速、低成本地构建基础游戏功能，例如华为账号实名认证、未成年人防沉迷等，让开发者聚焦游戏本身的业务能力，同时支持玩家使用华为账号登录游戏，从而迅速推广游戏，共享华为庞大的用户价值，并基于用户和内容的本地化进行深度的游戏运营。游戏登录的ArkTS API请参见[gamePlayer（基础游戏服务）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/gameservice-gameplayer)。

游戏必须接入游戏登录，否则上架华为应用市场将被驳回。

#### 应用内支付

应用内支付为开发者提供便捷的应用内支付体验和简便的接入流程，让开发者聚焦游戏本身的交互呈现，助力开发者商业变现。开发者应用可通过使用系统级支付API快速启动IAP收银台，即可实现应用内支付。应用内支付的ArkTS API请参见[ArkTS API](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/iap-arkts)。

#### 广告变现

广告依托华为终端平台与数据能力为您提供流量变现服务，帮助您解决游戏流量变现的难题；同时为广告主提供广告服务，配合华为终端平台向用户提供个性化的营销活动或商业广告。广告变现的ArkTS API请参见[ArkTS API](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ads-arkts)。

#### 消息推送

华为提供的消息推送平台，建立了从云端到终端的消息推送通道。HarmonyOS游戏可通过集成Push Kit，实现向应用实时推送消息，使消息易见，构筑良好的用户关系，提升用户的感知度和活跃度。消息推送的ArkTS API请参见[ArkTS API](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/push-arkts)。

#### 游戏控制器外设

游戏支持适配控制器外设（当前仅支持手柄），解决玩家操控性问题，保障用户体验。游戏开发者可通过接入该服务轻松实现游戏外设的上下线和按键及轴事件监听等功能。游戏控制器外设的C API请参见[C API](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/game-controller-c)。

#### 游戏场景感知

游戏场景感知帮助开发者快速实现游戏与系统的交互，开发者通过游戏场景感知，可以完成向系统发送游戏信息以及从系统获取设备状态信息两大动作。游戏场景感知的ArkTS API请参见[gamePerformance（游戏场景感知）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/gameservice-gameperformance)；游戏场景感知的C API请参见[C API](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/gameservice-c)。

#### 近场快传

近场快传支持设备在彼此靠近的情况下进行游戏数据交换，例如游戏资源包或游戏安装包。近场快传的ArkTS API请参见[gameNearbyTransfer（游戏近场快传）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/gameservice-nearbytransfer)。

#### 资源包后台下载

资源包后台下载是将资源文件（例如关卡包、3D角色模型、纹理等）静默下载到用户设备中，减少游戏启动后等待资源包下载的时间，解决游戏启动慢的问题，为用户提供即开即玩的游戏体验。资源包后台下载的ArkTS API请参见[ArkTS API](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/graphics-accelerate-arkts)。

使用“华为CDN”方式下载资源包可以在HarmonyOS 开发者中心页面创建资源包后台下载任务，也可以通过REST API接口进行创建。使用REST API接口创建资源包后台下载任务请参见[资源包后台下载Connect API](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-Guides/agcapi-res-pkg-preload-0000002362269981)。

#### 碰一碰

碰一碰支持用户通过碰一碰发起跨端分享，可实现传输图片、共享Wi-Fi等。碰一碰的ArkTS API请参见[ArkTS API](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/share-arkts)。
