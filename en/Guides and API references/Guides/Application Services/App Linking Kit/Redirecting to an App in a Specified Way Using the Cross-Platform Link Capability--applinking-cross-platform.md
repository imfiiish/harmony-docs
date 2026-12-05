---
title: "Redirecting to an App in a Specified Way Using the Cross-Platform Link Capability"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/applinking-cross-platform
fileName: applinking-cross-platform
lang: en
section: "Guides and API references > Guides > Application Services > App Linking Kit"
updated: "2026-12-02 11:48:21"
---
# Redirecting to an App in a Specified Way Using the Cross-Platform Link Capability

#### Use Cases

The cross-platform link capability is supported since API version 6.0.0(20).

It enables app redirection on HarmonyOS devices in a specified way. After tapping a cross-platform link, users will be redirected to a HarmonyOS preview page, an app details page on AppGallery, a custom URL, a deep link, or another designated page.

Cross-platform links are primarily used to send app promotional information directly to users, for example, sharing product campaigns or app promotional activities via SMS, email, or social media.

#### Prerequisites

You have [enabled App Linking](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/applinking-enable-applinking).

#### Development Process

| Party | Procedure |
| --- | --- |
| Cloud-side development | [Enable App Linking](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/applinking-enable-applinking). |
| Cloud-side development | [Request a URL prefix](#requesting-a-url-prefix) in AppGallery Connect, [add a trusted URL format](#adding-a-trusted-url-format), and [create a cross-platform link](#creating-a-cross-platform-link). |
| App-side development | [Configure a cross-platform link in the module.json5 file](#configuring-a-cross-platform-link-in-the-modulejson5-file). |
| App-side development | [Process the link passed by the caller app](#processing-the-link-passed-by-the-caller-app). |
| App-side development | [Verify the app launch effect](#verifying-the-app-launch-effect). |

#### Configuring the Cross-Platform Link Capability

#### Requesting a URL Prefix

A URL prefix is a part of a cross-platform link, which follows the format of https://domain name. Before creating a cross-platform link, you need to request a URL prefix.

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and click **Development and services**.
2. Click the project to which your HarmonyOS app belongs. (Ensure that all versions of the app across different platforms are contained within the same project.)
3. In the navigation tree, choose **Grow** > **App Linking** > **Cross-platform links**. On the page displayed, click the **URL prefixes** tab, and click **New URL prefix**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/QmbyHzc1SXaCWmxUNm9EmQ/en-us_image_0000002828550207.png?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=A16AB5BAD74536A373D681E9C3959B04B0A288CF02D1D43D100983C3C3632142)
4. Set a prefix for the free domain name provided by AppGallery Connect. The prefix must be unique and contain only lowercase letters and digits. Then click **Next**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/71OJWELYSp2SnZmyd5NAFg/en-us_image_0000002828670137.png?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=807EF1E35044DD22C26D925F388C44CD6FE4E1B4DA2CB87CC6C8512CB5033AB3)
5. View the complete domain name displayed after it is verified.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/53/v3/kuUV-veFR1eUZdpn--H5mg/en-us_image_0000002800270246.png?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4A6CBD89424DC404658D701DF83B9EE7521F1F7EBC388C541C210F5A85638E5)

#### Adding a Trusted URL Format

Before creating a cross-platform link, you need to add a trusted URL format to define the format of deep links and custom URLs. Once configured, redirection is restricted to URLs that match the trusted format, helping prevent website spoofing.

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and click **Development and services**.
2. Click the project to which your HarmonyOS app belongs. (Ensure that all versions of the app across different platforms are contained within the same project.)
3. In the navigation tree, choose **Grow** > **App Linking** > **Cross-platform links**. On the page displayed, click the **URL trustlist** tab, and click **New trusted URL format**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/pWHLnGOeSmifoPWpRxkdQA/en-us_image_0000002800110314.png?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=3E23DFD8892BEB7CDA2E140E78F74620DCB9D65E4E2C54CD0660BE853868046E)
4. Add a trusted URL format using regular expressions, and then click **Release** in the upper right corner.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/SSz3_HfuT8yGbsdtezofXQ/en-us_image_0000002828550209.png?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=24DCE5BF2F90D08B10A5082D7106EF8BD2A408E3B6913B9376B3A8412450377A)

#### Creating a Cross-Platform Link

