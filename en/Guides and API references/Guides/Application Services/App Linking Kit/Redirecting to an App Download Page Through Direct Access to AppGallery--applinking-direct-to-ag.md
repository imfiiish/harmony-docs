---
title: "Redirecting to an App Download Page Through Direct Access to AppGallery"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/applinking-direct-to-ag
fileName: applinking-direct-to-ag
lang: en
section: "Guides and API references > Guides > Application Services > App Linking Kit"
updated: "2026-12-02 11:48:18"
---
# Redirecting to an App Download Page Through Direct Access to AppGallery

#### Use Cases

The capability of direct access to AppGallery is supported since API version 5.0.3(15).

After configuring the app link based on App Linking, you can create a link to the app download page on AppGallery. Tapping the passed app link will redirect users to the specified in-app content if the app is installed, or the app download page on AppGallery if it is not installed.

#### Mechanisms

#### Link Effectiveness Mechanism

A direct link to AppGallery does not take effect immediately. Generally, it takes 24 hours to become effective. However, in some cases, it might take 48 hours.

#### Prerequisites

1. The target app has been [configured with a link based on App Linking](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-linking-startupapp).
2. The target HarmonyOS app must have been released. For details, please refer to [Releasing a HarmonyOS App](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-app-0000002271695230).

#### Constraints

