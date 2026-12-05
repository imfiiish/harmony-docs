---
title: "How to Detect Authentication Failure During Fingerprint Login"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/faqs-useriam-get-auth-result
fileName: faqs-useriam-get-auth-result
lang: en
section: "Guides and API references > Guides > System > Security > User Authentication Kit > User Authentication Kit FAQs"
updated: "2026-12-02 11:53:05"
---
# How to Detect Authentication Failure During Fingerprint Login

#### Symptom

After five consecutive fingerprint verification failures, error code 12500003 is returned and the authentication is locked. As a result, it is difficult to accurately determine whether the maximum number of failed attempts has been reached, preventing the fingerprint login feature from being automatically disabled.

#### Context

- The **userAuth** module provides APIs for user authentication, which applies to scenarios such as device unlocking, payment, and application login.
- The [start](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#start10) API is used to start the authentication process. This API requires the **ohos.permission.ACCESS_BIOMETRIC** permission.
- The [on('authTip')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#onauthtip20) API can be used to subscribe to the [intermediate authentication status](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#userauthtipcode20), for example, authentication failure or temporary freezing (after five consecutive comparison failures).

#### Solution

1. Enroll your fingerprint in the phone settings to complete the fingerprint verification setup.
2. [Request](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/prerequisites#requesting-permissions) the ohos.permission.ACCESS_BIOMETRIC permission.
3. [Check whether authentication is supported](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/obtain-supported-authentication-capabilities#how-to-develop). Provide a proper message to users based on the [error code](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-useriam).
4. Subscribe to the authentication [intermediate status](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#onauthtip20) and [result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#onresult10-1), start authentication, and perform corresponding processing based on the returned intermediate status and result.
