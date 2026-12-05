---
title: "About Digital Products"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-iap-product
fileName: store-iap-product
lang: en
section: "Guides and API references > Guides > Application Services > AppGallery Kit > Digital Product Service > Configuring Digital Products"
updated: "2026-12-02 11:49:24"
---
# About Digital Products

The digital product service provides apps that have integrated IAP Kit with functions such as [displaying digital products](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-iap-distribute-query), [purchasing digital products](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-iap-distribute-purchase), and [delivering digital products](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-iap-distribute-delivering).

#### Digital Product Types

| **Product Type** | **Description** | **Example** |
| --- | --- | --- |
| Consumable | Product designed for one-time use, becoming unusable after its first use. | In-game currency and items, in-app coupons, and in-app credits |
| Non-consumable | Product that is purchased once and does not expire or decrease with use. | Extra game levels in a game or permanent membership of an app |
| Auto-renewable subscription | Value-added functions or content available to users in a specified period of time after being purchased. The subscriptions automatically renew on a recurring basis until users decide to cancel. | Time-limited membership of an app, such as a monthly video membership |
| Non-renewing subscription | Value-added functions or content available to users in a limited period of time. Subscriptions to these functions or content are not automatically renewed. | One-year access to live game content after subscription |

#### Digital Product Purchase Scenarios

People can use in-app purchases to buy either consumables or non-consumables by making a one-time payment. You can choose to offer consumables, non-consumables, or both, depending on your requirements.

Users gain access to value-added app functions or content for a set duration upon purchasing an auto-renewable subscription. At the end of a billing cycle, the subscription will automatically renew for the next cycle unless the user cancels it.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9/v3/EnSDWKVzQneoQRxY8qLkQg/en-us_image_0000002828670109.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=3272553CCB773C3C28F3B7E547DDE13D22E26DFB85F84C934D6CE9CEDF4D2803)

#### Configuring Auto-renewable Subscriptions

Auto-renewable subscriptions are managed and maintained by subscription groups. Before creating an auto-renewable subscription, create a subscription group and specify the subscription group to which the subscription belongs. A subscription group comprises auto-renewable subscriptions of the same type, but only one subscription within the group can be active at the same time. For an active subscription, your app needs to grant entitlements to the user. Such a mechanism provides you with a convenient way to easily manage products with slight differences in their functions.

The billing cycle of an auto-renewable subscription can be 1 week, 30 days, 31 days, 1 month, 2 months, 3 months, 6 months, or 12 months. To set the billing cycle, please refer to [Configuring Digital Products](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-iap-product-agc).

#### Subscription Statuses and Changes

A subscription has the following statuses.

| Status | Description |
| --- | --- |
| Renewable | The subscription is active and its services are available. Billing will happen as expected for the next renewal. |
| Expiring | A user has canceled a subscription, but they still have access to the subscription until the end of the current billing cycle. When the billing cycle ends, no more renewals will be incurred and the user will lose access to the subscription. |
| Expired | The subscription has expired and relevant services are unavailable. The possible causes may be as follows: The fee deduction fails in the latest renewal, the user cancels the subscription, the user does not agree to the price increase, or the fee deduction account is abnormal. Expired subscriptions have a retention period of up to 180 days. During this period, users cannot access the services associated with the auto-renewable subscription. However, they can regain access to these services by resuming their subscriptions. |
| To take effect | The subscription has not become active. Users are not entitled to access the services of the auto-renewable subscription. If a user switches between subscriptions within a subscription group and selects a subscription that will take effect at the next renewal, the new subscription enters the to-take-effect state and will become active only after the original subscription expires. After the subscription switch is completed, the original subscription enters the expiring state, and the new subscription enters the to-take-effect state. The start time of the new subscription is shown on the subscription editing page of the original auto-renewable subscription. |

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/UIrlNLLZQIi-6IUzs5kKrQ/en-us_image_0000002800270218.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=322AF3FC4C8F23DE82A44F296A928520B1EBFE11A4E05C39F7DA04692770829D)

After a user successfully purchases an auto-renewable subscription, the subscription will enter the renewable state. The subscription status will change when the following operations are performed:

- Unsubscribing: Cancel an auto-renewable subscription. After a subscription is canceled, the user retains access to it until the end of the current billing cycle.
- Resuming a subscription: A user can resume an expiring or expired subscription to regain access to it.
- Switching between subscriptions: Switch between different auto-renewable subscriptions in the same subscription group. The new subscription can:
  - Take effect immediately (without a retention period for the original subscription): The remaining value of the original subscription will be converted into additional days for the new subscription, extending the validity period of the new subscription. This happens in the following scenarios:
    - Subscription upgrade: The new subscription has a higher tier than the original subscription.
    - The new subscription has the same tier and also the same billing cycle as the original subscription.
  - Take effect later: The original subscription is set to the expiring state and the new subscription is set to the to-take-effect state. The new subscription will be charged and take effect on the date the original subscription expires. This happens in the following scenarios:
    - Subscription downgrade: The new subscription has a lower tier than the original subscription.
    - The new subscription has the same tier as the original subscription, but they have different billing cycles.

#### Subscription Management by Users

The digital product service provides apps that support in-app subscriptions with the capability of [redirecting users to the subscription page or the subscription details page](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapshowmanagedsubscriptions). This allows users to manage their subscriptions, such as viewing, canceling, switching, and resuming subscriptions.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/bSsbx15TQai8cdsj6t64wA/en-us_image_0000002800110286.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=8925FDB484696C001C12B903B231C71B4DBF61E1D8A89B58F3FAA0413252F953)

#### Renewal Processing

