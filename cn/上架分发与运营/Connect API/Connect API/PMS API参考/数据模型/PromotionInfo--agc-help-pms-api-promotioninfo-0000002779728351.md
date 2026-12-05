---
title: "PromotionInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-promotioninfo-0000002779728351
fileName: agc-help-pms-api-promotioninfo-0000002779728351
lang: cn
section: "上架分发与运营 > Connect API > Connect API > PMS API参考 > 数据模型"
updated: "2026-10-28 09:18:29"
---
# PromotionInfo

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| promotionId | O | String | 优惠唯一ID，批量创建时不需要传入，更新时必传。 |
| promotionTitle | M | String | 促销名称。 |
| startDate | M | Integer(64) | 开始优惠时间，格式为毫秒单位的时间戳。 |
| endDate | O | Integer(64) | 结束优惠时间，格式为毫秒单位的时间戳。 |
| status | O | String | 促销状态，取值如下，默认值：inactive。 active：上线inactive：下线 |
| strategy | M | String | 促销策略类型： trial：免费试用（仅自动续期型商品支持）introductory：按周期扣费（仅自动续期型商品支持）pay-up-front：提前支付（仅自动续期型商品支持）single-promotion：单商品优惠（仅消耗型，非消耗型，非续期型商品支持） 商品类型与策略类型映射关系请参见[商品类型与促销类型、策略类型关系映射表](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-connect-api-faq-0000002775944212#section17859132413151)。 |
| price | O | String | 默认促销价格，单位为分，strategy取值为introductory、pay-up-front时，必须传入。 |
| numberOfUnits | O | Integer | 优惠周期数。如优惠两个月，numberOfUnits=2， periodUnit=M |
| periodUnit | O | String | 优惠周期单位，取值范围： D：天W：周M：月Y：年 可选值： 1周1个月2个月3个月6个月1年30天（上次订阅日期+30天）31天（上次订阅日期+31天） 说明： 当前仅purchaseType为"auto_subscription"的自动续期型商品需要维护。 |
| languages | O | List<[PromotionLanguageInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-promotionlanguageinfo-0000002750169174)> | 各个国家的语言信息。 |
| promotionPrice | M | List<[PromotionPriceInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-promotionpriceinfo-0000002779608203)> | 各个国家的自定义价格信息。 |
