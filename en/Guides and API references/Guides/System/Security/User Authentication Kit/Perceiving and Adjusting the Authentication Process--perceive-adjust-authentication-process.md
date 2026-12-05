---
title: "Perceiving and Adjusting the Authentication Process"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/perceive-adjust-authentication-process
fileName: perceive-adjust-authentication-process
lang: en
section: "Guides and API references > Guides > System > Security > User Authentication Kit"
updated: "2026-12-02 11:52:49"
---
# Perceiving and Adjusting the Authentication Process

From API version 20, you can adjust and perceive the authentication process using related APIs.

Adjusting the authentication process: When initiating authentication, the application can control whether to skip the disabled biometric authentication by using the **skipLockedBiometricAuth** property of the [AuthParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#authparam10) parameter.

Perceiving the authentication process: The application registers a callback through the [on('authTip')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#onauthtip20) API to obtain the tips for starting and exiting the widget, as well as each user authentication failure result. The correct sequence is as follows: Register a callback through **on**, and then initiate authentication through [start](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#start10). The callback can receive information only after the authentication is successfully initiated.

#### Available APIs

For details about the parameters, return values, and error codes, see [@ohos.userIAM.userAuth (User Authentication)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth).

| API | Feature Description |
| --- | --- |
| AuthParam | User authentication parameters, including the challenge value, authentication type list, and authentication level. You can use the **skipLockedBiometricAuth** parameter to determine whether to skip the disabled biometric authentication. **true**: When biometric authentication is frozen, the system automatically skips the countdown page and directly switches to another authentication mode. **false** (default): The countdown page is not skipped. |
| on(type: 'authTip', callback: AuthTipCallback): void | Subscribes to authentication tips. |
| off(type: 'authTip', callback?: AuthTipCallback): void | Unsubscribe from authentication tips. |

#### How to Develop

1. Check that the application has the ohos.permission.ACCESS_BIOMETRIC permission. For details about how to request permissions, see [Requesting Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/prerequisites#requesting-permissions).
2. Set [AuthParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#authparam10) (including the challenge, [UserAuthType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#userauthtype8), and [AuthTrustLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#authtrustlevel8)), configure [WidgetParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#widgetparam10), and use [getUserAuthInstance](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#userauthgetuserauthinstance10) to obtain a **UserAuthInstance** instance.
3. Call [UserAuthInstance.on('authTip')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#onauthtip20) to subscribe to the authentication tips.
4. Call [UserAuthInstance.start](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#start10) to initiate authentication. The [AuthTipCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#authtipcallback20) callback returns the intermediate authentication status [AuthTipInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#authtipinfo20).
5. After the authentication is successful, call [UserAuthInstance.off('authTip')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#offauthtip20) to unsubscribe from the authentication tips.

The following code snippet shows how to skip the disabled biometric authentication and subscribe to the authentication information:

```
perceiveAndAdjustAuthentication() {
  try {
    const randData = getRandData();
    if (!randData) {
      return;
    }
    // Set authentication parameters.
    const authParam: userAuth.AuthParam = {
      challenge: randData,
      authType: [userAuth.UserAuthType.PIN, userAuth.UserAuthType.FACE, userAuth.UserAuthType.FINGERPRINT],
      authTrustLevel: userAuth.AuthTrustLevel.ATL3,
      skipLockedBiometricAuth: true
    };
    // Set the authentication page.
    const widgetParam: userAuth.WidgetParam = {
      title: resourceToString($r('app.string.title')),
    };
    // Obtain an authentication object.
    const userAuthInstance = userAuth.getUserAuthInstance(authParam, widgetParam);
    Logger.info('get userAuth instance successfully.');
    // Subscribe to authentication tips.
    userAuthInstance.on('authTip', (authTipInfo: userAuth.AuthTipInfo) => {
      try {
        Logger.info('userAuthInstance callback.');
        this.result[ResultIndex.PERCEIVE_ADJUST] = (`${authTipInfo.tipType}`);
      } catch (error) {
        const err: BusinessError = error as BusinessError;
        Logger.error(`onAuthTip failed, code: ${err?.code}, Message: ${err?.message}`);
      }
    });
    // Start user authentication.
    userAuthInstance.start();
    // ...
      // Unsubscribe from authentication tips.
      userAuthInstance.off('authTip');
      Logger.info('off authTip successfully.');
      // Cancel the authentication.
      userAuthInstance.cancel();
      Logger.info('auth cancel successfully.');
      // ...
  } catch (error) {
    const err: BusinessError = error as BusinessError;
    Logger.error(`auth failed, code is ${err?.code as number}, message is ${err?.message}`);
  }
}
```

#### Sample Code

- You can refer to the User Authentication Service sample code.
