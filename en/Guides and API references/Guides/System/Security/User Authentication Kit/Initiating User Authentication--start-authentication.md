---
title: "Initiating User Authentication"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/start-authentication
fileName: start-authentication
lang: en
section: "Guides and API references > Guides > System > Security > User Authentication Kit"
updated: "2026-12-02 11:52:47"
---
# Initiating User Authentication

A user authentication is required before an application accesses a critical functionality or sensitive data. This topic walks you through the process.

#### Available APIs

For details about the parameters, return values, and error codes, see [userAuth.getUserAuthInstance](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#userauthgetuserauthinstance10).

| API | Description |
| --- | --- |
| getUserAuthInstance(authParam: AuthParam, widgetParam: WidgetParam): UserAuthInstance | Obtains the **UserAuthInstance** object to perform user identity authentication and support the use of the [unified user authentication widget](#unified-user-authentication-widget-introduction). |
| on(type: 'result', callback: IAuthCallback): void | Subscribes to the user authentication result. |
| off(type: 'result', callback?: IAuthCallback): void | Unsubscribes from the user authentication result. |
| start(): void | Starts user authentication. |

#### Unified User Authentication Widget Introduction

The system provides a unified user authentication widget, which stands out with following features:

- The user authentication widget identifies and authenticates user information and returns the authentication result to the application. The overall process is secure and controllable.
- The widget comes with a unified UI component style to elevate user experience.

The following figure shows the style of the user authentication widget, which can be set via the [WidgetParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#widgetparam10) parameter.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8b/v3/QJeGLASXTF6wqQMrbP6ZeQ/en-us_image_0000002828669663.png?HW-CC-KV=V1&HW-CC-Date=20261205T130437Z&HW-CC-Expire=31536000000&HW-CC-Sign=A2D355E6AB9819064DE951FDD6C7C6C9848E1CFEC7A66ED4F434A3589851C9E9)

- ①: Title (**WidgetParam.title**) of the user authentication page, which cannot be empty or exceed 500 characters. You are advised to set the title to the authentication purpose, for example, payment and application login.
- If biometric authentication fails, a button is displayed. The user can tap the button to switch to another authentication type (**AuthParam.authType**).
  If you need to [switch to custom authentication](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/apply-custom-authentication), you need to configure the text (**WidgetParam.navigationButtonText**) displayed on the navigation key. The maximum length is 60 characters. It can be configured only in single fingerprint or facial authentication scenarios in API versions 10 to 17. Since API version 18, it can also be configured in the combined fingerprint and facial authentication.

The user authentication widget supports the following types of authentication:

- Lock screen password authentication.
- Facial authentication.
- Fingerprint authentication.
- Facial + lock screen password authentication.
- Fingerprint + lock screen password authentication.
- Facial + fingerprint + lock screen password authentication.
- Facial authentication + custom navigation button.
- Fingerprint authentication + custom navigation button.
- Starting from API version 18, facial + fingerprint + custom navigation button authentication is supported.

#### How to Develop

1. Check that the application has the ohos.permission.ACCESS_BIOMETRIC permission. For details about how to request permissions, see [Requesting Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/prerequisites#requesting-permissions).
2. Set [AuthParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#authparam10) (including the challenge, [UserAuthType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#userauthtype8), and [AuthTrustLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#authtrustlevel8)), configure [WidgetParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#widgetparam10), and use [getUserAuthInstance](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#userauthgetuserauthinstance10) to obtain a **UserAuthInstance** instance.
3. Call [UserAuthInstance.on('result')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#onresult10-1) to subscribe to the authentication result.
4. Use [UserAuthInstance.start](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#start10) to start authentication. The authentication result [UserAuthResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#userauthresult10) is returned through [IAuthCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#iauthcallback10). If the authentication is successful, [UserAuthType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#userauthtype8) and token information (**AuthToken**) are returned.

**Example 1**

Initiate face recognition + fingerprint + lock screen password authentication at ATL3 or higher.

```
initiatingUserAuthentication1() {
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
    };
    // Set the authentication page.
    const widgetParam: userAuth.WidgetParam = {
      title: resourceToString($r('app.string.title')),
    };
    // Obtain an authentication object.
    const userAuthInstance = userAuth.getUserAuthInstance(authParam, widgetParam);
    Logger.info('get userAuth instance successfully.');
    // Subscribe to the authentication result.
    userAuthInstance.on('result', {
      onResult: (result: userAuth.UserAuthResult) => {
        try {
          Logger.info('userAuthInstance callback.');
          this.result[ResultIndex.EXAMPLE_1] = (`${result.result}`);
          // Unsubscribe from the authentication result if required.
          userAuthInstance.off('result');
        } catch (error) {
          const err: BusinessError = error as BusinessError;
          Logger.error(`onResult failed, code: ${err?.code}, Message: ${err?.message}`);
        }
      }
    });
    // Start authentication.
    userAuthInstance.start();
    Logger.info('auth start successfully.');
  } catch (error) {
    const err: BusinessError = error as BusinessError;
    Logger.error(`auth failed, code is ${err?.code}, message is ${err?.message}`);
  }
}
```

**Example 2**

Initiate user authentication (trusted authentication level ≥ ATL3), using face recognition + authentication type-related validation + reuse of the maximum valid duration for device unlock, and then retrieve the authentication result.

```
initiatingUserAuthentication2() {
  // Set authentication parameters.
  let reuseUnlockResult: userAuth.ReuseUnlockResult = {
    reuseMode: userAuth.ReuseMode.AUTH_TYPE_RELEVANT,
    reuseDuration: userAuth.MAX_ALLOWABLE_REUSE_DURATION,
  };
  try {
    const randData = getRandData();
    if (!randData) {
      return;
    }
    const authParam: userAuth.AuthParam = {
      challenge: randData,
      authType: [userAuth.UserAuthType.PIN, userAuth.UserAuthType.FACE, userAuth.UserAuthType.FINGERPRINT],
      authTrustLevel: userAuth.AuthTrustLevel.ATL3,
      reuseUnlockResult: reuseUnlockResult,
    };
    // Set the authentication page.
    const widgetParam: userAuth.WidgetParam = {
      title: resourceToString($r('app.string.title')),
    };
    // Obtain an authentication object.
    const userAuthInstance = userAuth.getUserAuthInstance(authParam, widgetParam);
    Logger.info('get userAuth instance successfully.');
    // Subscribe to the authentication result.
    userAuthInstance.on('result', {
      onResult: (result: userAuth.UserAuthResult) => {
        try {
          Logger.info('userAuthInstance callback.');
          this.result[ResultIndex.EXAMPLE_2] = (`${result.result}`);
          // Unsubscribe from the authentication result if required.
          userAuthInstance.off('result');
        } catch (error) {
          const err: BusinessError = error as BusinessError;
          Logger.error(`onResult failed, code: ${err?.code}, Message: ${err?.message}`);
        }
      }
    });
    // Start authentication.
    userAuthInstance.start();
    Logger.info('auth start successfully.');
  } catch (error) {
    const err: BusinessError = error as BusinessError;
    Logger.error(`auth failed, code is ${err?.code}, message is ${err?.message}`);
  }
}
```

**Example 3**

Initiate user authentication (trusted authentication level ≥ ATL3), using face authentication + authentication type-related validation + reuse of the maximum valid duration for any application authentication, and then retrieve the authentication result.

```
initiatingUserAuthentication3() {
  // Set authentication parameters.
  let reuseUnlockResult: userAuth.ReuseUnlockResult = {
    reuseMode: userAuth.ReuseMode.CALLER_IRRELEVANT_AUTH_TYPE_RELEVANT,
    reuseDuration: userAuth.MAX_ALLOWABLE_REUSE_DURATION,
  };
  try {
    const randData = getRandData();
    if (!randData) {
      return;
    }
    const authParam: userAuth.AuthParam = {
      challenge: randData,
      authType: [userAuth.UserAuthType.PIN, userAuth.UserAuthType.FACE, userAuth.UserAuthType.FINGERPRINT],
      authTrustLevel: userAuth.AuthTrustLevel.ATL3,
      reuseUnlockResult: reuseUnlockResult,
    };
    // Set the authentication page.
    const widgetParam: userAuth.WidgetParam = {
      title: resourceToString($r('app.string.title')),
    };
    // Obtain an authentication object.
    const userAuthInstance = userAuth.getUserAuthInstance(authParam, widgetParam);
    Logger.info('get userAuth instance successfully.');
    // Subscribe to the authentication result.
    userAuthInstance.on('result', {
      onResult: (result: userAuth.UserAuthResult) => {
        try {
          Logger.info('userAuthInstance callback.');
          this.result[ResultIndex.EXAMPLE_3] = (`${result.result}`);
          // Unsubscribe from the authentication result if required.
          userAuthInstance.off('result');
        } catch (error) {
          const err: BusinessError = error as BusinessError;
          Logger.error(`onResult failed, code: ${err?.code}, Message: ${err?.message}`);
        }
      }
    });
    // Start authentication.
    userAuthInstance.start();
    Logger.info('auth start successfully.');
  } catch (error) {
    const err: BusinessError = error as BusinessError;
    Logger.error(`auth failed, code is ${err?.code}, message is ${err?.message}`);
  }
}
```

**Example 4**

Start the user authentication widget in application modal dialog mode.

On PCs/2-in-1 devices, if an application initiates authentication in application modal dialog mode (that is, a valid **uiContext** is passed when [widgetParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#widgetparam10) is configured), and if other dialogs need to be displayed after the authentication result is received, the application should obtain the flag message for releasing the widget dialog first, and subscribe to the widget release message (**authTipInfo.tipCode = UserAuthTipCode.WIDGET_RELEASED**) through the [on('authTip')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#onauthtip20) API.

```
initiatingUserAuthentication4() {
  // Set authentication parameters.
  try {
    const randData = getRandData();
    if (!randData) {
      return;
    }
    const authParam: userAuth.AuthParam = {
      challenge: randData,
      authType: [userAuth.UserAuthType.PIN, userAuth.UserAuthType.FACE, userAuth.UserAuthType.FINGERPRINT],
      authTrustLevel: userAuth.AuthTrustLevel.ATL3,
    };
    // Set the authentication page.
    const widgetParam: userAuth.WidgetParam = {
      title: resourceToString($r('app.string.title')),
      uiContext: this.getUIContext().getHostContext()
    };
    // Obtain an authentication object.
    const userAuthInstance = userAuth.getUserAuthInstance(authParam, widgetParam);
    Logger.info('get userAuth instance successfully.');
    // Subscribe to the authentication result.
    userAuthInstance.on('result', {
      onResult: (result: userAuth.UserAuthResult) => {
        try {
          Logger.info('userAuthInstance callback.');
          this.result[ResultIndex.EXAMPLE_4] = (`${result.result}`);
          // Unsubscribe from the authentication result if required.
          userAuthInstance.off('result');
        } catch (error) {
          const err: BusinessError = error as BusinessError;
          Logger.error(`onResult failed, code: ${err?.code}, Message: ${err?.message}`);
        }
      }
    });
    // Start authentication.
    userAuthInstance.start();
    Logger.info('auth start successfully.');
  } catch (error) {
    const err: BusinessError = error as BusinessError;
    Logger.error(`auth failed, code is ${err?.code}, message is ${err?.message}`);
  }
}
```

#### Sample Code

- You can refer to the User Authentication Service sample code.
