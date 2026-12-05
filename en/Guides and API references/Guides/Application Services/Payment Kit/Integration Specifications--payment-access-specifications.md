---
title: "Integration Specifications"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-access-specifications
fileName: payment-access-specifications
lang: en
section: "Guides and API references > Guides > Application Services > Payment Kit"
updated: "2026-12-02 11:48:15"
---
# Integration Specifications

To ensure a good payment experience for users, Payment Kit has formulated related integration specifications (non-mandatory) for developers to follow.

#### Payment Method Display

1. Use the payment company name **Petalpay (Shenzhen) Co., Ltd.**.
2. Use **Huawei Pay** for payment method description. (If internationalization is required based on the system language, process the payment method description accordingly.)
3. Huawei Pay provides iconic design specifications to ensure a consistent visual experience for users when they use Huawei Pay. For details about the design specifications, please refer to the [Huawei Pay design specifications](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/huaweipay-0000002054558905).
4. You can click [here](https://developer.huawei.com/consumer/en/design/resource/) to download Huawei Pay logo resources.

#### Payment Experience Requirements

1. It is recommended that the Huawei Pay checkout screen be directly displayed on the order or payment screen of your app. Redirecting users to a blank screen to launch the checkout screen is not recommended.
2. When the e-CNY payment entry is displayed on the merchant checkout screen, it must be at the same level as other payment apps. It is recommended that the e-CNY payment entry not be hidden or displayed on the checkout screen only when certain conditions are met. A reference is as follows.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/VeF7anhtTyyxtFzVscMVtA/en-us_image_0000002800110548.png?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=BF0041C860AF8961C78E29B49D0BB39C0927E31DCBB56075BB931E2532181519)