Configure a cross-platform link to implement redirection in a specified way.

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and click **Development and services**.
2. Click the project to which your HarmonyOS app belongs. (Ensure that all versions of the app across different platforms are contained within the same project.)
3. In the navigation tree, choose **Grow** > **App Linking** > **Cross-platform links**. On the page displayed, click the **Cross-platform links** tab, and click **New cross-platform link**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/eaWvWqdgRXmpgeqKITNAnA/en-us_image_0000002828670139.png?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=6430FD10AE7E58B035A488DE77CE1877EFFA4B30EF51393B4EB5D5DDB048FCD4)
4. Set a short link and click **Next**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/G25LUg8uQM6wtTBQvlaLng/en-us_image_0000002800270248.png?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B316416F5B014AEDD6FCC2514390BC786C78ACD5A197D6771A8D813002B3C19)
  | Parameter | Description |
  | --- | --- |
  | URL prefix | Prefix of a cross-platform link. If you have not requested a URL prefix, [request one](#requesting-a-url-prefix). You can set a character string as the short link suffix for the cross-platform link in the text box under **URL prefix**. A default suffix is automatically generated by AppGallery Connect. You can change the default suffix to a custom one, but ensure that the custom suffix is unique. |
  | Link preview | Short link to be sent to users through the cross-platform link capability. |
5. Set a deep link and click **Next**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/biZh0VvHT4aV8uAPEyYMww/en-us_image_0000002800110316.png?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=E348C77B2C21A75C44047217CBCE505FC999A5512B18F1C4A2B0B67932A62618)
  | Parameter | Description |
  | --- | --- |
  | Link name | Custom name of the cross-platform link. |
  | Default deep link | URL of the in-app content to be accessed. If **HarmonyOS deep link (API ≥ 12)** is not set, this link will be opened by default. **Note:** The domain name in the deep link must follow the trusted URL format, and the link must not target an executable file. |
  | HarmonyOS deep link (API ≥ 12) | Optional. If specified, this link will be opened preferentially on a HarmonyOS device. |
6. Set the cross-platform link behavior for HarmonyOS and click **Next**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/G6TLssNeRgW82uAJGETa-A/en-us_image_0000002828550211.png?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=8EB85834DC86E345D90B668ED936E0504C57382562BE6104FB58D723716A46A9)
  | Parameter | Description |
  | --- | --- |
  | Link behavior for HarmonyOS (API ≥ 12) | 1. Select **Open in app**, and users will be redirected to the content specified by the deep link in the HarmonyOS app after tapping the cross-platform link. 2. Select or add a HarmonyOS app for which you want to configure the deep link. |
  | Redirect a user not installing the app to | If a user has not installed the HarmonyOS app, the user will be redirected to the app details page on HUAWEI AppGallery or a custom URL. **Note:** If **Custom URL** is selected for **Redirect a user not installing the app to**, do not enter a URL that targets an executable file. |
7. (Optional) On the **Set tracing parameters** page, set ad tracking parameters to track ad and traffic performance.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/cO6moTUKSjGYLq5ic2JPcA/en-us_image_0000002828670141.png?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=041D21C6B16E030A565F44FE725EFBFF223E686C0A1ED85DB15E14B2F7F6CE88)
  | Parameter | Description |
  | --- | --- |
  | Campaign source | Ad channel, for example, **Huawei**. You can also customize a value. |
  | Campaign medium | Identifier of an ad medium, for example, **pic** or **email**. |
  | Campaign name | Name of a campaign, for example, **New Year promotion**. |
8. (Optional) Set social meta tags to track sharing on social media and click **Next**.
  Learn about the configuration effect by referring to [Social Meta Tags](https://developer.huawei.com/consumer/en/doc/AppGallery-connect-Guides/agc-applinking-socialdescription-0000001055261926).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/_ksVGjWiQA-6JJvUWoFhUQ/en-us_image_0000002800270250.png?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=A97C2D1863629DB10829BC3685DCCCCAC030C07D80C0631E58C61E956737EBEE)
  | Parameter | Description |
  | --- | --- |
  | Title | Title to be displayed when a cross-platform link is shared on social media. |
  | Image URL | URL of the image to be displayed when a cross-platform link is shared on social media. |
  | Description | Description to be displayed when a cross-platform link is shared on social media. |
9. (Optional) Set the preview page to redirect a user to a proper position.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/Y21ABdAsSGKWSJyJYkCiWA/en-us_image_0000002800110318.png?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=EDF36ADC550C70B42498F5AAA2470FFD7FD34AEC7C6ACE57BAD36794DA8C8999)
  | Parameter | Description |
  | --- | --- |
  | Preview page | Indicates whether to display the preview page when a user taps the cross-platform link and the app is not installed. - If this check box is selected and the app is not installed, when a user taps the cross-platform link, the preview page will be displayed before the user is redirected to the app details page on AppGallery. - By default, this check box is not selected. When a user who has not installed the app taps the cross-platform link, they will be preferentially redirected to the app details page on AppGallery based on the browser type. **Note:** Currently, only HUAWEI Browser supports this function. |
  | Preview page information source | Source of information displayed on the preview page. This parameter is available only when the **Preview page** check box is selected. - **Social meta tag**: Information on the preview page comes from social meta tags. - **App information on app store**: Information on the preview page comes from the app information configured in AppGallery Connect. |
