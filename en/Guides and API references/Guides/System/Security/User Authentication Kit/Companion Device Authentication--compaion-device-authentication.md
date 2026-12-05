---
title: "Companion Device Authentication"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/compaion-device-authentication
fileName: compaion-device-authentication
lang: en
section: "Guides and API references > Guides > System > Security > User Authentication Kit"
updated: "2026-12-02 11:52:51"
---
# Companion Device Authentication

Since API version 26.0.0, the companion device authentication mode is added to the user authentication service. The user completes the authentication through the companion device.

#### Available APIs

For details about the parameters, return values, and error codes, see [@ohos.userIAM.userAuth (User Authentication)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth).

| API | Function |
| --- | --- |
| getUserAuthInstance(authParam: AuthParam, widgetParam: WidgetParam): UserAuthInstance | Obtains a **UserAuthInstance** instance for user authentication. When initiating companion device authentication, set **authType** in [AuthParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#authparam10) to [UserAuthType.COMPANION_DEVICE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#userauthtype8). |
| on(type: 'result', callback: IAuthCallback): void | Subscribes to the user authentication result. |
| off(type: 'result', callback?: IAuthCallback): void | Unsubscribes from the user authentication result. |
| start(): void | Starts user authentication. |

#### Seamless Authentication with Companion Devices

Before initiating authentication for an accompanying device, add the device on the primary device by going to **Settings** > **Biometrics & screen lock** > **Companion devices**. The process is as follows:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/c9MB_izYThSH7gQe91_zJA/en-us_image_0000002800269776.png?HW-CC-KV=V1&HW-CC-Date=20261205T130437Z&HW-CC-Expire=31536000000&HW-CC-Sign=7AA29FB76A7624E42070C204C206D0CF4E0D32C6A39F2808F136BDE11C7188BD)

**Note:**

When initiating companion device authentication, set **authType** in [AuthParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#authparam10) to [UserAuthType.COMPANION_DEVICE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#userauthtype8). Do not set this parameter together with **PIN**, **FACE**, and **FINGERPINTR**.

#### Development Preparations

1. [Request](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/prerequisites#requesting-permissions) the ohos.permission.ACCESS_BIOMETRIC permission.
2. Set [AuthParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#authparam10) (including the challenge, [UserAuthType.COMPANION_DEVICE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#userauthtype8), and [AuthTrustLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#authtrustlevel8)), configure [WidgetParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#widgetparam10), and use [getUserAuthInstance](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#userauthgetuserauthinstance10) to obtain a **UserAuthInstance** instance.
3. Call [UserAuthInstance.on('result')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#onresult10-1) to subscribe to the authentication result.
4. Use [UserAuthInstance.start](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#start10) to start authentication. The authentication result [UserAuthResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#userauthresult10) is returned through [IAuthCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#iauthcallback10). If the authentication is successful, [UserAuthType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#userauthtype8) and token information (**AuthToken**) are returned.

**Example**

Initiate a companion device authentication request at ATL2 or higher.

```
companionDeviceAuthentication() {
  try {
    const randData = getRandData();
    if (!randData) {
      return;
    }
    // Set authentication parameters.
    const authParam: userAuth.AuthParam = {
      challenge: randData,
      authType: [userAuth.UserAuthType.COMPANION_DEVICE],
      authTrustLevel: userAuth.AuthTrustLevel.ATL2,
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

#### Sample Code

- Companion Device Authentication
