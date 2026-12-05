---
title: "DefaultProductPriceInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-defaultproductpriceinfo-0000002750009284
fileName: agc-help-pms-api-defaultproductpriceinfo-0000002750009284
lang: cn
section: "上架分发与运营 > Connect API > Connect API > PMS API参考 > 数据模型"
updated: "2026-10-28 09:18:29"
---
# DefaultProductPriceInfo

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| country | M | String | 国家码，具体请参见[国家/地区、语言、币种列表](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/countries-overview-0000002071714318)，默认值CN。 |
| price | O | String | 商品原始价格，如果商品为上线状态，则此字段不能为空。 |
| currency | M | String | 用于支付的币种，请参见[国家/地区、语言、币种列表](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/countries-overview-0000002071714318)。 例如：USD、CNY、MYR。 |
