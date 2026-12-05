---
title: "Redirection for Social Sharing"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/social-sharing-redirection
fileName: social-sharing-redirection
lang: en
section: "Guides and API references > Guides > Application Framework > Ability Kit > Application Redirection > Typical Scenarios of Inter-App Redirection"
updated: "2026-12-02 11:50:20"
---
# Redirection for Social Sharing

#### Introduction

With the development of social networking and mobile apps, users are increasingly accustomed to quickly sharing articles, products, or activities through social platforms, and expect invited friends to be able to access the target content with just one click. To meet this requirement, the system provides the [App Linking](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-linking-startup) technology to implement efficient, secure, and excellent social sharing redirection.

Use cases:

- A user shares an article, product, or activity page with a friend in a social app. After the friend taps the link, the details page of the target app is automatically displayed.
- If the friend has not installed the target app, they will be redirected to AppGallery to install the app. After the installation, the target content page will be displayed when they open the app for the first time.
- If you do not want to force users to install the app, you can redirect them to a web page in the browser, where they can directly access the content. You can also guide them to install the app for a more complete experience.

#### Typical Scenarios

App Linking supports three typical redirection scenarios and intelligently routes users based on their device status.

#### Scenario 1: Target App Installed

When a user taps the shared link, the system directly opens the target app and displays the content details page, without the need to go through the browser. This one-tap access greatly improves the convenience and conversion rate.

#### Scenario 2: Target App Not Installed, with Direct Access to AppGallery Configured

If the user has not installed the target app and you have configured the function of [direct access to AppGallery](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/applinking-direct-to-ag), the user will be redirected to the app details page on AppGallery after clicking the link.

After the installation is complete, the first time the user opens the app, the [deferred link](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/applinking-deferredlink) function automatically navigates the user to the original shared content, eliminating the need for the user to search or perform any additional operations.

#### Scenario 3: Target App Not Installed and Direct Access to AppGallery Not Configured (Web Page Available)

After a user taps the link, the system opens the web page through the browser, and the user can directly view the content.

A download button can be provided on the web page to guide users to install the app for a better experience. After the app is installed, users can still access the original content through the [deferred link](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/applinking-deferredlink).

For apps that do not provide web pages, it is recommended that the function of [direct access to AppGallery](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/applinking-direct-to-ag) be enabled to avoid experience disruption caused by content access failures.

#### How to Implement

Based on HTTPS domain name verification and cloud configuration, App Linking automatically determines whether the target app is installed and whether a web page is provided, and then performs the optimal redirection.

- Unique binding and security protection: Each shared link is strongly associated with the content and target app, effectively preventing hijacking and forgery.
- Intelligent routing: The system automatically chooses to launch the local app, redirect to the app market, or open the web page in the browser based on the device status.
- Deferred link restoration: Even if a user installs the app and then launches it for the first time, the user can be redirected to the specific content page they initially clicked on, greatly improving the conversion rate.

The following figure shows the process of redirection from a social app.

The preceding figure shows the complete process from sharing content to a friend to the friend receiving and redirecting to the content. The system automatically selects the optimal path based on the recipient's device status, ensuring a seamless and smooth experience for the user in any situation.

1. User A generates a link of App Linking in a social app.
2. User B receives and taps the link. The system performs the corresponding operation (redirecting to the target app, AppGallery, or web page) based on the device environment.
3. If user B has not installed the social app and has configured the redirection to the app market, the app market details page is displayed to guide the user to install the app. After the app is installed, the content page is displayed when the user opens the app for the first time, achieving a closed-loop experience.

This section describes how to use App Linking to implement redirection in a social sharing app. You can determine whether to configure the redirection path to the app market based on service requirements. The main development steps for social apps are as follows:

#### Development Procedure

#### Configuring App Linking

