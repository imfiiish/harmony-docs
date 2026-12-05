---
title: "Launching the Permitted App Redirect Page"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-start-app-form
fileName: screentimeguard-start-app-form
lang: en
section: "Guides and API references > Guides > Application Services > Screen Time Guard Kit > App Selection Page"
updated: "2026-12-02 11:48:56"
---
# Launching the Permitted App Redirect Page

#### Use Cases

Starting from version 6.0.2(22), the function of launching the permitted app redirect page is supported. To allow users to quickly access permitted apps when guard strategies are active, you can call the **startAppForm** API to launch the app redirect page. This page displays the app list based on the permitted app tokens passed in the API parameter. Users can launch an app with a single tap.

#### User Experience Design

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/xX-P1uebRYSo3AK-Er39ow/en-us_image_0000002828670467.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=ED92FFD7F2C249782CF28834BA5A1ADD715FD7A1A3FDD453AA375815328A6EE5)

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/XgOwGIyiRnChutfIqidHiA/en-us_image_0000002800270578.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=BBA84C27306682EEB9EE6E2E35986B3B14AA4440220328B62C2E652673955E7F)

The process is as follows:

1. Your app calls the API for launching the permitted app redirect page. Then, Digital Balance is started to check whether your app has obtained the required permission and user authorization.
2. If the required permission or user authorization is not available, Digital Balance returns an error code. If the required permission and user authorization have been obtained, Digital Balance obtains the app information based on the passed tokens, checks whether to display trusted apps, and then displays the app list form.
3. A user clicks an app on the redirect page to launch the app.

#### API Description

The following table describes the API for launching the permitted app redirect page.

| API | Description |
| --- | --- |
| [startAppForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-app-picker#startappform)(context: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context), appSelection: [guardService.AppInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#appinfo), appSubTitle: string, displayTrustApp: boolean): Promise<void> | Launches the permitted app redirect page. |

#### Prerequisites

To launch the permitted app redirect page, you need to request user authorization first. For details, please refer to [Requesting User Authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-request-user-auth).

#### Development Procedure

1. Import required modules.
  ```
  import { appPicker } from '@kit.ScreenTimeGuardKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Call **startAppForm** to launch the permitted app redirect page.
  ```
  private async jumpToOtherApp(selectedAppTokens: string[], subtitle: string): Promise<void> {
    try {
      // appTokens indicates the token array of the apps to be displayed on the permitted app redirect page. You can obtain the token array via the startAppPicker API.
      // subtitle indicates the subtitle of the permitted app redirect page. Set it based on the service requirements.
      await appPicker.startAppForm(
        this.getUIContext().getHostContext(), { appTokens: selectedAppTokens }, subtitle, true);
    } catch(error) {
      let err: BusinessError = error as BusinessError;
      hilog.error(0x0000, 'GuardService',
        `startAppForm fail, errCode is ${err.code}, errMessage is ${err.message}`);
    }
  }
  ```
