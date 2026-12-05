---
title: "How to Exchange User Data Between HarmonyOS APK Apps and HarmonyOS NEXT Apps in the One-Tap Sign-In Scenario?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-7
fileName: account-faq-7
lang: en
section: "Guides and API references > Guides > Application Services > Account Kit > FAQs"
updated: "2026-12-02 11:49:17"
---
# How to Exchange User Data Between HarmonyOS APK Apps and HarmonyOS NEXT Apps in the One-Tap Sign-In Scenario?

Devices are upgraded from HarmonyOS 3.x/4.x to HarmonyOS NEXT/5.0.x or later.

1. For a HarmonyOS APK app that uses the OpenID to associate user data, switch to use the UnionID for user data association after the app changes to a HarmonyOS NEXT app. For details, please refer to [Obtaining the UnionID Through the OpenID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-unionid).
2. For a HarmonyOS APK app that uses the UnionID to associate user data, after the app changes to a HarmonyOS NEXT/5.0.x app and in the scenario where a mobile number is obtained for one-tap sign-in using a HUAWEI ID, the UnionID and mobile number need to be associated with user information. In this way, data can be exchanged between one-tap sign-in using the HUAWEI ID and sign-in using the mobile number. Check [Scenario Design](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-phone-unionid-login#scenario-design) for the detailed process.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/2NfyLQ0uRoe7BCtyf1KsPQ/en-us_image_0000002828670103.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=DAE12DB7A92B46AC868051A39C41E17B646B8E9501098CE9E8D992F197352C2F)
