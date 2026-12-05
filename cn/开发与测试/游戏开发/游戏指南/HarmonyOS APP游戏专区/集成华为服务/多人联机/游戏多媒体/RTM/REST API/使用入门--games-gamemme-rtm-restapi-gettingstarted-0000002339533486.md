---
title: "使用入门"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-gamemme-rtm-restapi-gettingstarted-0000002339533486
fileName: games-gamemme-rtm-restapi-gettingstarted-0000002339533486
lang: cn
section: "开发与测试 > 游戏开发 > 游戏指南 > HarmonyOS APP游戏专区 > 集成华为服务 > 多人联机 > 游戏多媒体 > RTM > REST API"
updated: "2026-10-26 08:59:25"
---
# 使用入门

游戏多媒体服务实时信令提供了标准定义的Restful API，支持通过使用Restful API接口向华为RTM服务器发送消息，并广播给指定玩家或频道订阅用户，例如发送游戏公告、消息通知等游戏使用场景。

#### 创建API客户端凭证

API客户端凭证是HarmonyOS 开发者中心用于管理用户访问AppGallery Connect API的身份凭据，您可以给不同角色创建不同的API客户端凭证，使不同角色可以访问对应权限的AppGallery Connect API。在访问某个API前，必须创建有权访问该API的API客户端凭证。具体请参见[创建API客户端凭证](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-appendix-api-client-0000002304729552)。

#### 获取访问API的Token

创建完API客户端凭证后，需要到华为HarmonyOS 开发者中心进行鉴权，鉴权通过后将获得用于访问API的Access Token。因此，您需要在您的应用程序中编写一段调用[获取Token](https://developer.huawei.com/consumer/cn/doc/doccenter-games/gamemme-obtaintoken-restapi-0000002358963836)接口的代码来获取Access Token。
