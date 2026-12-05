---
title: "What Should I Do If the Checkout Screen Displays an Error Message Indicating Service Unavailability and Asking Me to Try Again Later?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-faq-11
fileName: payment-faq-11
lang: en
section: "Guides and API references > Guides > Application Services > Payment Kit > FAQs"
updated: "2026-12-02 11:49:20"
---
# What Should I Do If the Checkout Screen Displays an Error Message Indicating Service Unavailability and Asking Me to Try Again Later?

1. Verify that the network is normal.
2. Verify that the format and field values (such as **merc_no**, **app_id**, and **auth_id**) of input parameter [orderStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-model#orderstr) are correct, and that **auth_id** belongs to **merc_no** (that is, the public/private key pair matches the merchant).
3. Verify that the app has been registered in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and that the local debug signing certificate is downloaded from [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html).
4. Verify that the value of **app_id** passed in [orderStr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-model#orderstr) is the same as the [app ID of the app created in AppGallery Connect](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-appinfo-0000001100014694). (If the checkout screen can be opened properly when the **app_id** field is not passed in **orderStr**, check whether **app_id** during transferring is correct.)
5. Use **hdc hilog > **Log path to capture run logs and analyze the error based on the [error code](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-payment) and logs.
