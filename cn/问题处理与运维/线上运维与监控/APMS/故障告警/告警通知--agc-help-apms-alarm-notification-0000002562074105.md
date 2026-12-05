---
title: "告警通知"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-monitoring/agc-help-apms-alarm-notification-0000002562074105
fileName: agc-help-apms-alarm-notification-0000002562074105
lang: cn
section: "问题处理与运维 > 线上运维与监控 > APMS > 故障告警"
updated: "2026-10-09 13:46:57"
---
# 告警通知

告警通知模板是预定义的消息格式，用于生成和发送告警通知，旨在提升告警通知的一致性、完整性和可读性，从而帮助开发者更高效地响应和处理告警。

目前不支持开发者自定义通知模板，APMS提供了默认的告警通知模板。当告警发生时，系统将根据开发者在创建告警规则时选择的邮箱、短信或回调链接触达方式，将告警通知发送给指定的接收人。

#### 告警模板

```
尊敬的开发者，您好！
您的应用/元服务 {appName} 于 {alarmTime} 发生 {alarmLevel} 告警。
告警名称：{alarmName}
指标类型：{errorType}
触发原因：{metricText}
详情链接：{link}
请您尽快处理，以免影响业务。谢谢！
```

各字段含义如下：

- appName：应用/元服务名称
- alarmTime：告警发生的时间
- alarmLevel：告警级别
- alarmName：告警名称
- errorType：指标类型，以文本形式描述。
- metricText：告警触发条件，以文本形式描述。
- link：告警总览页面链接。账号持有者或被赋予应用权限的成员账号点击该链接后，将直接跳转至对应应用的“告警总览”页面，并按照告警名称、指标类型和时间范围条件自动过滤展示筛选后的结果数据，如下图所示。仅邮箱和回调链接两种触达方式的告警通知中包含该字段。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/ehQqBcA3QSi59A1e9vQWSw/zh-cn_image_0000002718929886.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=11D923327247E5610C1DAFFDBF5EA742D7DF6753257E88F7A40EC8B6AC71E56D)

#### 告警通知

发生告警时，您将收到如下样式的告警通知。下文根据不同的触达方式对其进行分类列举。

#### 邮箱

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/BkXwT-qBRKqHZxGh2shwDA/zh-cn_image_0000002718929892.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=0A29D81EC9A17EB220A91D49E392EF5DF4A13DB23A564D0365C66DDC00A44FDB)

#### 短信

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/ydlofb8ETsi7JJeronzyKg/zh-cn_image_0000002748609789.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=B7F19F269874BF9F902E8CDC3B353D63B50D934C88BFB3B457A9B645D5D55E0F)

#### 回调链接

- 企业微信
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ac/v3/9ptmvhoUTguAg_Q48bqVvQ/zh-cn_image_0000002719089806.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=E84F2DD7FFCD7A8037B4F67CE613FFD971B3E7AB57DFC5D27FF307AE89E4024D)
- 飞书
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/_iHeDYBGSNOmDKpnEjNK9g/zh-cn_image_0000002748529711.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=9DFB2945B4DA43A4F35A3A69FD3C7558BB861F3BEB587A5D3D026070C10A189A)
- 钉钉
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/83/v3/9YoWtgVKSlm9uHiKgySZQQ/zh-cn_image_0000002748529713.png?HW-CC-KV=V1&HW-CC-Date=20261205T121452Z&HW-CC-Expire=31536000000&HW-CC-Sign=97DA5A2D4B90DD470A58176904212E84541278448D759DCBE58CA5FDFC5A467A)
