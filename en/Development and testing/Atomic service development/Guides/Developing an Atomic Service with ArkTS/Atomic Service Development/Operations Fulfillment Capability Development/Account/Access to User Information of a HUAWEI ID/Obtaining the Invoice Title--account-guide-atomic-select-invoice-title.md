---
title: "Obtaining the Invoice Title"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-select-invoice-title
fileName: account-guide-atomic-select-invoice-title
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Operations Fulfillment Capability Development > Account > Access to User Information of a HUAWEI ID"
updated: "2026-11-19 02:50:30"
---
# Obtaining the Invoice Title

#### Use Cases

When your atomic service needs to obtain a user's invoice title, it can use the [invoice title selection button](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-button-invoice-title) to help the user access the invoice title selection screen to select or manage invoice titles.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/Pw_p3ogiSg-yJgy141Ribg/en-us_image_0000002787027462.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=EF9F66811536C0C9DBFE25F6C48CC57FF826D62BBBEAFC2DF9F075E43C267CCE)

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/g3l8m8uhTZGIBfMggovhDQ/en-us_image_0000002816266857.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=FCC6D1B6BB0F3AE687B895E1E09336833D639FAFCB73F3AB9C498B591C25B821)

Process description:

1. An atomic service calls the **Button** component of Scenario Fusion Kit and sets **openType** to **CHOOSE_INVOICE_TITLE**. This will bring up the invoice title management screen.
2. The user can select an invoice title on this screen or go to the invoice title management screen to add a new invoice title. Tapping the confirm button will close the invoice title selection screen and return the selected invoice title.

#### Prerequisites

Before coding, make sure that you have [configured signing information and added a fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-atomic-sign-fingerprints) and also [set the client ID](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-atomic-client-id). No scopes need to be requested for this scenario.

#### Development Procedure

Complete your development by referring to [Invoice Title Selection Button](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-button-invoice-title) in the Scenario Fusion Kit development guide.
