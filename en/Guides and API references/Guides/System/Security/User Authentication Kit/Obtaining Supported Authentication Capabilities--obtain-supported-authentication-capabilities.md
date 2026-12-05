---
title: "Obtaining Supported Authentication Capabilities"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/obtain-supported-authentication-capabilities
fileName: obtain-supported-authentication-capabilities
lang: en
section: "Guides and API references > Guides > System > Security > User Authentication Kit"
updated: "2026-12-02 11:52:45"
---
# Obtaining Supported Authentication Capabilities

Different devices support different authentication capabilities (facial authentication, fingerprint authentication, and password authentication). Before you start coding, obtain the authentication capabilities supported by the target device.

#### Available APIs

For details about the parameters, return values, and error codes, see [userAuth.getAvailableStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#userauthgetavailablestatus9).

| API | Description |
| --- | --- |
| getAvailableStatus(authType : UserAuthType, authTrustLevel : AuthTrustLevel): void | Checks whether the specified authentication type and authentication trust level are supported by the device. |

#### How to Develop

1. [Request](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/prerequisites#requesting-permissions) the ohos.permission.ACCESS_BIOMETRIC permission.
2. Call [getAvailableStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#userauthgetavailablestatus9) to check whether the device supports the specified authentication type ([UserAuthType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#userauthtype8)) and authentication trust level ([AuthTrustLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#authtrustlevel8)).
  For details about the authentication trust levels, see [Principles for Classifying Biometric Authentication Trust Levels](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/user-authentication-overview#principles-for-classifying-biometric-authentication-trust-levels).

Example: Check whether the device supports facial authentication of ATL3 or higher.

```
obtainingSupported() {
  try {
    // Check whether the specified authentication capabilities are supported.
    userAuth.getAvailableStatus(userAuth.UserAuthType.FACE, userAuth.AuthTrustLevel.ATL3);
    Logger.info('current auth trust level is supported');
    return true;
  } catch (error) {
    const err: BusinessError = error as BusinessError;
    Logger.error(`current auth trust level is not supported, code is ${err?.code}, message is ${err?.message}`);
    return false;
  }
}
```

#### Sample Code

- You can refer to the User Authentication Service sample code.
