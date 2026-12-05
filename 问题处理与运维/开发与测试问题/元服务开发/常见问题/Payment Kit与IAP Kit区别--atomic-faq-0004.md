---
title: "Payment Kit与IAP Kit区别"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/atomic-faq-0004
fileName: atomic-faq-0004
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 元服务开发 > 常见问题"
updated: "2026-12-04 07:28:33"
---
# Payment Kit与IAP Kit区别

**Q：HarmonyOS应用/元服务需要接入支付服务，Payment Kit和IAP Kit应该如何选择？**

**A**：Payment Kit和IAP Kit两者的区别可以从如下几个方面来进行区分：购买的商品和服务类型、支持的支付方式、支付的场景、支持的设备和地区和支付分成比例。

1. 购买的商品和服务类型：Payment Kit是对实体商品或服务（例如酒店服务、出行服务、充值缴费服务等）的购买，暂不支持如电子虚拟人物形象，游戏中的关卡、货币及道具等虚拟商品的支付，IAP Kit则是在应用内购买各种类型的数字商品（虚拟商品），包括消耗型商品、非消耗型商品、自动续期订阅商品和非续期订阅商品。
2. 支持的支付方式：拉起收银台后，除了支持华为支付外，两者都支持支付宝支付和微信支付，Payment Kit的三方支付是需要选择混合支付场景并完成产品开通与配置申请后才能实现三方支付，IAP Kit的支付宝支付和微信支付则是在华为账号-付款与账单-付款方式中添加后即可使用。
3. 支付的场景：Payment Kit的场景主要是用于商城购物、免密代扣、数字人民币支付和用户身份验证服务，IAP Kit则是游戏中的会员、货币或者道具购买以及关卡的解锁，应用中则是连续包月类的会员，单次购买就解锁的虚拟商品。
4. 支持的设备和地区：Payment Kit目前仅支持中国境内，支持的设备是Phone | Tablet | PC/2in1，IAP Kit在全球共支持183个国家或地区，具体可参考华为IAP范围覆盖，中国境内（香港特别行政区、澳门特别行政区、中国台湾除外）支持的设备是Phone | PC/2in1 | Tablet | TV，其他国家或者地区支持的设备则是Wearable设备。
5. 支付分成比例：Payment Kit是按应用所属行业分类及单笔订单费率的形式来收费的，网络媒体/计算机服务/游戏等虚拟商品类费率单笔1.0%，其他类单笔0.6%，针对公益、民生缴费、公共事业类商户将按照相关行业政策优惠定价；IAP Kit同样也是按照行业分类进行收费，教育类分成比例是20%:80%，游戏类分成比例是50%:50%，其他行业的分成比例是30%:70%，具体可参考华为应用市场联运服务协议的结算章节说明。

**Q：非游戏应用内的虚拟商品，类似于会员，金币的虚拟货币是否必须要接入华为应用内支付方式？**

**A**：虚拟商品必须要接入华为应用内支付方式，[IAP Kit](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/iap-iap)属于应用内支付服务，可以支持在APP内购买各种类型的虚拟商品，包括消耗型商品、非消耗型商品和自动续期订阅商品。若是购买虚拟货币，您可以使用IAP Kit，而[Payment Kit](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/payment-introduction)使用的是系统及接口，只支持实物商品和服务的支付，且仅支持中国大陆使用。

**Q：元服务中的支付场景，应用如何接入支付功能，是否可以使用三方支付的方式？**

**A**：元服务开发者如涉及交易，必须调用华为支付能力，其中实物商品和服务（酒店服务、出行服务、充值缴费服务）的支付须使用Payment Kit，具体使用可参考[Payment Kit指南](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/payment-introduction)，数字商品（虚拟商品，包括消耗型商品、非消耗型商品、自动续期订阅商品和非续期订阅商品）的支付须使用IAP Kit（应用内支付服务），具体使用参考[IAP Kit指南](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/iap-kit-guide)。

**Q：使用Payment Kit，人脸核身实人验证场景是否收费？**

**A**：不收费。

**Q：HarmonyOS应用是否限制只能使用华为支付，收银台中是否能选择支付宝和微信支付？**

**A**：没有限制，用户在开发者的应用/元服务中选购完商品，点击确认支付，应用/元服务拉起通用收银台支付时，用户可以在通用收银台支付方式中选择华为支付方式或第三方支付方式完成商品订单的支付。

具体可以参考：[混合支付场景](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/payment-common-pay-mix)。

**Q：使用华为支付是否需要接入华为登录？**

**A**：使用华为支付不需要接入华为登录，二者是独立的，具体接入步骤可以参考[开发准备](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/payment-preparations)。

**Q：Payment Kit支持的地区说明中“中国境内（香港特别行政区、澳门特别行政区、中国台湾除外）”，是指支付行为发生地还是用户注册地？Wallet Kit是否支持香港地区？**

**A**：Payment Kit的限制是针对支付行为发生地，即支付行为发生在香港特别行政区、澳门特别行政区、中国台湾地区则无法使用Payment Kit。[Wallet Kit（钱包服务）](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-introduction#支持国家和地区)目前也不支持香港特别行政区、澳门特别行政区、中国台湾地区。

**Q：元服务中数字商品能否开通纯外部支付模式？**

**A**：数字商品无法开通纯外部支付，需要接入IAP Kit（应用内支付服务）实现支付，IAP Kit开发指导请参考[IAP Kit指南](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/iap-kit-guide)。

**Q：IAP Kit中商品权益包含虚拟商品和实体商品时，审核是否会有影响？**

**A**：IAP Kit只支持数字商品（虚拟商品），不支持实体商品。如果将实体商品也通过IAP Kit售卖，会因“商品类型不符/支付通道错误”被审核打回，具体可参考[IAP Kit接入限制](https://developer.huawei.com/consumer/cn/doc/HarmonyOS-Guides/iap-access-specifications#接入限制)。

**Q：在应用市场内分发免费下载但具有应用内付费商品的应用，是否必须接入IAP Kit和商户服务？**

**A**：是否必须接入取决于应用内付费商品的类型，具体如下：

1. 数字商品（虚拟商品，如游戏道具、会员权益、虚拟货币、订阅服务等）：必须接入IAP Kit，并需开通商户服务（商户入网）。IAP Kit支持消耗型商品、非消耗型商品、自动续期订阅商品和非续期订阅商品。根据接入规范要求，禁止直接调用支付宝、微信支付等第三方支付接口处理数字商品支付，否则可能导致应用无法上架，具体可参考IAP Kit接入规范。IAP Kit支持支付宝支付和微信支付，但不能独立对接，其支付宝支付和微信支付是在华为账号-付款与账单-付款方式中添加后即可使用。
2. 实体商品或服务（如酒店预订、出行服务、充值缴费等）：应接入Payment Kit（华为支付），需接入商户服务流程，支持直连商户、平台类商户、服务商等商户模型。
