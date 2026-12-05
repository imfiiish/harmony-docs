---
title: "Obtaining Enrolled Credential Status"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/obtain-enrolled-state-capabilities
fileName: obtain-enrolled-state-capabilities
lang: en
section: "Guides and API references > Guides > System > Security > User Authentication Kit"
updated: "2026-12-02 11:52:50"
---
# Obtaining Enrolled Credential Status

Use **getEnrolledState()** to obtain the change in the credentials (face, fingerprint, and password) enrolled by a user.

#### Available APIs

For details about the parameters, return values, and error codes, see [userAuth.getEnrolledState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#userauthgetenrolledstate12).

| API | Description |
| --- | --- |
| getEnrolledState(authType : UserAuthType): EnrolledState | Obtains the status of the enrolled credentials based on the specified authentication type. |

#### How to Develop

1. Check that the application has the ohos.permission.ACCESS_BIOMETRIC permission. For details about how to request permissions, see [Requesting Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/prerequisites#requesting-permissions).
2. Specify the authentication type ([UserAuthType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#userauthtype8)) and call [getEnrolledState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#userauthgetenrolledstate12) to obtain the status of the credentials enrolled by the user.

Example: Obtain information about the credentials enrolled for facial authentication.

```
obtainingEnrolledCredentialInformation() {
  try {
    let enrolledState = userAuth.getEnrolledState(userAuth.UserAuthType.FACE);
    Logger.info('get current enrolled state successfully');
    return enrolledState.credentialDigest;
  } catch (error) {
    const err: BusinessError = error as BusinessError;
    Logger.error(`get current enrolled state failed, Code is ${err?.code}, message is ${err?.message}`);
    return false;
  }
}
```

#### Sample Code

- You can refer to the User Authentication Service sample code.