1. [Enable App Linking](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/applinking-enable-applinking).
2. [Associate a domain name with your app](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-linking-startupapp#associating-a-domain-name-with-your-app).
3. [Create an associated website domain name for your app in AppGallery Connect](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-linking-startupapp#creating-an-associated-website-domain-name-for-your-app-in-appgallery-connect).
4. [Configure the associated website domain name in the module.json5 file](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-linking-startupapp#configuring-the-associated-website-domain-name-in-the-modulejson5-file).
  ```
  // entry/src/main/module.json5
  {
    "module": {
      // ...
      "abilities": [
        {
          "name": "EntryAbility",
          // ...
          "exported": true,
          "skills": [
            {
              "entities": [
                "entity.system.home",
                // entities must contain "entity.system.browsable"
                "entity.system.browsable"
              ],
              "actions": [
                "ohos.want.action.home",
                // Actions must contain "ohos.want.action.viewData"
                "ohos.want.action.viewData"
              ],
              "uris": [
                {
                  // The scheme must be configured as https
                  "scheme": "https",
                  // The host must be configured as the associated domain name
                  "host": "******",
                  "path": ""
                }
              ],
              // domainVerify must be set to true
              "domainVerify": true
            }
          ]
        }
      ],
      // ...
    }
  }
  ```
5. Verify the app launch effect.
  1. [Manually sign](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-manual) your app.
  2. Compile and package the app, and install it on the debugging device.
  3. Run the following command to query the app domain name verification result:
    ```
    hdc shell hidumper -s AppDomainVerifyManager
    ```
    After running the **hidumper** command, you can view the success message on the console.
    ```
    BundleName:
      appIdentifier: 123456789
        domain verify status:
          https://www.example.com: success
    ```
    Save the generated link of App Linking to the memo app. You can tap the link in the memo app to launch the corresponding social app in one-click mode to test whether the social app can be successfully launched through the link of App Linking. This method can be used to verify the App Linking configuration and the app response.

#### Integrating the Sharing Panel

Social apps can integrate [Share Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/share-introduction) to display the sharing panel for sharing App Linking links of article details. After the recipient taps the link, they will be directly redirected to the target app. For details, please refer to [Sharing a Link of App Linking to Go to a Specified In-app Page](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/share-utd-link#sharing-a-link-of-app-linking-to-go-to-a-specified-in-app-page).

Set the shared content type to utd.UniformDataType.HYPERLINK, and pass the generated App Linking URL (with the unique content ID) in the content field.

```
import { BusinessError } from '@kit.BasicServicesKit';
import { common } from '@kit.AbilityKit';
import { systemShare } from '@kit.ShareKit';
import { uniformTypeDescriptor } from '@kit.ArkData';
import { Logger } from '../common/Logger';
// ...
// entry/src/main/ets/pages/Detail.ets
@Entry
@Component
struct Detail {
  // ...
  private async share() {
    try {
      let context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
      // ...
      // To construct ShareData, you need to configure a valid data message
      let shareData: systemShare.SharedData = new systemShare.SharedData({
        // The type of data shared is a link
        utd: uniformTypeDescriptor.UniformDataType.HYPERLINK,
        // The shared App Linking link is replaced with the real address here
        content: `https://hello.dra.agchosting.link?aid=${this.article?.aId}`,
        // ...
      });
      // The sharing panel is displayed
      let controller: systemShare.ShareController = new systemShare.ShareController(shareData);
      controller.show(context, {
        previewMode: systemShare.SharePreviewMode.DEFAULT,
        selectionMode: systemShare.SelectionMode.SINGLE
      })
        .then(() => {
          Logger.info(TAG, 'ShareController show success.');
        })
        .catch((error: BusinessError) => {
          Logger.error(TAG, `ShareController show error. code: ${error.code}, message: ${error.message}`);
        });
    } catch (err) {
      let error = err as BusinessError;
      Logger.error(TAG, `share err, code: ${error.code}, mesage: ${error.message}`);
    }
  }

  // ...
}
```

#### Processing in the App and Redirecting to a Specified Page

When a user taps the shared link to launch the app, the article details page is displayed in either of the following scenarios:

1. The app is not running in the background: If the app is cold started (that is, it is not running in the background), you need to obtain the unique article ID (aid) from the link in the **onCreate()** method.
  ```
  // entry/src/main/ets/entryability/EntryAbility.ets
  import { BusinessError } from '@kit.BasicServicesKit';
  import { AbilityConstant, ConfigurationConstant, UIAbility, Want } from '@kit.AbilityKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { window } from '@kit.ArkUI';
  import { url } from '@kit.ArkTS';
  import { Logger } from '../common/Logger';
  
  const DOMAIN = 0x0000;
  const TAG = 'EntryAbilityLogTag';
  
  export default class EntryAbility extends UIAbility {
    private mAid: string = '';
  
    private getAid(want: Want): string {
      let uri = want?.uri;
      let aid: string = '';
      // Parse the parameters to obtain the app linking
      if (uri) {
        try {
          let urlObject = url.URL.parseURL(want?.uri);
          aid = urlObject.params.get('aid') as string;
          hilog.info(DOMAIN, 'testTag', '%{public}s', `getAid aid:${aid}`);
        } catch (err) {
          let error = err as BusinessError;
          Logger.error(TAG, `onAddForm err, code: ${error.code}, mesage: ${error.message}`);
        }
      }
      return aid;
    }
  
    onCreate(want: Want, launchParam: AbilityConstant.LaunchParam): void {
      hilog.info(DOMAIN, 'testTag', '%{public}s', 'Ability onCreate');
      try {
        this.context.getApplicationContext().setColorMode(ConfigurationConstant.ColorMode.COLOR_MODE_NOT_SET);
      } catch (err) {
        let error = err as BusinessError;
        Logger.error(TAG, `setColorMode err, code: ${error.code}, mesage: ${error.message}`);
      }
      this.mAid = this.getAid(want);
    }
  
    // ...
  }
  ```
  In the **onWindowStageCreate()** callback, use the **windowStage.loadContent()** method to load the URL of the details page, which is **pages/Detail**.
  ```
  // entry/src/main/ets/entryability/EntryAbility.ets
  onWindowStageCreate(windowStage: window.WindowStage): void {
  
    let pageUrl: string = 'pages/Index';
    if (this.mAid && this.mAid !== '') {
      pageUrl = 'pages/Detail';
      AppStorage.setOrCreate('aid', this.mAid);
    }
  
    windowStage.loadContent(pageUrl, (err) => {
      if (err.code) {
        hilog.error(DOMAIN, 'testTag', 'Failed to load the content. Cause: %{public}s', JSON.stringify(err));
        return;
      }
      try {
        // ...
        hilog.info(DOMAIN, 'testTag', 'Succeeded in loading the content.');
      } catch (err) {
        let error = err as BusinessError;
        Logger.error(TAG, `loadContent err, code: ${error.code}, mesage: ${error.message}`);
      }
    });
  }
  ```
2. If the app is running in the background, it will switch from the background to the foreground. In this case, you need to obtain the unique article ID (**aid**) from the link in the **onNewWant()** method and save it to AppStorage.
  ```
  export default class EntryAbility extends UIAbility {
    private mAid: string = '';
  
    private getAid(want: Want): string {
      // ...
    }
  
    // ...
    onNewWant(want: Want, launchParam: AbilityConstant.LaunchParam): void {
      let aid: string = this.getAid(want);
      if(aid){
        AppStorage.setOrCreate('aid',aid);
        AppStorage.setOrCreate('newWantFlag',true);
      }
    }
  
    // ...
  }
  ```
  On the home page, obtain **aid** through **StorageLink** and use the **UIContext.getRouter().pushUrl()** method to redirect to the page.
  ```
  @StorageLink('newWantFlag') @Watch('newWantFlagChange') isNewWant: boolean = false;
  
  newWantFlagChange() {
    if (this.isNewWant && AppStorage.has('aid')) {
      let aid: string = AppStorage.get('aid') as string;
      if (aid) {
        this.isNewWant = false;
        this.getUIContext().getRouter().pushUrl({
          url: 'pages/Detail',
          params: {
            aid: aid
          }
        }).catch((error: BusinessError) => {
          Logger.error(TAG, `pushUrl err, code: ${error.code}, mesage: ${error.message}`);
        });
      }
    }
  }
  ```
3. After obtaining the unique article ID (aid), load the article details on the details page.
  ```
  // entry/src/main/ets/pages/Detail.ets
  @Entry
  @Component
  struct Detail {
    // ...
    private article: Article | undefined;
  
    aboutToAppear(): void {
      if (this.aid && this.aid !== '') {
        this.article = getArticleById(this.aid);
      } else {
        let params = this.getUIContext().getRouter().getParams() as Record<string, string>;
        this.article = getArticleById(params.aid);
      }
    }
  
    // ...
  }
  ```

#### (Optional) Configuring Direct Access to AppGallery and a Deferred Link

To improve user experience when the app is not installed, you can configure the function of [direct access to AppGallery](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/applinking-direct-to-ag) to guide users to download and install the app.

In App Linking of AppGallery Connect, enable the function of direct access to AppGallery.

After the configuration is complete, when a user taps the App Linking link shared in MeeTime, if the target app is not installed on the device, the system directly redirects the user to the app details page on AppGallery, where the user can download and install the app with just one tap.

In addition, you need to implement the [deferred link](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/applinking-deferredlink) function to ensure that users can directly access the content when they launch the app for the first time after installation.

After the app is installed, you can use the deferred link to directly redirect users to the article details page when they open the app for the first time. This process not only optimizes user experience but also helps improve the link conversion rate.

Call the deferredLink.[popDeferredLink()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/applinking-deferredlink-api#popdeferredlink) API to obtain the original link of App Linking and redirect the user to the content details page based on the link.

```
// entry/src/main/ets/pages/Index.ets
import { BusinessError } from '@kit.BasicServicesKit';
import { deferredLink } from '@kit.AppLinkingKit';
import { url } from '@kit.ArkTS';
import { Logger } from '../common/Logger';
// ...
@Entry
@Component
struct Index {
  // ...
  aboutToAppear(): void {
    // Get the deferred link parameter and go to the details page
    deferredLink.popDeferredLink().then((link: string) => {
      Logger.info(TAG, `Succeeded in getting deferred link, result: ${link}`);
      if (link) {
        // Get the link parameters
        let urlObject = url.URL.parseURL(link);
        let aid = urlObject.params.get('aid') as string;
        // Go to the details component
        this.getUIContext().getRouter().pushUrl({
          url: 'pages/Detail',
          params: {
            aid: aid
          }
        });
      }
    }).catch((error: BusinessError) => {
      Logger.error(TAG, `Failed to get deferred link. code: ${error.code}, message: ${error.message}`);
    });
  }
  // ...
}
```

#### (Optional) Web Page Development and Deployment

If the app is not installed and direct access to AppGallery is not configured, the system will open the web page in the browser. Proper web page development is crucial to enhancing user experience, especially when used in conjunction with the [deferred link](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/applinking-deferredlink) function.

**Web Page UA Adaptation**

First, accurately identify HarmonyOS devices to implement proper redirection and content adaptation. The User-Agent (UA) string of a HarmonyOS device usually contains specific identification information. You need to parse the UA string and determine the system type (such as the OS name) and version number.

If UA adaptation is not correctly performed, the following problems may occur:

- The page cannot correctly identify the device type, affecting the subsequent app redirection logic.
- Users are redirected to inappropriate download or support pages.
- Incorrect file provision (for example, providing an APK for download instead of the corresponding platform software).

Identify the HarmonyOS system through the **{OSName}** field in the User-Agent, and identify the HarmonyOS system and its version through the **{OSName}** and **{OSVersion}** fields in the User-Agent.

```
function matchHarmonyOS() {
  // Determine whether the recognition system is HarmonyOS.
  const isHarmonyOS = /HarmonyOS/i.test(navigator.userAgent);
  // Get system version number
  const matches = navigator.userAgent.match(/OpenHarmony (\d+\.?\d*)/);
  return isHarmonyOS && matches?.length && Number(matches[1]) >= 5;
}