- Only app links that pass the domain verification of App Linking are supported. For details, please refer to [Creating an Associated Website Domain Name for Your App in AppGallery Connect](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-linking-startupapp#creating-an-associated-website-domain-name-for-your-app-in-appgallery-connect).
- The following services support the capability of direct access to AppGallery: Huawei Share, Tap to Transfer, MeeTime, and other services that support the **UIAbilityContext.openLink()** API.
- The following services do not support the capability currently: browser and code scanning (The capability is under planning for code scanning and will take effect automatically after rollout. No adaptation is required.).

#### Development Procedure

1. Configure the capability of direct access to AppGallery.
  1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and click **Development and services**.
  2. Click the project to which the target app belongs.
  3. In the navigation tree, choose **Grow** > **App Linking** > **App Link**. On the page displayed, click **Configure direct link** in the **Operation** column.
    A direct link to AppGallery can be configured only when the release status of the [associated website domain name created in AppGallery Connect](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-linking-startupapp#creating-an-associated-website-domain-name-for-your-app-in-appgallery-connect) is **Successful**.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/Lly-sMN5RluBnR2dD7IhAg/en-us_image_0000002828670135.png?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=F7243B3627F4F3477678325E2DA95615E51156A809E82C7F996A59E92141D57E)
  4. On the configuration page, select a released app associated with the domain name from the **Associated app** drop-down list to configure a direct link to AppGallery for the app.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/yumvp_YuTvqjgV49W3wWVw/en-us_image_0000002800270244.png?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=69A1D6280564222042BC1933642A2FBFD6A4C8A0E7C75A57003BBF705A3D5D47)
    - You can click **Add app** to configure direct links to AppGallery for multiple apps. No additional apps can be added if all released apps associated with the domain name are configured with a link to AppGallery.
    - You can configure **Direct link** based on the following rules.
      | Path | Matching Rule |
      | --- | --- |
      | path | Exact matching |
      | pathStartWith | Prefix matching |
      | pathRegex | Regular expression matching |
      - If **path**, **pathStartWith**, and **pathRegex** are all not configured when you [configure the associated website domain name in the module.json5 file](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-linking-startupapp#configuring-the-associated-website-domain-name-in-the-modulejson5-file), one of the following matching rules must be configured:
        **pathRegex**: matching path **.**
        **path**: Enter a path for exact matching. The path cannot start with a slash (/), or contain double slashes (//) or duplicate dots (..). Valid characters include letters (a–z and A–Z), digits (0–9), slashes (/), dots (.), underscores (_), and hyphens (-).
      - (Not recommended) If **pathRegex** is set to **.** when you [configure the associated website domain name in the module.json5 file](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-linking-startupapp#configuring-the-associated-website-domain-name-in-the-modulejson5-file), the following matching rules can be configured here:
        **pathRegex**: matching path **.**
        **path**: Enter a path for exact matching. The path cannot start with a slash (/), or contain double slashes (//) or duplicate dots (..). Valid characters include letters (a–z and A–Z), digits (0–9), slashes (/), dots (.), underscores (_), and hyphens (-).
      - In other scenarios, you need to configure the path matching rules based on those set when you [configure the associated website domain name in the module.json5 file](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-linking-startupapp#configuring-the-associated-website-domain-name-in-the-modulejson5-file).
    - You can click **Delete link** to delete a direct link to the download page of the app on AppGallery.
  5. After the configuration is complete, click **Release** on the top of the page, and the **App links** page is displayed.
    If the value of **AppGallery direct link configured** is **Yes**, as shown in the following figure, the link is successfully configured.
    After the link is configured, it takes 24 to 48 hours for the link to take effect. Please wait patiently.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/Qfuof6Y-QcmNE9Lz0fxbdg/en-us_image_0000002800110312.png?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=305C3E1283FC94D11B1FCB3C61925CD98D82682FC589314EB425CD7FE7E60855)
2. Verify the effect of app launch.
  - Method 1: Save the direct link to AppGallery in the memo and tap the link to check whether the app redirection is proper.
  - Method 2: Call the **UIAbilityContext.openLink()** API.
    1. The caller app calls the [UIAbilityContext.openLink()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#openlink12) API, with **appLinkingOnly** set to **false** or not set. This ensures that the target app is started in the method of preferentially opening the app in App Linking mode.
      1. Add the **GlobalContext.ets** file to the **entry/src/main/ets/common** directory to implement the APIs for initializing and obtaining the app context.
        ```
        import { common } from '@kit.AbilityKit';
        
        export class GlobalContext {
          private static context: common.UIAbilityContext;
        
          public static initContext(context: common.UIAbilityContext): void {
            GlobalContext.context = context;
          }
        
          public static getContext(): common.UIAbilityContext {
            return GlobalContext.context;
          }
        }
        ```
      2. Import **GlobalContext** to the **entry/src/main/ets/entryability/EntryAbility.ets** file and use **GlobalContext.initContext(this.context)** in the **onCreate** method to initialize the global app context.
      3. In the **entry/src/main/ets/pages/Index.ets** file, call the [UIAbilityContext.openLink()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#openlink12) API to configure the redirection link.
        ```
        import { BusinessError } from '@kit.BasicServicesKit';
        import { hilog } from '@kit.PerformanceAnalysisKit';
        import { GlobalContext } from '../common/GlobalContext';
        // ...
        
        @Entry
        @Component
        struct Index {
          // ...
        
          build() {
            // ...
              Button('start link market', { type: ButtonType.Capsule, stateEffect: true })
                .width('100%')
                .height(40)
                .margin({ top: '20vp' })
                .onClick(() => {
                  let context = GlobalContext.getContext();
                  let link: string = 'https://www.example.com/product?pageName=productDetail';
                  context.openLink(link, { appLinkingOnly: false })
                    .then(() => {
                      hilog.info(0x0000, 'testTag', `Succeeded in opening link.`);
                    })
                    .catch((error: BusinessError) => {
                      hilog.error(0x0000, 'testTag', `Failed to open link, code: ${error.code}, message: ${error.message}`);
                    })
                })
              // ...
          }
        
          // ...
        }
        ```
    2. Install the caller app and tap the redirection button in the app.
      The target app is not installed. If a matching app is available, tapping the link will redirect to the app download page on AppGallery. If no app matches, the system attempts to access the app content in a browser.
    3. Install the target app and tap the redirection button in the caller app to directly open the target app.

#### FAQs

#### If the target app is not installed, will the app download page on AppGallery be displayed when ArkWeb is used to start the target app?

If the system browser or ArkWeb is used to start a target app that is not installed, the app download page on AppGallery will not be displayed. You need to implement the redirection to AppGallery based on your service requirements. For details, please refer to [Redirecting from an ArkWeb Page to a Specified App](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/navigating-between-web-and-apps#redirecting-from-an-arkweb-page-to-a-specified-app) in Redirection and Launching Between Web Pages and Apps.

#### How many path rules (path, pathStartWith, or pathRegex) can be configured for a direct link to AppGallery?

Each app supports only one path rule.
