---
title: "ProductPromotions"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-productpromotions-0000002779728349
fileName: agc-help-pms-api-productpromotions-0000002779728349
lang: cn
section: "上架分发与运营 > Connect API > Connect API > PMS API参考 > 数据模型"
updated: "2026-10-28 09:18:29"
---
# ProductPromotions

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| promotionId | M | String | 优惠唯一ID。 |
| productId | M | String | 关联商品主键ID。 |
| startDate | M | Integer(64) | 开始促销时间。 |
| endDate | O | Integer(64) | 结束促销时间。 |
| status | M | Integer | 促销进行状态： 0：进行中1：未开始2：已结束（包含强制结束） |
| promotionStatus | M | String | 促销状态： active：上线delete：删除inactive：下线 |
| strategy | M | String | 促销策略类型： trial：免费试用introductory：按周期扣费pay-up-front：提前支付（仅自动续期型商品支持）single-promotion：单商品优惠（仅消耗型，非消耗型，非续期型商品支持） |
| promotionTitle | M | String | 促销名称。 |
| defaultLocale | O | String | 默认语言环境，请参见[国家/地区、语言、币种列表](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/countries-overview-0000002071714318)。 例如：zh_CN、en_US。 |
| promotionDesc | O | String | 默认促销描述信息。 |
| createId | O | String | 创建者ID。 |
| createTime | O | String | 创建时间。 |
| updateId | O | String | 修改者ID。 |
| updateTime | O | String | 修改时间。 |
| periodUnit | O | String | 优惠周期单位： D：天W：周M：月Y：年 |
| numberOfUnits | O | Integer | 优惠周期数。如优惠两个月，numberOfUnits=2， periodUnit=M。 |
| defaultTier | O | String | 返回Null，已经没有实际意义。 |
| defaultPrice | O | String | 基准换算价格。 |
| promotionCountryCount | M | Integer | 商品促销的国家数。 |
| promotionType | M | Integer | 促销类型，默认值：0。 0：新用户促销1：自定义人群促销4：退订挽留促销 |
| offerId | O | String | 优惠促销标识符，用于区分不同优惠促销，该ID当前商品下唯一。 |
| betweenOffersNumOfUnits | O | Number | 优惠间隔周期数。 说明： 仅在促销类型为退订挽留优惠时必填。只支持传入0-12的数值。 |
| betweenOffersPeriodUnit | O | String | 优惠间隔时间单位。 说明： 仅在促销类型为退订挽留优惠时必填。支持配置：M：月 |