function openLink() {
  if (matchHarmonyOS()) {
    // Launch the application through app linking.
    // ...
  } else {
    // Redirect logic for other platforms
  }
}
```

For details, please refer to [Developing User-Agent](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-default-useragent).

**Implementing the intelligent redirection logic**

The web page must provide the following two key functions:

1. Open button: attempts to start the installed app.
2. Download button: directs users who have not installed the app to the AppGallery.

If the app has been installed, the user can click the Open button to directly open the social app and go to the article details page. The redirection link is the one configured in [Configuring App Linking](#configuring-app-linking), for example, **[https://www.example.com/](https://www.example.com/)**. You can set the **window.location.href** attribute to implement page redirection.

```
function openLink() {
  if (matchHarmonyOS()) {
    // Launch the application through app linking.
    // Replace with a real usable app linking link.
    window.location.href = 'https://www.example.com?aid=' + aid;
  } else {
    // Redirect logic for other platforms
  }
}
```

If a user has not installed the social app, the user can tap the **download** button to go to the AppGallery details page to download and install the app. You can use the App Linking link of AppGallery and set the **window.location.href** attribute to implement page redirection.

```
function toAppgallery() {
  // Replace with a real usable application market app linking link.
  window.location.href = 'https://appgallery.huawei.com/app/detail?id=com.huawei.hmsapp.books';
}
```

**Combination of deferred links and web page**

The combination of web pages and deferred links is key to creating a complete user experience. After a user installs an app through a web page, a [deferred link](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/applinking-deferredlink) can be used to automatically redirect the user to the original content when the user opens the app for the first time.

To ensure that App Linking works properly, pay attention to the following:

- The domain name of the web page must be different from that configured for App Linking. Otherwise, the system will preferentially use the browser to open the link.
- Recommended deployment architecture:
  - Set the primary domain name (https://www.example.com) as the App Linking domain name and deploy the guide page.
  - Use the subdomain (https://m.example.com/detail) to deploy the actual content page.
  - The guide page redirects users to the content page.

#### FAQs

#### How can I check whether App Linking has been successfully configured in AppGallery Connect?

1. Sign in to AppGallery Connect and click Development and services.
2. Find and click the project to which your HarmonyOS app belongs in the project list.
3. In the navigation pane on the left, choose Grow > App Linking to view the configuration status of the App Linking URL. If the configuration is successful, App Linking has been successfully configured in AppGallery Connect.

#### What can I do if App Linking fails to be configured in AppGallery Connect?

**Symptom**

The following figure shows the configuration status of the App Linking URL on the App Linking menu bar. A red dot is displayed, and a message is displayed indicating that the configuration fails.

**Solution**

- First, the failure to display the App Linking status does not necessarily mean that the configuration is incorrect. It is also possible that the configuration is correct, but AppGallery Connect does not update the configuration in a timely manner. If you are not sure whether this is the cause, delete the link and add it again. If the problem persists, there is a high probability that the server configuration is incorrect.
- The applinking.json configuration file is incorrect. For details about the configuration, please refer to Associating a Domain Name with Your App.
- The URL of App Linking supports only HTTPS. If the URL is an HTTP URL, apply for an SSL certificate.
- Check the directory and permission of the configuration file to ensure that the file can be accessed externally.

If the preceding check results are normal, contact the website O&M personnel for assistance.

#### What should I do if the configuration is successful in AppGallery Connect but the app cannot be launched after the configuration is completed for the target app?

**Symptom**

The link address is successfully configured in AppGallery Connect, but after the link is configured for the target app, the app fails to be launched by calling **openLink()** or through other methods.

**Possible causes**

1. The App Linking URL configured in AppGallery Connect ends with a slash (/).
2. The link configured in the module.json5 file of the target app is inconsistent with that configured in AppGallery Connect. As a result, the app cannot be started.
3. The app is not manually signed using a certificate obtained from AppGallery Connect.
4. The network where the developer is located has access restrictions.
5. The module.json5 file is incorrectly configured.

**Solution**

1. Check the App Linking URL configured in AppGallery Connect. Currently, the URL cannot end with a slash (/). Check whether the URL configured in AppGallery Connect ends with a slash (/).
2. Check whether the link configured in the module.json5 file is the same as that configured in AppGallery Connect. For example, if [https://www.huawei.com](https://www.huawei.com) is configured in AppGallery Connect, but [https://developer.huawei.com](https://developer.huawei.com) is used in the code, the link is incorrect.
3. Manually apply for a certificate and profile in AppGallery Connect and sign the app. For details, please refer to Verifying the App Launch Effect.
4. Switch to another network.
5. Check whether the module.json5 configuration meets the requirements based on the following code:
  ```
  // entry/src/main/module.json5
  {
    "module": {
      // ...
      "abilities": [
        {
          "name": "EntryAbility",
          // ...
          "exported": true,
          "skills": [
            {
              "entities": [
                "entity.system.home",
                // entities must contain "entity.system.browsable"
                "entity.system.browsable"
              ],
              "actions": [
                "ohos.want.action.home",
                // Actions must contain "ohos.want.action.viewData"
                "ohos.want.action.viewData"
              ],
              "uris": [
                {
                  // The scheme must be configured as https
                  "scheme": "https",
                  // The host must be configured as the associated domain name
                  "host": "******",
                  "path": ""
                }
              ],
              // domainVerify must be set to true
              "domainVerify": true
            }
          ]
        }
      ],
      // ...
    }
  }
  ```

#### What should I do if the web page cannot be displayed properly in the browser after a user taps a link in a social app?

**Symptom**

After a user taps a link in a social app, the web page cannot be displayed properly in the browser. For example, the web page is blank, the interaction is abnormal, or the page loading is abnormal.

**Possible causes**

1. The UA identifier of the web page is not adapted to HarmonyOS devices or the browser environment, resulting in compatibility issues.
2. The corresponding web page may not be fully developed or has errors (such as resource loading failure or backend service exception).
3. The link address is incorrect. As a result, the target page cannot be loaded correctly.

**Solution**

1. Adapt the UA identifier. Ensure that the web page adapts to the UA identifier of the HarmonyOS device and the matching browser so that the device can be correctly identified and the corresponding page or platform can be displayed. For details, please refer to Developing User-Agent.
2. Check the page development integrity. Check whether page resources are properly loaded and whether the backend API returns correct data.
3. Verify the link address. Ensure that the link address sent on the chat screen of the social app is correct.

#### How can I handle exceptions of cross-app page redirection from a web page?

**Symptom**

After a user taps a link on the chat screen of a social app to access a web page, an exception occurs when the user attempts to switch from web page A of the app to web page B of another app. For example, the user switches from the broadband recharge page of app A to the payment page of app B, but an exception occurs on the payment page of app B.

- The page fails to be redirected, and the user stays on the current page.
- The page fails to be loaded or is blank after the redirection.

**Possible causes**

1. The UA identifier of the target web page B is not adapted to HarmonyOS devices or browser environments, causing compatibility issues.
2. Resources on the target web page B fail to be loaded.

**Solution**

1. Adapt the UA identifier. Ensure that the web page B adapts to the UA identifier of the HarmonyOS device and the matching browser so that the device can be correctly identified and the corresponding page or platform can be redirected to. For details, please refer to Developing User-Agent.
2. Check the resource loading of web page B.

#### How can I handle app redirection exceptions on a web page?

**Symptom**

After a user taps a link on the chat screen of a social app to go to a web page, an exception occurs when the user attempts to redirect to an app through operations on the web page. For example:

1. No response after tapping Open.
2. After the user taps the download button, the user is redirected to an incorrect platform, or a message is displayed, prompting the user to download the APK directly.

**Possible causes**

1. If the target app does not respond when a user taps the Open button, the redirection logic (for example, App Linking) may not be correctly configured for the target app, or an error may have occurred during the configuration.
2. The web page does not respond when the Open button is tapped because the link used by the web page is incorrect.
3. If the target app is not installed and the user taps the download button, the app download logic is triggered and the user is redirected to the app download web page. However, if the web page does not correctly adapt to the UA identifier of the HarmonyOS device, the user is redirected to an incorrect platform or a message is displayed, prompting the user to download the APK package directly.

**Solution**

- Check the redirection logic. Ensure that App Linking is correctly configured for the target app to which the web page is redirected. For details, please refer to Configuring App Linking.
- Check whether the URL for redirection after a user tapping the Open button on the web page is correct. Use the correct redirection URL of App Linking.
- Adapt the UA identifier. Ensure that the web page adapts to the UA identifier of the HarmonyOS device and the corresponding browser so that the device can be correctly identified and the corresponding page or platform can be redirected to. For details, please refer to Developing User-Agent.

#### Sample Code

- Social Sharing Redirection Based on App Linking
