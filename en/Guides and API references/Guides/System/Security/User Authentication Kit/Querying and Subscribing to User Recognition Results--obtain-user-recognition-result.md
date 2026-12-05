---
title: "Querying and Subscribing to User Recognition Results"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/obtain-user-recognition-result
fileName: obtain-user-recognition-result
lang: en
section: "Guides and API references > Guides > System > Security > User Authentication Kit"
updated: "2026-12-02 11:52:51"
---
# Querying and Subscribing to User Recognition Results

Starting from API version 26.0.1, the system supports user identification. The system continuously identifies the current user. Applications can query the latest identification result or subscribe to changes in the identification result to determine whether the current user matches the logged-in system user.

#### Interface Description

For details about parameters, return values, error codes, and other descriptions, see [UserRecognitionMgr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#userrecognitionmgr).

| Interface Name | Description |
| --- | --- |
| getUserRecognitionMgr(): UserRecognitionMgr \| null | Obtains a UserRecognitionMgr instance for querying and subscribing to user identification results. |
| getUserRecognitionResult(): Promise<UserRecognitionResult> | Obtains the latest user identification result. |
| onUserRecognitionChange(callback: UserRecognitionResultCallback): void | Subscribes to user identification result change events. |
| offUserRecognitionChange(callback?: UserRecognitionResultCallback): void | Unsubscribes from user identification result change events. |

#### Development Procedure

1. [Request the permission](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/prerequisites#requesting-permissions): ohos.permission.ACCESS_USER_PASSIVE_RECOGNITION.
  The permission is granted in system_grant mode. You only need to declare it in module.json5.
2. Call [getUserRecognitionMgr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#userauthgetuserrecognitionmgr) to obtain an instance.
3. Call [getUserRecognitionResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#getuserrecognitionresult) to obtain the latest identification result, or call [onUserRecognitionChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#onuserrecognitionchange) to subscribe to change events.

```
async obtainingUserRecognitionResult(): Promise<string> {
  try {
    // Obtain the instance.
    let mgr = userAuth.getUserRecognitionMgr();
    if (!mgr) {
      Logger.error('the device does not support user recognition.');
      return 'the device does not support user recognition.';
    }
    // Obtain the latest identification result.
    let result = await mgr.getUserRecognitionResult();
    Logger.info(`status: ${result.status}, userId: ${result.userId}`);
    // Subscribe to identification result changes.
    let callback: userAuth.UserRecognitionResultCallback = (recognitionResult: userAuth.UserRecognitionResult) => {
      Logger.info(`status: ${recognitionResult.status}, userId: ${recognitionResult.userId}`);
    };
    mgr.onUserRecognitionChange(callback);
    // Unsubscribe.
    mgr.offUserRecognitionChange(callback);
    return `status: ${result.status}, userId: ${result.userId}`;
  } catch (error) {
    const err: BusinessError = error as BusinessError;
    const errMessage: string = `getUserRecognitionResult failed, Code: ${err?.code}, message: ${err?.message}`;
    Logger.error(errMessage);
    return errMessage;
  }
}
```

#### Sample Code

- You can refer to the User Authentication Service sample code.
