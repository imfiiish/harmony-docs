---
title: "CountryPriceInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-countrypriceinfo-0000002779728343
fileName: agc-help-pms-api-countrypriceinfo-0000002779728343
lang: cn
section: "上架分发与运营 > Connect API > Connect API > PMS API参考 > 数据模型"
updated: "2026-10-28 09:18:29"
---
# CountryPriceInfo

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| price | M | Integer(64) | 价格。 |
| taxRate | O | String | 税率。 |
| taxValue | O | String | 税额。 |
| currencyCode | M | String | 币种，用于支付的币种，请参见[国家/地区、语言、币种列表](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/countries-overview-0000002071714318)。 如USD、CNY、MYR。默认CNY。 |
| country | M | String | 国家码，用于区分国家信息，请参见[国家/地区、语言、币种列表](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/countries-overview-0000002071714318)。 如CN。默认CN。 |
| countryChName | M | String | 国家中文显示名称。 |
| countryEnName | M | String | 国家英文显示名称。 |
| startDate | M | Long | 价格调整开始时间。默认值：当前时间。 说明： 价格调整计划必须连续，开始时间必须等于上一个调整计划的结束时间。 |
| endDate | O | Long | 价格调整结束时间。若不填写结束时间，则默认值：永久。 |
| tag | M | String | 价格调整标识。 |
