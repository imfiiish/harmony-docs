---
title: "PMS API指南"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-guide-0000002778987731
fileName: agc-help-pms-api-guide-0000002778987731
lang: cn
section: "上架分发与运营 > Connect API > Connect API"
updated: "2026-11-10 02:50:02"
---
# PMS API指南

#### 概述

本文指导开发者从华为商品管理系统PMS API的V1接口迁移至V2接口，重点说明商品管理相关接口的适配点及V2接口新增能力。

本文中的V1接口指的是针对Android应用的PMS API接口，V2接口指的是针对HarmonyOS 5.0及以上应用的PMS API接口。

#### 主要变更点

#### 新增接口

| **V2新增接口** | **功能** |
| --- | --- |
| [提交商品审核](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-subprodreview-0000002779608183) | 商品创建/更新后需提交审核。 |
| [上传资源](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-uploadres-0000002750009272) | 提交商品审核资源，当前仅支持图片。 |
| [查询关联APP已有商品类型](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-getappproducttype-0000002750169164) | 辅助创建商品时选择类型。 |
| [更新商品订阅分组等级信息](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-updateproductgrouplevel-0000002779728335) | 更新订阅分组等级。 |

#### 接口适配点对比

| **V1接口** | **V2接口** | **主要适配点** |
| --- | --- | --- |
| [创建商品](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/agcapi-addproduct-android-0000002171407001) | [创建商品](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-addproduct-0000002750169154) | V2接口商品需先上传审核信息包括应用内截图，获取 reviewResourceId，该截图仅用于审核、不展示于用户侧。V2接口需填写reviewPath（应用内路径），reviewResourceId （应用内截图ID）。V2接口商品状态只能传 drafts (草稿态)。V2接口创建商品后，需调用[提交商品审核](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-subprodreview-0000002779608183)接口把商品提交至审核，审核通过后商品才可生效使用。 |
| [批量创建商品](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/agcapi-batchaddproduct-android-0000002171288605) | [批量创建商品](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-batchaddproduct-0000002779728333) | 与创建商品保持一致。 |
| [更新商品信息](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/agcapi-updateproduct-android-0000002136087404) | [更新商品信息](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-updateproduct-0000002779608187) | V2接口更新本地化信息时需提交审核信息：reviewPath，reviewResourceId。V2接口更新语言码和审核信息需要重新走审核流程。 V2接口更新价格/促销信息无变化。 |
| [批量更新商品](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/agcapi-batchupdateproduct-android-0000002171407013) | [批量更新商品](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-batchupdateproduct-0000002779728337) | 与更新商品信息保持一致。 |

#### 接口新增能力

| **V1接口** | **V2接口** | **新增能力** |
| --- | --- | --- |
| [创建商品](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/agcapi-addproduct-android-0000002171407001) | [创建商品](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-addproduct-0000002750169154) | V2接口新增非续期订阅型商品，purchaseType字段的值为non_renewing_subscription。 |
| [更新商品信息](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/agcapi-updateproduct-android-0000002136087404) | [更新商品信息](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-updateproduct-0000002779608187) | V2接口新增更新商品价格计划、销售范围、新类型促销信息。 |
| [查询商品详情](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/agcapi-getproductinfo-android-0000002171288609) | [查询商品详情](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-getproductinfo-0000002750009276) | V2接口响应体新增审核信息(reviewResourceId， reviewNote， reviewPath，intRejectedType，productOnShelfType，rejectedReasons)。 |
| [按条件查询商品信息](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/agcapi-bygetproductinfo-android-0000002135929316) | [按条件查询商品信息](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-bygetproductinfo-0000002750169158) | V2接口响应体新增审核信息（intRejectedType，productOnShelfType）。V2接口查询自动续期商品额外新增等级信息（subLevel）。 |
| [创建商品促销信息](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/agcapi-addpromotion-android-0000002171407021) | [创建商品促销信息](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-addpromotion-0000002779728339) | V2接口创建自动续期商品促销，新增提前支付策略（strategy值为pay-up-front）和单商品优惠策略（strategy值为single-promotion）,新增自定义人群促销类型（promotionType值为1，offerId必填）和退订挽留优惠促销类型（promotionType值为4，betweenOffersNumOfUnits 、betweenOffersPeriodUnit必填）。 |
| [更新商品促销信息](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/agcapi-updatepromotion-android-0000002171288621) | [更新商品促销信息](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-updatepromotion-0000002750009280) | V2接口更新自动续期商品促销，新增提前支付策略（strategy值为pay-up-front）和单商品优惠策略（strategy值为single-promotion）。 |
| [查询商品促销详情](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/agcapi-getpromotioninfo-android-0000002135929328) | [查询商品促销详情](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-getpromotioninfo-0000002750169162) | V2接口查询自定义人群促销，新增offerId信息。 |
| [按条件查询商品促销信息](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/agcapi-bygetpromotioninfo-android-0000002136087416) | [按条件查询商品促销信息](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-pms-api-bygetpromotioninfo-0000002779608191) | V2接口查询自定义人群促销，新增offerId信息。 |

