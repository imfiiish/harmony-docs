---
title: "Request URL Version Problem in a Scenario-Specific Message"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-faq-8
fileName: push-faq-8
lang: en
section: "Guides and API references > Guides > Application Services > Push Kit > FAQs"
updated: "2026-12-02 11:49:19"
---
# Request URL Version Problem in a Scenario-Specific Message

In the [request body](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/push-scenariozed-api-request-struct) of a scenario-specific message, if the API request URL version is V3 (https://push-api.cloud.huawei.com/v3/[projectId]/messages:send), the message can be pushed to HarmonyOS NEXT/5.x and later versions. If the API request URL version is V2 (https://push-api.cloud.huawei.com/v2/[projectId]/messages:send), the message can be pushed only to HarmonyOS 3.x/4.x.

Use the API request URL of the **V3 version** (https://push-api.cloud.huawei.com/v3/[projectId]/messages:send) to push messages.
