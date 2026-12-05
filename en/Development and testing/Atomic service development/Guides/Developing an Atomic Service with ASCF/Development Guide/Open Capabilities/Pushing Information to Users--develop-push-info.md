---
title: "Pushing Information to Users"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/develop-push-info
fileName: develop-push-info
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > Development Guide > Open Capabilities"
updated: "2026-11-19 02:50:14"
---
# Pushing Information to Users

You can use Push Kit to push information to users.

#### Preparations

Before using the message service, you need to enable Push Kit. For details, please refer to [Preparations](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/push-as-prepare).

#### Pushing Service Notifications

#### Initiating an Account-based Subscription Request

1. Before development, ensure that you have completed the configurations specified in [Preparations](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/push-as-prepare), [enable service notifications, and select a subscription template](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/push-as-service-noti).
2. Call the **has.requestSubscribeMessage** method to initiate message subscription.
  ```
  has.requestSubscribeMessage({
    tmplIds: ['xxx'],
    success: (res) => {
      console.info('requestSubscribeMessage success', res);
    },
    fail: (err) => {
      console.error('requestSubscribeMessage fail', err);
    },
    complete: (res) => {
      console.info('requestSubscribeMessage complete', res);
    }
  });
  ```

#### Pushing Account-based Subscription Messages

When a user agrees to subscribe to messages, the atomic service can push messages based on the account. For details, please refer to [Pushing Account-based Subscription Notifications](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/push-as-send-sub-noti).

#### Pushing Service Updates

Pushing service updates is a business-to-customer (B2C) messaging capability provided for you. You can leverage it to deliver updates to users at key order milestones, so users stay informed about their order status.

You can obtain the unique code for pushing service updates in either of the following ways:

- After a user launches the Huawei Pay checkout screen in your atomic service for payment, you can send a service notification to the user using the payment order ID as the code value.
- Since ASCF runtime version 1.0.20, you can obtain code through the frontend button component.

The development procedure is basically the same as that for [pushing account-based service updates](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/push-as-timeline) in an ArkTS atomic service.

#### Obtaining code Through the Frontend button Component

This capability is supported since the ASCF runtime version 1.0.20. Before using it, you need to apply for the atomic service update message permission by referring to [Applying for the Permission](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/push-as-timeline#section592010820304).

You need to set the open-type attribute of the button component that triggers the service to liveActivity and set the activity-type attribute to the corresponding sub-scenario ID (for details, please refer to [Service Updates Scenario Templates](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/push-as-timeline#section442012142311)). When a user taps the button, if the service update authorization code is successfully obtained, code will be returned through the bindcreateliveactivity callback. If the authorization code fails to be obtained, the error message will be returned through the binderror callback.

This code is unique to the service process. You must use this code to push service status updates to the corresponding user.

The system verifies the **button** component for compliance, including whether the user is misled to tap the button or whether the button is irrelevant to the message card to be activated. Therefore, proper use of the button component is required.

**Sample code**

```
<!--HXML file-->
<button open-type="liveActivity" activity-type="100050001" bindcreateliveactivity="onLiveActivityCreate">Obtain the service update authorization code</button>
```

```
// JavaScript file
Page({
  onLiveActivityCreate(evt) {
    console.info(`Obtained service authorization code successfully: code=${evt.detail.code}`);
  }
});
```
