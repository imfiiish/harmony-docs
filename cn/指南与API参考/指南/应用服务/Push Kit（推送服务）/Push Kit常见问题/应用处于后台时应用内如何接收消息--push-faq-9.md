---
title: "应用处于后台时应用内如何接收消息"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/push-faq-9
fileName: push-faq-9
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Push Kit（推送服务） > Push Kit常见问题"
updated: "2026-11-30 07:08:52"
---
# 应用处于后台时应用内如何接收消息

应用处于后台时仅有如下场景可以在应用内接收消息：

- 若应用需要实现语音播报等能力时，服务端可发送语音播报消息（即push-type为2）。该场景中客户端应用内消息接收请参考RemoteNotificationExtensionAbility中接口调用示例。

当应用处于内容不频繁更新，不会显示通知、播放铃声或改变应用角标场景时，服务端可发送**后台消息**（即push-type为**6**），若[proxyData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/push-scenariozed-api-request-param#backgroundpayload-后台消息)为“ENABLE”时，Push Kit将后台消息写入到数据库中，不会拉起应用进程。
