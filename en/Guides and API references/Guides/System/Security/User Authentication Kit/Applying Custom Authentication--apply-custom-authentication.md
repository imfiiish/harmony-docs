---
title: "Applying Custom Authentication"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/apply-custom-authentication
fileName: apply-custom-authentication
lang: en
section: "Guides and API references > Guides > System > Security > User Authentication Kit"
updated: "2026-12-02 11:52:50"
---
# Applying Custom Authentication

If the biometric authentication fails and the user taps the navigation button for a custom authentication, the unified user authentication framework will terminate the system authentication process and instruct the caller to launch the custom authentication page.

For example, if the facial or fingerprint authentication provided by the system fails in a payment process, the user can switch to the password authentication defined by the device vendor.

Since payment password authentication is not a system authentication capability, the application must provide explicit navigation button information, for example, **Use Payment Password**, when initiating authentication. This ensures that a **Use Payment Password** button is displayed on the authentication page.

When the user taps this button, the application that initiates the custom authentication request will receive a special authentication result returned by the user authentication framework, indicating that the system authentication process is ended and prompting the application to launch its custom authentication page. As a result, the payment password authentication page customized by the service is displayed.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/eeqdk-54QSKf3W-aWQxfsw/en-us_image_0000002800269778.png?HW-CC-KV=V1&HW-CC-Date=20261205T130437Z&HW-CC-Expire=31536000000&HW-CC-Sign=099841B382658DCDA284DF6C441439A2288B81D1DE7DF48550DB0035A380A3DC)

As shown in the following figure, the selected area is the **WidgetParam.navigationButtonText** field. You can configure this field to guide users to switch from biometric authentication to the service password authentication customized by the application.

The lock screen password authentication and custom authentication are mutually exclusive.

| Authentication Type | Switch to Custom Authentication (√ indicates supported, x indicates not supported) |
| --- | --- |
| Lock screen password authentication | x |
| Facial authentication | √ |
| Fingerprint authentication | √ |
| Facial + fingerprint authentication18+ | √ |
| Face + lock screen password authentication | x |
| Fingerprint + lock screen password authentication | x |
| Face + fingerprint + lock screen password authentication | x |

#### Development Example

For details about how to initiate the authentication request in the transition to a custom authentication, see [initiating authentication](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/start-authentication). Ensure that the **widgetParam** parameter passed in must contain **navigationButtonText**.

This example only shows how to configure the UI and select the custom authentication UI. You need to add the code for launching the custom authentication page at the commented line in the example.

```
handleCustomAuthResult(userAuthInstance: userAuth.UserAuthInstance, exampleNumber: number) {
  // ...
    userAuthInstance.on('result', {
      onResult: (result: userAuth.UserAuthResult) => {
        // ...
          Logger.info('userAuthInstance callback');
          // ...
          if (result.result == userAuth.UserAuthResultCode.CANCELED_FROM_WIDGET ||
            result.result == userAuth.UserAuthResultCode.NOT_ENROLLED) {
            // You need to implement the process of launching the custom authentication page.
            // ...
          }
          // ...
      }
    });
    // Start authentication.
    userAuthInstance.start();
    Logger.info('auth start successfully.');
    // ...
}

/*
 * apply-custom-authentication.md
 * This example shows how to configure the page and switch to the custom authorizer page. You need to implement the pages to be started and the corresponding pages.
 * */
applyingCustomAuthentication() {
  try {
    const randData = getRandData();
    if (!randData) {
      return;
    }
    const authParam: userAuth.AuthParam = {
      challenge: randData,
      authType: [userAuth.UserAuthType.FACE],
      authTrustLevel: userAuth.AuthTrustLevel.ATL3,
    };
    // Configure custom authentication and set the text on the navigation button.
    const widgetParam: userAuth.WidgetParam = {
      title: resourceToString($r('app.string.title')),
      navigationButtonText: resourceToString($r('app.string.navigationButtonText'))
    };
    // Obtain an authentication object.
    const userAuthInstance = userAuth.getUserAuthInstance(authParam, widgetParam);
    Logger.info('get userAuth instance successfully.');
    // Subscribe to the authentication result.
    this.handleCustomAuthResult(userAuthInstance, ResultIndex.CUSTOMIZE);
  } catch (error) {
    const err: BusinessError = error as BusinessError;
    Logger.error(`auth failed, code is ${err?.code}, message is ${err?.message}`);
  }
}
```

#### Sample Code

- You can refer to the User Authentication Service sample code.
