---
title: "Starting the App Selection Page"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-start-app-picker
fileName: screentimeguard-start-app-picker
lang: en
section: "Guides and API references > Guides > Application Services > Screen Time Guard Kit > App Selection Page"
updated: "2026-12-02 11:48:48"
---
# Starting the App Selection Page

#### Use Cases

In scenarios where guard strategies need to be set for specific apps, the screen time guard app can call the API for starting the app selection page, allowing users to select target apps. Once the users submit their selection, the API returns the tokens of the selected apps. Then the screen time guard app can set guard strategies for these apps based on the received tokens.

#### User Experience Design

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/31/v3/XYDjSWsaRAuFjGH6upZKpQ/en-us_image_0000002800110642.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=316F2241BF28DA92860739A4B54CB1B775661B2D634E2E55A2CFA998E181993A)

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7c/v3/W9S-trgdS4Kmyo8JaABItg/en-us_image_0000002828550535.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=1562425713413D1B42FD657984741B6414B6310A55C95A2917AF9E7894101A46)

The process is as follows:

1. Your app calls the API for starting the app selection page. Then, Digital Balance is started to check whether your app has obtained the required permission and user authorization.
2. If the required permission or user authorization is not available, Digital Balance returns an error code. If the required permission and user authorization have been obtained, Digital Balance displays the app selection page and pre-selects the corresponding apps based on the input app tokens.
3. The app selection page converts the apps selected by the user into a token list and sends it to your app.

#### API Description

The following table describes the API for launching the app selection page.

| API | Description |
| --- | --- |
| [startAppPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-app-picker#startapppicker)(context: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context), appSelection: [guardService.AppInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#appinfo)): Promise<string[]> | Starts the app selection page. |

1. To ensure proper basic system functionality, apps such as Phone, Clock, Contacts, Settings, and Youth mode will not be displayed in the app selection list.
2. To ensure clear guard logic, the app that initiates the guard and the authorized screen time guard apps will not be displayed in the app selection list.

#### Prerequisites

To launch the app selection page, you need to request user authorization first. For details, please refer to [Requesting User Authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-request-user-auth).

#### Development Procedure

1. Import required modules.
  ```
  import { appPicker } from '@kit.ScreenTimeGuardKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Call **startAppPicker** to start the app selection page.
  ```
  private async getAppTokens(selectedAppTokens: string[]): Promise<string[]> {
    try {
      let newSelectedAppTokens: string[] =
        await appPicker.startAppPicker(this.getUIContext().getHostContext(), { appTokens: selectedAppTokens });
      return newSelectedAppTokens;
    } catch(error) {
      let err: BusinessError = error as BusinessError;
      hilog.error(0x0000, 'GuardService',
        `startAppPicker fail, errCode is ${err.code}, errMessage is ${err.message}`);
      return selectedAppTokens;
    }
  }
  ```
