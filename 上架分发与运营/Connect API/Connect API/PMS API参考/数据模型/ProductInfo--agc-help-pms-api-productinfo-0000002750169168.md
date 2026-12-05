---
title: "ProductInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-productinfo-0000002750169168
fileName: agc-help-pms-api-productinfo-0000002750169168
lang: cn
section: "上架分发与运营 > Connect API > Connect API > PMS API参考 > 数据模型"
updated: "2026-10-28 09:18:29"
---
# ProductInfo

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| productNo | M | String(148) | 开发者自定义商品标识，跟appId唯一确定一个商品。 必须以大小写字母或数字开头，并且只能由大小写字母 (A-Z,a-z)、数字 (0-9)、下划线 (_) 和句点 (.) 组成。同一个应用内商品标识不能重复。 更新时不能修改。 |
| appId | M | String | 应用ID。 |
| productName | M | String(55) | 商品名称，支持多语言配置，根据defaultLocale配置此处的商品名称。不支持特殊字符 \| |
| purchaseType | M | String | 商品类型，取值范围： consumable：消耗型auto_subscription：自动续期型non_consumable：非消耗型non_renewing_subscription：非续期订阅型 更新时不能修改。 |
| status | M | String | 预留字段，暂不启用。 |
| currency | M | String | 用于支付的默认币种，请参见[国家/地区、语言、币种列表](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/countries-overview-0000002071714318)。 例如：USD、CNY、MYR。 |
| country | M | String | 默认国家码，用于区分国家信息，请参见[国家/地区、语言、币种列表](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/countries-overview-0000002071714318)。 例如：CN。 |
| isNeedApprove | O | String | 是否需要审批（预留字段，暂未使用）： N：默认取值，不需要审批Y：需要审批 |
| defaultPrice | O | String | 默认价格（汇率换算价格），单位分。如果创建商品的时候设置了该字段，则更新的时候该字段必传。 例如：1.99元此参数需要传入199。 |
| force | O | Integer | 自动续期型商品，价格变更之后，对于已订阅用户是否强制涨价。不传默认值：0。 0：不强制1：强制 |
| defaultLocale | M | String | 默认语言环境，请参见[国家/地区、语言、币种列表](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/countries-overview-0000002071714318)。 例如：zh_CN、en_US。 |
| productDesc | M | String(100) | 默认商品描述信息。不支持特殊字符 \| |
| languages | O | List<[ProductLanguageInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-productlanguageinfo-0000002750009288)> | 商品多语言信息。 如果未传值，则通过默认的productName、productDesc和defaultLocale构造。 如果传入了该列表，当列表内某一[ProductLanguageInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-productlanguageinfo-0000002750009288)对象的locale的值等于当前ProductInfo内defaultLocale的值时，需保证该对象内productName和productDesc的值分别与当前ProductInfo内productName和productDesc的值一致。 |
| prices | O | List<[ProductPriceInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-productpriceinfo-0000002750169172)> | 自定义价格。如果传入了该列表，则必须传入默认价格字段defaultPrice。 说明： 更新场景时，仅更新该列表中的价格，不自动刷新其他国家价格。如果不传开始、结束时间，默认创建从当前时间开始永久有效的价格调整计划。 |
| subGroupId | O | String | 订阅分组ID，purchaseType为auto_subscription时必须传入，依赖于已调用[创建商品订阅分组信息](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-addproductgroup-0000002750009274)接口创建订阅分组。更新时不能修改。 |
| subPeriod | O | Integer | 订购周期，purchaseType为auto_subscription时必须传入。更新时不能修改。 |
| subPeriodUnit | O | String | 订购周期单位，purchaseType为auto_subscription时必须传入。采用[ISO 8601](https://www.iso.org/iso-8601-date-and-time-format.html)格式指定，取值范围： D：天W：周M：月Y：年 可选值： 1周1个月2个月3个月6个月1年30天（上次订阅日期+30天）31天（上次订阅日期+31天） 例如：订阅周期为2个月，则subPeriod=2， subPeriodUnit=M。 更新时不能修改。 说明： 当前仅purchaseType为"auto_subscription"的自动续期型商品需要维护。 |
| reviewResourceId | O | String | 应用内截图ID，提交审核前和生效前须传入。 |
| reviewNote | O | String | 审核备注信息。 |
| reviewPath | O | String | 应用内路径，提交审核前和生效前须传入。 |
| salesCountry | O | List<String> | 销售国家/地区。 说明： 当前HarmonyOS 5.0及以上销售国家/地区仅支持中国。 |
| autoAddSaleCountry | O | Integer | 是否启用自动添加销售国家或地区，默认值：0。 1：是0：否 |
