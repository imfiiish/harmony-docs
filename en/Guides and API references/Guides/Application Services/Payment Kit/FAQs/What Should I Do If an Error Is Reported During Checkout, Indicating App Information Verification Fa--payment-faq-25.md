---
title: "What Should I Do If an Error Is Reported During Checkout, Indicating App Information Verification Failure and Asking Me to Contact the Merchant?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-faq-25
fileName: payment-faq-25
lang: en
section: "Guides and API references > Guides > Application Services > Payment Kit > FAQs"
updated: "2026-12-02 11:49:22"
---
# What Should I Do If an Error Is Reported During Checkout, Indicating App Information Verification Failure and Asking Me to Contact the Merchant?

1. Verify that the network is normal.
2. Verify that [the app attributes are configured](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-config-app-identity-info#configuring-app-attributes) and check whether the app ID configuration is adjusted.
3. Verify that the signing certificate for local debugging is manually signed and downloaded from [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html). For details, please refer to [Signing Your App/Atomic Service Manually](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-manual). After downloading the certificate, open the debug profile (.p7b) file and search for the **app-identifier** field. If the value is different from **appId** passed in the pre-ordering request or **orderStr**, the generated certificate is incorrect. In this case, you need to generate a new certificate and configure it again.
4. Verify that the public key fingerprint has been added. For details, please refer to [Adding a Public Key Fingerprint](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview#optional-adding-a-public-key-fingerprint).
5. Verify that parameters such as **merc_no**, **app_id**, and **auth_id** in **orderStr** are correct and that **merc_no** matches **auth_id**.
6. In the service provider mode, when a merchant app or atomic service is switched to launch the checkout screen, the value of **app_id** needs to be changed to the app ID of the merchant and transferred through the **subAppId** field in the [pre-ordering API for platform merchants/service providers](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-agent-prepay).
7. Use **hdc hilog > **Log path to capture run logs and analyze the error based on the error code and logs.
