---
title: "Third-Party Payment Troubleshooting"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-third-party-faq
fileName: payment-third-party-faq
lang: en
section: "Guides and API references > Guides > Application Services > Payment Kit > Unified Checkout Integration > Launching the Third-Party Checkout Screen"
updated: "2026-12-02 11:49:36"
---
# Third-Party Payment Troubleshooting

#### What Can I Do If the User Stays in WeChat and Not Redirected to My App After H5 Payment Using WeChat and the User Needs to Manually Go Back to My App?

For details about the page to be called back after the payment is complete, please refer to [here](https://pay.weixin.qq.com/doc/v2/merchant/4011936869).

Currently, when WeChat Pay is launched through a deep link, the user may stay on the WeChat payment screen after the payment is successful and cannot be automatically redirected back to the app. You can use the [API-based launch mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-launch-third-party-payment-sdk) to launch the third-party checkout screen. After the payment is successful, WeChat Pay can be automatically closed and the user can be redirected back to the app.
