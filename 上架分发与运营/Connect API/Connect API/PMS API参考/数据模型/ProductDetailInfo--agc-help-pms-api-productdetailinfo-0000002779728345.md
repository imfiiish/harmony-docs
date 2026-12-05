---
title: "ProductDetailInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-productdetailinfo-0000002779728345
fileName: agc-help-pms-api-productdetailinfo-0000002779728345
lang: cn
section: "上架分发与运营 > Connect API > Connect API > PMS API参考 > 数据模型"
updated: "2026-10-28 09:18:29"
---
# ProductDetailInfo

| 参数名称 | 必选(M)/可选(O) | 类型 | 参数说明 |
| --- | --- | --- | --- |
| id | M | String | 商品ID，PMS内部生成。 |
| productNo | M | String | 开发者自定义商品标识，跟appId唯一确定一个商品。 |
| productName | M | String | 商品名称，支持多语言配置。 |
| price | M | String | 价格，单位为分。 |
| purchaseType | M | String | 商品类型，取值范围： consumable：消耗型auto_subscription：自动续期型non_consumable：非消耗型non_renewing_subscription：非续期订阅型 |
| resourceType | M | Integer | 资源类型，固定取值： 7：IAP（应用内虚拟商品） |
| localPrice | M | String | 商品展示价格，包含商品实际价格和货币单位，预留字段。 |
| updateTime | M | String | 商品更新时间，格式为：yyyy-MM-dd HH:mm:ss。 |
| status | M | String | 商品状态，取值范围： active：在线inactive：下线delete：删除drafts: 草稿 toBeSubmitted: 待提交underReview：审核中rejected: 审核不通过 |
| currency | M | String | 用于支付的默认币种，请参见[国家/地区、语言、币种列表](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/countries-overview-0000002071714318)。 例如：USD、CNY、MYR。 |
| country | M | String | 默认国家码，用于区分国家信息，请参见[国家/地区、语言、币种列表](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/countries-overview-0000002071714318)。 例如CN。 |
| defaultLocale | M | String | 默认语言环境，请参见[国家/地区、语言、币种列表](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/countries-overview-0000002071714318)。 例如：zh_CN、en_US。 |
| productDesc | M | String | 默认商品描述信息。 |
| isPromotion | M | Integer | 是否有正在生效的促销。 0：无1：有 |
| groupId | M | String | 订阅组ID，purchaseType为consumable、non_consumable、non_renewing_subscription时不返回。 |
| groupName | M | String | 订阅组名称，purchaseType为consumable、non_consumable、non_renewing_subscription时不返回。 |
| periodUnit | M | String | 订购周期，purchaseType为consumable、non_consumable、non_renewing_subscription时不返回。 |
| numberOfUnits | M | Integer | 订购周期，purchaseType为consumable、non_consumable、non_renewing_subscription时不返回。 例如：订阅周期为2个月，则numberOfUnits=2， periodUnit=M。 |
| developerId | M | String | 开发者账号。 |
| languages | M | List<[ProductLanguageInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-productlanguageinfo-0000002750009288)> | 商品多语言信息。[按条件查询商品信息](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-bygetproductinfo-0000002750169158)时不返回。 |
| prices | O | List<[CountryPriceInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-countrypriceinfo-0000002779728343)> | 每个国家的定价信息。[按条件查询商品信息](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-bygetproductinfo-0000002750169158)时不返回。 |
| prodSource | O | String | 商品来源。 |
| reviewResourceId | O | String | 资源ID。 |
| reviewNote | O | String | 审核文本。 |
| reviewPath | O | String | 资源内路径。 |
| productOnShelfType | O | String | 该商品是否审核通过，取值如下： 1：首次上架2：变更场景 |
| salesCountry | O | List<String> | 销售国家/地区。 |
| autoAddSaleCountry | O | Integer | 是否启用自动添加销售国家或地区，默认值：0。 1：是0：否 |