The renewal price for a subscription (including the original price, the price after any increases, and the price after any decreases) will be determined 10 days before the renewal date. For an auto-renewable subscription with a billing cycle of one week, the price for the next renewal is confirmed immediately after the current renewal is successful. If the price is adjusted after it is confirmed, the next renewal will still be billed at the original price, and the renewal after that will be billed at the new price.

24 hours before the end of a billing cycle, the digital product server will attempt to charge the user to renew their auto-renewable subscription. If the charge fails, the digital product server will retry the charge within a certain period to resume the subscription.

If a subscription becomes inactive due to failed billing, the system will automatically retry the billing for up to 60 days.

#### Special Offers

To make auto-renewable subscriptions more attractive, the following two methods of promotion are available:

**Introductory offers for new users:**

- Discounted price: Users who purchase a subscription can enjoy a lower price for a set period of time. After this period ends, they will be charged the standard price.
- Free trial: Users can enjoy the service for free during an initial period. After the trial period ends, they will be charged.

**Introductory offer rules:**

1. A user is entitled to only one introductory offer in each subscription group. If multiple products within a subscription group provide introductory offers, the user can only enjoy the first introductory offer they encounter in that group when switching between products. Switching to other products in the same group will not grant additional introductory offers.
2. An introductory offer can be triggered by new subscriptions, resumed subscriptions, or subscription switches. The only restriction is that a user can enjoy only one introductory offer in a subscription group.

**Promotional offers for custom user groups:**

You can tailor promotional activities to specific user groups and regions. Before a purchase is made, your app can retrieve promotional information for a particular product. This information is then passed to IAP Kit and displayed to the user during the purchase process.

**Promotional offer rules:**

- When a user qualifies for both a promotional offer for custom user groups and an introductory offer, the promotional offer takes priority.
- If a user has enjoyed a promotional offer for custom user groups in the past, the user is still qualified to enjoy an introductory offer.
- There is no limit on the number of times that a user enjoys promotional offers for custom user groups.

To set special offers, please refer to [Configuring Digital Products](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-iap-product-agc).

#### Modifying Auto-renewable Subscriptions

#### Adjusting the Price of an Auto-renewable Subscription

You can raise or lower the price of an auto-renewable subscription. Check [Modifying a Single Product > Auto-renewable Subscriptions](https://developer.huawei.com/consumer/en/doc/app/revise-renewal-0000001959074893) for the detailed operations.

- Lowering a price: This adjustment takes effect upon the next renewal of a subscription and is effective for all subscribers, including both existing and new ones.
- Raising a price: You can raise the price of an auto-renewable subscription in either of the following ways:
  - Retain the original price for existing subscribers and apply the new price to new subscribers.
  - Apply the new price to existing subscribers. The digital product server will notify existing subscribers of the new price and the date when they will be billed at the new price. The notification will be sent 10 days before the next billing date. If the price adjustment occurs within 10 days before the upcoming billing date, the digital product server will renew the subscription for one more cycle at the original price, and then notify existing subscribers of the new price 10 days before the following billing date. However, there are still some other limitations:
    - The new price of an auto-renewable subscription applies to existing subscribers only after they agree to it. If a user does not agree to the new price, the subscription will not renew until the user agrees to the price increase.
    - After a price increase takes effect, you cannot cancel it. You can, however, make another adjustment to lower the price. For users who have canceled their subscriptions due to a price increase, they must subscribe again if they want to continue using the service.
    - If the subscription price is adjusted while the user is still in a promotional period, the first renewal after the promotional period will be billed at the original price. The new price will apply starting from the following renewal, and all subsequent renewals will follow the rules described above.

#### Removing an Auto-renewable Subscription

It is necessary to consider the impact on users when you plan to remove certain auto-renewable subscriptions.

Before finally stopping providing services for a subscription, you first need to remove the subscription to prevent new users from subscribing. It is recommended that the time to remove an auto-renewable subscription be aligned with its billing cycle. For example, if an auto-renewable subscription is renewed on a monthly basis, remove the subscription one month before you stop providing services so that users can experience the services of a complete subscription period before the subscription finally ends its services and will not be charged on the next billing date. Similarly, for a subscription that renews on a weekly basis, remove the subscription seven days in advance, and for a subscription that renews every six months, remove the subscription six months in advance. The same rule applies to all other subscriptions. When you remove an auto-renewable subscription, users will receive a notification about the termination of the subscription.

#### Receiving Notifications About Key Subscription Events

If you have specified the address for receiving key subscription events when applying for IAP Kit in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), the digital product server will call the relevant API to send notifications to your server when key subscription events occur. For details, please refer to [Key Event Notifications](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-key-event-notifications). Here are some key events:

- A user successfully makes a subscription for the first time.
- An expired subscription is resumed automatically after a successful auto-renewal.
- A user proactively renews an expired auto-renewable subscription.
- A user downgrades or crossgrades between auto-renewable subscriptions. The change will take effect at the next renewal date.
- A user upgrades or crossgrades between auto-renewable subscriptions. The change takes effect immediately.
- A user proactively cancels or your app cancels an auto-renewable subscription. In this scenario, the user can still access the services, but no more renewal will happen after this cycle ends.
- An auto-renewable subscription is successfully renewed.
- An expired auto-renewable subscription enters the account retention period.
- The renewal time for a subscription has been moved to a later time.
- The renewal time for a subscription has been moved to an earlier time.

If your server returns a failure response (that is, the HTTP status code in the response is not **200**), the notification about the key event will be periodically resent to your server. It is recommended that your server return a success response immediately after receiving the notification, to avoid constantly receiving messages.
