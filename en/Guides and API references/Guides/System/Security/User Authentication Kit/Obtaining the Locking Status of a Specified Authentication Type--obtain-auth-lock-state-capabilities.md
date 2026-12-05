---
title: "Obtaining the Locking Status of a Specified Authentication Type"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/obtain-auth-lock-state-capabilities
fileName: obtain-auth-lock-state-capabilities
lang: en
section: "Guides and API references > Guides > System > Security > User Authentication Kit"
updated: "2026-12-02 11:52:50"
---
# Obtaining the Locking Status of a Specified Authentication Type

From API version 22, you can obtain the locking status of a specified authentication type, the number of remaining authentication attempts, or the remaining authentication locking time based on the following development guide.

#### Available APIs

For details about the parameters, return values, and error codes, see [userAuth.getAuthLockState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#userauthgetauthlockstate22).

| API | Description |
| --- | --- |
| getAuthLockState(authType: UserAuthType): Promise<AuthLockState> | Obtains the locking status of a specified authentication type to determine whether authentication can be initiated. |

#### How to Develop

1. Check that the application has the ohos.permission.ACCESS_BIOMETRIC permission. For details about how to request permissions, see [Requesting Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/prerequisites#requesting-permissions).
2. Specify an authentication type ([UserAuthType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#userauthtype8)) and call the [getAuthLockState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#userauthgetauthlockstate22) API to query the authentication locking status.

Example: Obtain the authentication locking status of the PIN authentication type.

```
async obtainingAuthLockState() : Promise<string> {
  try {
    Logger.info(`get auth lock state start`);
    const authLockState : userAuth.AuthLockState = await userAuth.getAuthLockState(userAuth.UserAuthType.PIN);
    if (authLockState.isLocked && authLockState.lockoutDuration === userAuth.PERMANENT_LOCKOUT_DURATION) {
      Logger.info('the authentication of given authType is permanent locked.');
    }
    const authLockStateContent : string = JSON.stringify(authLockState);
    Logger.info('get auth lock state successfully.');
    return authLockStateContent;
  } catch (error) {
    const errorMessage : string = `get auth lock state failed, err code is : ${error?.code}, err message is : ${error?.message}`;
    Logger.error(errorMessage);
    return errorMessage;
  }
}
```

#### Sample Code

- You can refer to the User Authentication Service sample code.
