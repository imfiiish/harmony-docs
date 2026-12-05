---
title: "Binding a Merchant ID to an App ID"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-binding-appid-to-merc
fileName: payment-binding-appid-to-merc
lang: en
section: "Guides and API references > Guides > Application Services > Payment Kit > Preparations"
updated: "2026-12-02 11:49:10"
---
# Binding a Merchant ID to an App ID

A merchant whose merchant ID needs to be bound to an app ID must be registered through the [Huawei Pay merchant platform](https://petalpay-merchant.cloud.huawei.com/). For details, please refer to [Registering a Merchant and Obtaining the Merchant ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-merc-regist-apply). A merchant registered by enabling the [merchant service](https://developer.huawei.com/consumer/en/doc/app/open-0000001959074873) on the [HUAWEI Developers official website](https://developer.huawei.com/consumer/en/) is not allowed to directly access Huawei Pay and bind their merchant ID to an app ID.

Subsequent payment transactions of merchants (including all merchant models) depend on the association between the merchant ID and the app ID generated during [app creation](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-create-app-0000002247955506) in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html). The merchant passes the app ID in the pre-ordering API request. Later, the merchant can view transaction report data by app in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html). After the app ID is passed, Huawei Pay checks whether the merchant ID matches the passed app ID. If they do not match, Huawei Pay directly responds with an exception. Therefore, before integrating Payment Kit, the merchant needs to bind an app ID to the merchant ID. If a merchant ID is available, apply for one first. For details, please refer to [Registering a Merchant and Obtaining the Merchant ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-merc-regist-apply).

#### Introduction

**Same entity**: The business entity information associated with the merchant ID is the same as that associated with the app ID.

**Different entities**: The business entity information associated with the merchant ID is different from that associated with the app ID.

#### App ID Binding Description

1. Currently, platform sub-merchants and special merchants cannot initiate app ID binding requests.
2. To initiate an app ID binding request with different entities, the merchant needs to communicate with the Huawei Pay side to apply for the permission to bind the app ID with different entities. (For details, please refer to [Product Enabling](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-product-configuration#scenario-1-enabling-a-product).) After obtaining the permission, the merchant can initiate app ID binding with different entities on the [Huawei Pay merchant platform](https://petalpay-merchant.cloud.huawei.com/).
3. If the business entity associated with the app ID is the same as the business entity associated with the merchant ID of a special merchant or service provider, a binding request can be directly initiated.
4. After a merchant initiates a binding request, the merchant app administrator needs to sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) to authorize the binding of the merchant ID to the app ID. (If a message indicating inconsistent business entities is displayed, refer to [here](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-faq-26).)

#### Binding for a Direct Merchant/Platform Merchant

1. Sign in to the [Huawei Pay merchant platform](https://petalpay-merchant.cloud.huawei.com/) and go to **Merchant Center** > **Product Functions** > **App ID Management** > **Add Associated App ID**.
2. After requesting app ID binding, the app administrator signs in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), selects the corresponding project, and authorizes the merchant. The operation path is as follows:
  - HarmonyOS app: **Earn** > **Payment Kit** (You can search for **Payment Kit** in **Customize menu bar** and pin it to the navigation tree.) > **PetalPayMerchant** (non-virtual category) > Merchant ID to be associated.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/07/v3/nbqd2IoaSWSjb6AXKmCRqQ/en-us_image_0000002828550447.png?HW-CC-KV=V1&HW-CC-Date=20261205T130503Z&HW-CC-Expire=31536000000&HW-CC-Sign=E91A4C6CEE5CF425D85FF7CB9B735EFCF470351B66563144228864F923F6B44B)
  - Atomic service: **Earn** > **Payment Kit** (You can search for **Payment Kit** in **Customize menu bar** and pin it to the navigation tree.) > **PetalPayMerchant** (non-virtual category) > Merchant ID to be associated.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/1ig7xaOiT_SCE2x9M4Wq8w/en-us_image_0000002828670379.png?HW-CC-KV=V1&HW-CC-Date=20261205T130503Z&HW-CC-Expire=31536000000&HW-CC-Sign=C3E0CA86DACA220D2BA3A89075E23EDA5B07AD8E5417093230D1DDC4C7290E6A)

