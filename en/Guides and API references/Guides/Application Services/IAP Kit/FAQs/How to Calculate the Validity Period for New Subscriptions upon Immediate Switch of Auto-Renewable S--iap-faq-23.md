---
title: "How to Calculate the Validity Period for New Subscriptions upon Immediate Switch of Auto-Renewable Subscriptions?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-faq-23
fileName: iap-faq-23
lang: en
section: "Guides and API references > Guides > Application Services > IAP Kit > FAQs"
updated: "2026-12-02 11:49:22"
---
# How to Calculate the Validity Period for New Subscriptions upon Immediate Switch of Auto-Renewable Subscriptions?

When a subscription switch (from A to B) takes effect immediately, the remaining value of the original subscription's entitlement is automatically prorated and added to the new subscription. Therefore, the new subscription's validity period is determined by adding the prorated time derived from the original subscription's remaining entitlement to the new subscription's standard cycle duration.

For example, a user first purchased Subscription A (Standard Membership, CNY20/30 days). After using it for 15 days, they switch to Subscription B (Premium Membership, CNY60/30 days) within the same subscription group. At the time of the switch, the remaining entitlement of Subscription A is automatically prorated and converted into 5 days of validity for Subscription B. Therefore, the total validity period for Subscription B after the switch is 35 days, which is the sum of the 5 days granted from the prorated remaining entitlement of Subscription A and the new subscription's standard 30-day cycle.

The timeline (MM/dd) is as follows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/BtQT4o6pSu2Iq8iOwtA0sw/en-us_image_0000002800110424.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=0535E41C06268FDD22619AE89275260AE08CAC8DF8C84D7A5B0FB4916CDFA9BB)

In the sandbox environment, the equivalent timeline (hh:mm:ss) is as follows, based on a conversion rate of 1 day in the production environment to 10 seconds in the sandbox environment:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/vO89HJxeQUi9aRaBrzci0Q/en-us_image_0000002828550319.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE3E552472C3A249F3249129DAAFA7AF3093CEB8053A6D26646561C126F24CD3)
