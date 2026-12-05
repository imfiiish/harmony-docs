---
title: "Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/wallet-transport-overview
fileName: wallet-transport-overview
lang: en
section: "Guides and API references > Guides > Application Services > Wallet Kit > Transportation Card"
updated: "2026-12-02 11:48:37"
---
# Overview

The transportation card service in Wallet Kit provides the open capabilities for activating, topping up, updating, and deleting transportation cards. Because transportation cards are issued by transportation card companies, your app must complete the following steps to implement these functions:

1. Connect to payment service providers (such as Huawei Pay, WeChat Pay, Alipay, and UnionPay) to complete order payment for card activation and top up.
2. Obtain the approval from transportation card companies and connect your server to their systems to apply for services corresponding to the preceding functions.

The open capabilities of the transportation card service are available only to **invited apps**.

#### Architecture

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/e5lMdzftQyq70bpafaYMPA/en-us_image_0000002800270616.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=C6C1E31F769544D4C1CD558071E14C6FEFA674D06F696238C2766DF36ECB740F)

- Roles:

**Your app**: your client app, which delivers user experience, including card activation, card information display, and card top-up, update, and deletion.

**Your server**: your service server, which processes card activation, top-up, and management requests from your client app, and delivers the corresponding tasks to the SP TSM system of the transportation card company. In addition, your server needs to connect to payment service providers to complete order payment for card activation and top-up.

**Payment service provider**: completes order payment.

**SP TSM**: TSM system of a transportation card company, which generates commands for card activation, top-up, and management.

**Wallet app**: implements Wallet Kit APIs. It delivers the SP TSM commands for card activation, top-up, and management to the data security chipset.

**Wallet server**: connects to the SP TSM system to obtain the commands for card activation, top-up, and management.

- API Description

| API | Call Direction | Description |
| --- | --- | --- |
| IF1 | Your app -> Wallet app | Wallet Kit APIs, including the card status and information query API, card activation condition check API, card activation API, top-up API, card update API, and card deletion API. |
| IF2 | Your app -> Your server | Initiates card activation, top-up, update, and deletion requests to your service server. |
| IF3 | Your server -> Payment service provider | Completes order payment for card activation and top-up. |
| IF4 | Your server -> SP TSM | Submits card activation, top-up, update, and deletion requests to the SP TSM system of a transportation card company. |
| IF5 | Wallet server -> SP TSM | Obtains service requests for card activation, top-up, update, and deletion and the commands for implementing these service functions from the SP TSM system of a transportation card company. |