#### 升级详细步骤

#### 创建商品

|  |  |  |
| --- | --- | --- |
| 接口 | V1 | V2 |
| 步骤 | 直接调用创建商品，无需审核流程。 | 上传资源（上传资源接口）获取reviewResourceId。调用创建商品，填写reviewPath、reviewResourceId，商品状态只能传drafts。调用提交商品审核让商品进入审核流程。 说明： 商品不能是新增的商品类型的商品。 |
| V2示例代码 | # 上传资源 POST https://connect-api.cloud.huawei.com/api/pms/product-price-service/v2/manage/resource # 创建商品（状态=drafts) POST https://connect-api.cloud.huawei.com/api/pms/product-price-service/v2/manage/product # 提交审核 POST https://connect-api.cloud.huawei.com/api/pms/product-price-service/v2/manage/product/review |  |

#### 更新商品信息

|  |  |  |
| --- | --- | --- |
| 接口 | V1 | V2 |
| 步骤 | 直接更新商品信息，无需审核流程。 | 仅更新价格/促销信息：与V1相同，无需审核。更新本地化信息（如名称，描述，审核信息）：需填写reviewPath、reviewResourceId，并调用提交商品审核。 |
| V2示例代码 | # 更新商品 PUT https://connect-api.cloud.huawei.com/api/pms/product-price-service/v2/manage/product # 提交审核 POST https://connect-api.cloud.huawei.com/api/pms/product-price-service/v2/manage/product/review |  |

#### 批量操作(批量创建/更新)

|  |  |  |
| --- | --- | --- |
| 接口 | V1 | V2 |
| 步骤 | 填写商品信息，批量创建、更新即可。 | 批量创建：与单条创建逻辑相同，需先上传资源，再提交审核。批量更新：更新仅影响本地化信息（名称，描述，审核信息）时需走审核流程，更新价格/促销更新不变。 |

#### 常见问题&注意事项

- 需适配
  - HarmonyOS 5.0及以上应用的商品在调用V2接口创建后，需走商品审核流程（drafts→提交审核）。
  - 更新本地化信息需重新提交商品审核（比如修改商品名称、商品简介等信息）。
  - 资源（应用内截图）需先上传，获取reviewResourceId。
- 兼容性问题:
  - V1接口创建的已有商品：可继续使用，但更新时需遵循V2规则。
  - 混合场景：如果云侧需同时支持V1&V2的商品，需区分处理。

#### 建议升级步骤

1. 先测试沙盒环境，确保商品审核流程正常。
2. 采取分批迁移，优先适配核心商品管理功能。
3. 监控商品审核状态，避免因审核失败导致商品不可用。

#### 参考文档

- 华为PMS V2 API接口文档
- 数字商品管理台操作指导文档
