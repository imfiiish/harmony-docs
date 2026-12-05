---
title: "Requirements and Restrictions on IAP Kit Integration"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-access-specifications
fileName: iap-access-specifications
lang: en
section: "Guides and API references > Guides > Application Services > IAP Kit"
updated: "2026-12-02 11:48:12"
---
# Requirements and Restrictions on IAP Kit Integration

To guarantee a seamless payment process for users, Huawei has outlined specific design guidelines for IAP Kit integration into apps. To guarantee a smooth app launch, make sure to follow these guidelines. Check the UI design guidelines and integration restrictions described below.

#### UI Design Guidelines

1. The purchase screen should not show any payment method–related information, including the payment method logo or name (such as Huawei Pay, HarmonyOS Pay, and IAP). The general-purpose button names such as **Buy** and **Subscribe** are recommended. Once a user taps the **Buy** or **Subscribe** button, the app will show the checkout screen of IAP Kit for the user to complete the purchase.
2. It is recommended that the loading animation effect appear when the IAP Kit checkout screen is shown upon a product purchase request to ensure a smooth purchase process, improving user experience.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/i7DGtj-AQIuHsnmBqW-_Iw/en-us_image_0000002828670221.png?HW-CC-KV=V1&HW-CC-Date=20261205T130500Z&HW-CC-Expire=31536000000&HW-CC-Sign=3B2A47B67FCA6C0584B2E24E136A5E4C950BF0ADA4DA620585F927426C464A62)

#### Restrictions

Apps with virtual products sold must integrate IAP Kit instead of third-party payment methods such as Alipay and WeChat Pay; otherwise, the apps may fail to be launched.