10. After all settings are complete, click **Release** in the upper right corner. A list of your released cross-platform links is displayed on the **Cross-platform links** tab page.

- Click the QR code icon in the **URL** column or **Download QR code** in the **Operation** column of a cross-platform link to download the QR code image of the link.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/SfoWZ-XqRau2JHwtQa0fKw/en-us_image_0000002828550213.png?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=ABA76B410D24C1001DA22FA6FFF259BEB4E0A32C97AC36C747F7E9E302E5CC5C)
  Click **View details** in the **Operation** column of a cross-platform link to view the link details, including the deep link, HarmonyOS app package name, and short link.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/83ocqSQnQfiux940UiomtQ/en-us_image_0000002828670143.png?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B8D28CEC332FE20C56CEB9FB0BA4016607D3CE241A509A207DBABA23B22C18D)

#### (Optional) Archiving a Cross-Platform Link

After creating a cross-platform link, you can archive it if you no longer want to manage it but still want to preserve its long-term usability for users.

- A cross-platform link will be hidden after being archived for seven days, and you will be unable to view the link or cancel the archiving in AppGallery Connect.
- By default, archived cross-platform links remain valid for one year since the archiving time. Exercise caution when archiving links.

**The procedure is as follows:**

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and click **Development and services**.
2. Click the project to which your HarmonyOS app belongs.
3. In the navigation tree, choose **Grow** > **App Linking** > **Cross-platform links**.
4. Click the **Cross-platform links** tab, and archive the created cross-platform links.
  - Archiving a single cross-platform link: In the cross-platform link list, click **Archive** in the **Operation** column of the link to be archived.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/YSalImbQToyUPBcijyTLJw/en-us_image_0000002800270252.png?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=A44DCB46B67748EC5957CF34F4DDFAD6F8585993BD114F15455B96837B40AC05)
  - Batch archiving: Select multiple links to be archived in the list and select **Archive** from the **Batch operation** drop-down list in the upper right corner.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/y_GqdrXKTESqdHJgIya0dA/en-us_image_0000002800110320.png?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=B87BCDBD0053A71B01744F63BE8A27A5EC7B756DD36EB1B685131F34347326C1)
  You can filter links by time to view cross-platform links archived in the last seven days. To restore an archived link, you can click **Unarchive** in the **Operation** column.

#### Configuring a Cross-Platform Link in the module.json5 File

Configure the following information in the [module.json5 file](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file) of your HarmonyOS app to receive a cross-platform link and obtain the data passed through the link.

