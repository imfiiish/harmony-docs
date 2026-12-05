---
title: "(Optional) Setting Necessary Parameters"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-set-necessary-parameters
fileName: iap-set-necessary-parameters
lang: en
section: "Guides and API references > Guides > Application Services > IAP Kit > Preparations > Basic Preparations"
updated: "2026-12-02 11:49:37"
---
# (Optional) Setting Necessary Parameters

#### Configuring the Address for Receiving Order/Subscription Notifications

The IAP server can send [key event notifications](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-key-event-notifications) to your app server. After a user makes a purchase, the IAP server will send a notification to the specified address in the case of a key order (consumable/non-consumable purchase) or subscription event. For details about how to set the address, please refer to [Activating the In-App Purchases Service and Configuring Event Notifications](https://developer.huawei.com/consumer/en/doc/app/parameters-0000001931995692).

#### Configuring the Key

The IAP server requires JSON Web Token (JWT) authorization for each server API request. You can use the API key downloaded from [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) to sign the token and generate a JWT to authorize the server-side API request.

For details, please refer to [Creating a Key](https://developer.huawei.com/consumer/en/doc/app/key-0000001959074877), [Downloading a Key](https://developer.huawei.com/consumer/en/doc/app/download-0000001958955101), and [Revoking a Key](https://developer.huawei.com/consumer/en/doc/app/cancel-0000001931995696) to manage the server-side key.