#### Binding for a Service Provider

Binding an app ID as a service provider involves the following scenarios:

1. **Binding for a Service Provider**
  If a service provider needs to bind the app ID of its app, the service provider can directly initiate a binding request on the Huawei Pay merchant platform.
2. **Binding for a Special Merchant**
  If a special merchant needs to bind the app ID of its app, a service provider needs to initiate a request on the Huawei Pay merchant platform to invite the special merchant to bind the app ID.

#### Binding for a Service Provider

1. Sign in to the [Huawei Pay merchant platform](https://petalpay-merchant.cloud.huawei.com/) as a service provider, go to **Merchant Center** > **Product Functions** > **App ID Management**, and click the button for adding an associated app ID on the tab page displaying the app IDs bound to the service provider.
2. After requesting app ID binding, the app administrator signs in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), selects the corresponding project, and authorizes the merchant. The operation path is as follows:
  - HarmonyOS app: **Earn** > **Payment Kit** (You can search for **Payment Kit** in **Customize menu bar** and pin it to the navigation tree.) > **PetalPayMerchant** (non-virtual category) > Merchant ID to be associated.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/gjpvQnX_SJOtCEhy3Ioq0A/en-us_image_0000002828550447.png?HW-CC-KV=V1&HW-CC-Date=20261205T130503Z&HW-CC-Expire=31536000000&HW-CC-Sign=87B0A96D8738C656CA92E0D32A72757EE93185717D3BFBB6668831244D852CFE)
  - Atomic service: **Earn** > **Payment Kit** (You can search for **Payment Kit** in **Customize menu bar** and pin it to the navigation tree.) > **PetalPayMerchant** (non-virtual category) > Merchant ID to be associated.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/EcM7NJQNRcef80bz31Untg/en-us_image_0000002828670379.png?HW-CC-KV=V1&HW-CC-Date=20261205T130503Z&HW-CC-Expire=31536000000&HW-CC-Sign=15DE5550D5987019F57FA19D06AD825A7B1C328166047CA105AFAC5235273490)

#### Binding for an Invited Special Merchant

1. Sign in to the [Huawei Pay merchant platform](https://petalpay-merchant.cloud.huawei.com/) as a service provider, go to **Merchant Center** > **Product Functions** > **App ID Management**, select a special merchant from the special merchant list on the tab page displaying the app IDs bound to special merchants, and initiate an invitation to the special merchant for app ID binding.
2. Sign in to the [Huawei Pay merchant platform](https://petalpay-merchant.cloud.huawei.com/) as a special merchant, go to **Merchant Center** > **Product Functions** > **App ID Management**, select a data record in the list of app IDs bound by the service provider for the special merchant, and click **Confirm** to confirm the invitation from the service provider to bind the app ID.
3. After the special merchant confirms app ID binding, the app administrator signs in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), selects the corresponding project, and authorizes the merchant. The operation path is as follows:
  - HarmonyOS app: **Earn** > **Payment Kit** (You can search for **Payment Kit** in **Customize menu bar** and pin it to the navigation tree.) > **PetalPayMerchant** (non-virtual category) > Merchant ID to be associated.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/az0vTDIsSFKiWUI1XyOfDw/en-us_image_0000002828550447.png?HW-CC-KV=V1&HW-CC-Date=20261205T130503Z&HW-CC-Expire=31536000000&HW-CC-Sign=355182DE7C980C632F6AB4ED7A49BAB6582C3AFE33FF70CE3435BC6DBB1CBA5A)
  - Atomic service: **Earn** > **Payment Kit** (You can search for **Payment Kit** in **Customize menu bar** and pin it to the navigation tree.) > **PetalPayMerchant** (non-virtual category) > Merchant ID to be associated.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/yjhErniZSIKrybnjqFtk5g/en-us_image_0000002828670379.png?HW-CC-KV=V1&HW-CC-Date=20261205T130503Z&HW-CC-Expire=31536000000&HW-CC-Sign=0D000308ADF72F5FB8E79A7D045C389B3A4AF8C73B3AED2423BA4A4359CEBA42)