- The **"entities"** list must contain **"entity.system.browsable"**.
- The **"actions"** list must contain **"ohos.want.action.viewData"**.
- The **"uris"** list must contain an element whose **"scheme"** is **"https"** and **"host"** is the associated domain name. The optional properties include **"path"**, **"pathStartWith"**, and **"pathRegex"**. For details, please refer to [Description of uris](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-uri-config#description-of-uris).
- **"domainVerify"** must be set to **true**, indicating that the domain verification is enabled.

By default, the **skills** field contains a skill object, which is used to identify the app entry. App redirection links cannot be configured in the skill object. Instead, you need to create a separate skill object.

If multiple redirection scenarios are involved, create different skill objects under **skills**. Otherwise, the configuration will not take effect.

For example, the configuration below is required when the domain name of the cross-platform link is example.drcn.agconnect.link.

```
{
  "module": {
    "abilities": [
      {
        "name": "EntryAbility",
        "srcEntry": "./ets/entryability/EntryAbility.ets",
        "icon": "$media:icon",
        "label": "$string:EntryAbility_label",
        // Set exported to true. If exported is set to false, only authorized system apps can start the target app.
        "exported": true,
        "startWindowIcon": "$media:icon",
        "startWindowBackground": "$color:start_window_background",
        "skills": [
          {
            "entities": [
              "entity.system.home"
            ],
            "actions": [
              "ohos.want.action.home"
            ]
          },
          {
            "entities": [
              // entities must contain "entity.system.browsable".
              "entity.system.browsable"
            ],
            "actions": [
              // actions must contain "ohos.want.action.viewData".
              "ohos.want.action.viewData"
            ],
            "uris": [
              {
                // scheme must be set to https.
                "scheme": "https",
                // host must be set to the domain name of the cross-platform link.
                "host": "example.drcn.agconnect.link",
                // path is optional, which indicates the short link suffix of the cross-platform link, for example, AIYx in example.drcn.agconnect.link/AIYx.
                // If the app supports only specific paths, provide those paths here to prevent unsupported paths from triggering the app.
                "path": "AIYx"
              }
            ],
            // domainVerify must be set to true.
            "domainVerify": true
          }
          // If other redirection capabilities are involved, such as push message– and NFC-based redirection, add a skill object to prevent conflicts with App Linking.
        ]
      }
    ]
  }
}
```

#### Processing the Link Passed by the Caller App

Add the following code to the [onCreate()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#oncreate) or [onNewWant()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#onnewwant) lifecycle callback of the HarmonyOS app's ability (for example, **EntryAbility**) to process the passed link.

```
import { AbilityConstant, UIAbility, Want } from '@kit.AbilityKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { url } from '@kit.ArkTS';
// ...

export default class EntryAbility extends UIAbility {
  onCreate(want: Want, launchParam: AbilityConstant.LaunchParam): void {
    // ...
    // Obtain the passed link information from want.
    // For example, if the passed URL is https://example.drcn.agconnect.link/AIYx?action=showall, you can perform subsequent processing based on your service requirements.
    let uri = want?.uri;
    if (uri) {
      // ...
      try {
        let urlObject = url.URL.parseURL(uri);
        if (urlObject.toString() === 'https://example.drcn.agconnect.link/AIYx?action=showall'){
          // ...
        }
        // ...
      } catch (error) {
        hilog.error(0x0000, 'testTag', 'Failed to parse url.');
      }
    }
  }
  // ...
}
```

To start a specified **UIAbility** page component based on link parameters, please refer to [Starting a Specified Page of UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/uiability-intra-device-interaction#starting-a-specified-page-of-uiability).

#### Verifying the App Launch Effect

- Method 1: [Start the app by calling the UIAbilityContext.openLink() API](#starting-the-app-by-calling-the-uiabilitycontextopenlink-api).
- Method 2: [Start the app through the system browser or ArkWeb](#starting-the-app-through-the-system-browser-or-arkweb).

#### Starting the App by Calling the UIAbilityContext.openLink() API

The caller app calls the [UIAbilityContext.openLink()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#openlink12) API, with **appLinkingOnly** set to **false** or not set. This ensures that the target app is started in the method of preferentially opening the app in App Linking mode.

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
3. In the **entry/src/main/ets/pages/Index.ets** file, call the [UIAbilityContext.openLink()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#openlink12) API to configure the cross-platform link.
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
        Button('start link union', { type: ButtonType.Capsule, stateEffect: true })
          .width('100%')
          .height(40)
          .margin({ top: '20vp' })
          .onClick(() => {
            let context = GlobalContext.getContext();
            // Set link to the actual URL for redirection.
            let link: string = 'https://example.drcn.agconnect.link/AIYx';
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
4. Install the caller app and tap the redirection button in the app.
  At this point, the target app has not been installed. If a matching app is available, tapping the link will redirect to a HarmonyOS preview page, an app details page on AppGallery, a custom URL, or another designated page, depending on the method specified during [cross-platform link creation](#creating-a-cross-platform-link). If no app matches, the system attempts to access the app content in a browser.
5. Install the target app. The content details page specified by the deep link will be displayed when the app is launched for the first time.

#### Starting the App Through the System Browser or ArkWeb

ArkWeb deeply integrates App Linking. When a user taps a cross-platform link in the system browser or on an embedded web page in an app that integrates ArkWeb, the target app is preferentially started through App Linking if a matching app is available. However, there are certain restrictions:

- If the link behavior for HarmonyOS is configured for the cross-platform link, the HarmonyOS preview page will be displayed, prompting users to open or download the app.
- If only a deep link is configured for the cross-platform link, the content details page specified by the deep link will be displayed.
