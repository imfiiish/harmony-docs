---
title: "FAQ"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-faq-0000002775944212
fileName: agc-help-connect-api-faq-0000002775944212
lang: cn
section: "上架分发与运营 > Connect API > Connect API"
updated: "2026-11-02 12:38:01"
---
# FAQ

#### 公共

#### 使用Connect API时，出现“403 client token authorization fail”问题，如何处理？

出现此问题可能是如下原因导致：

- 生成Token使用的Client角色权限不足。
- 生成Token使用的Client指定了具体项目。
- 生成Token使用的Client不是云侧生成的，而是端侧生成的。
- 生成Token使用的Client和使用Connect API的项目不属于同一个开发者账号。

检查方法如下：

1. 登录HarmonyOS 开发者中心，检查是否已经创建API客户端。
2. 检查创建client设置的角色与权限是否满足要求，并且项目是否设置为N/A。
3. 检查创建client的账号是否为创建使用Connect API应用的账号。

#### Publishing API

#### 调用提交发布接口时，出现“abis type check failed”问题，如何处理？

abis指的是软件包CPU框架，2022年3月以后，华为应用市场仅支持32+64位或者纯64位的软件包，已不支持纯32位的软件包，并且后续也会陆续取消32+64位的软件包，仅支持纯64位的软件包。请上传应用市场支持的CPU架构软件包后重试。

#### 调用提交发布接口时，出现“contentRating in cds serviceAttr is invalid”问题，如何处理？

出现此问题是因为未完成年龄分级问卷。在软件上架前需要完成年龄分级的问卷。此问卷仅需要完成一次，请完成问卷后重试。

#### PMS API

#### 商品类型与促销类型、策略类型关系映射表

| 商品类型（purchaseType） | 促销类型(promotionType) | 策略类型(strategy) |
| --- | --- | --- |
| consumable：消耗型 | 1：自定义人群促销 | single-promotion：单商品优惠 |
| non_consumable：非消耗型 | 1：自定义人群促销 | single-promotion：单商品优惠 |
| non_renewing_subscription：非续期订阅型 | 1：自定义人群促销 | single-promotion：单商品优惠 |
| auto_subscription：自动续期订阅型 | 0：新用户促销 | trial：免费试用introductory：按周期扣费pay-up-front：提前支付 |
| 1：自定义人群促销 | trial：免费试用introductory：按周期扣费pay-up-front：提前支付 |  |
| 4：退订挽留促销 | trial：免费试用introductory：按周期扣费pay-up-front：提前支付 |  |
