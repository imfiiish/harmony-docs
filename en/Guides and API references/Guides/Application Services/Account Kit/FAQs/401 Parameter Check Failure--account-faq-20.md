---
title: "401 Parameter Check Failure"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-20
fileName: account-faq-20
lang: en
section: "Guides and API references > Guides > Application Services > Account Kit > FAQs"
updated: "2026-12-02 11:49:21"
---
# 401 Parameter Check Failure

**Symptom**

Error code 401 is reported upon an API call, indicating a parameter check failure.

**Possible causes**

1. A mandatory parameter is not passed.
2. Incorrect parameter type. (Type Error)
3. Incorrect number of parameters. (Argument Count Error)
4. Null is passed to a parameter that requires a value. (Null Argument Error)
5. Incorrect parameter format. (Format Error)
6. The parameter value is out of the valid range. (Value Range Error)
7. The **client_id** parameter is incorrectly set.
8. When the app is running on a HarmonyOS version earlier than HarmonyOS 6.0.0(20), automatic signing is used rather than manual signing.

**Solution**

1. Ensure that the mandatory parameters are passed, the parameter types are correct, and the parameter values meet the requirements.
2. Check whether the value of **client_id** in the **module.json5** file of the module whose **module type** is **entry** is correct. For details, please refer to [Configuring the Client ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-client-id).
3. When the app is running on a HarmonyOS version earlier than HarmonyOS 6.0.0(20), configure signing using the manual signing method. For details, please refer to [Configuring Signing Information and Adding a Fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-sign-fingerprints).
