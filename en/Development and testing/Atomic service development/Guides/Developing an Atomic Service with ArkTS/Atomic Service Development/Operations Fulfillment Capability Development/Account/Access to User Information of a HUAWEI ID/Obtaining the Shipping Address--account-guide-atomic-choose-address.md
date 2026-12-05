---
title: "Obtaining the Shipping Address"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-choose-address
fileName: account-guide-atomic-choose-address
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Operations Fulfillment Capability Development > Account > Access to User Information of a HUAWEI ID"
updated: "2026-11-19 02:50:29"
---
# Obtaining the Shipping Address

#### Use Cases

When an atomic service needs to obtain a user's shipping address, you can use the [Shipping Address Selection Button](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-button-ship-to) to guide the user to add or select a shipping address.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/cahZ58RCSnaOqQ89Qlnf9A/en-us_image_0000002816146933.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=25E4D0B53B523FE4EBC889A7C8012E27EF02F23D6CFD69F5FEB1946CD28E8FF7)

#### Constraints

Shipping addresses and associated mobile numbers must be from the Chinese mainland only.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/3XdY6oGoQja-iznVIoyvsQ/en-us_image_0000002787187408.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=D8BEE0BB27E8A95B6048F5ECE9BE560B375AE6DB7448DE954E9C3CF2BDC9AF24)

Process description:

1. An atomic service calls the **Button** component of Scenario Fusion Kit and sets **openType** to **CHOOSE_ADDRESS**. This will bring up the shipping address management screen.
2. The user can add a shipping address or select an existing one on the shipping address management screen. After the user confirms the operation, the added or selected shipping address is returned to the atomic service.

#### Prerequisites

Before coding, make sure that the following preparations are complete:

1. Request necessary scopes. If the scopes are not requested, calling the API for obtaining the shipping address will result in error 1008100005.

If you have configured signing information and added a fingerprint before requesting necessary scopes, you will need to [request a debug profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-debug-profile-0000002248181278) and [manually configure signing information](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-manual) again.

1. Configure signing information, add a fingerprint, and configure the client ID. If these configurations are not complete, calling the API for obtaining the shipping address will result in error 1008100004.

#### Development Procedure

Complete your development by referring to [Shipping Address Selection Button](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-button-ship-to) in the Scenario Fusion Kit development guide.
