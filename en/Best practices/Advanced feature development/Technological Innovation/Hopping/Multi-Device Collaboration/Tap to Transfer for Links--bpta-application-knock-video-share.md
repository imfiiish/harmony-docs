---
title: "Tap to Transfer for Links"
source: https://developer.huawei.com/consumer/en/doc/doccenter-advanced-features/bpta-application-knock-video-share
fileName: bpta-application-knock-video-share
lang: en
section: "Best practices > Advanced feature development > Technological Innovation > Hopping > Multi-Device Collaboration"
updated: "2026-11-23 13:48:18"
---
# Tap to Transfer for Links

#### Overview

With smart living evolving in all scenarios, cross-device content sharing has become one of the core requirements of users. Regular sharing methods usually deliver poor user experience due to complexity (requiring manual selection of devices or apps), dependence on network environments, and low transmission efficiency. HarmonyOS provides [Share Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/share-kit-guide) and [App Linking](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/applinking-introduction) to implement quick cross-device content sharing. The shared content can be directly delivered to the target app without the need to forward the content through a third-party app, providing an efficient, convenient, and seamless sharing experience.

This topic uses video sharing as an example to describe the principles and development procedure of tap to transfer for videos.

#### Typical Scenarios

When a user uses a video app on the source device (device that initiates the tap to transfer function) to play a video, they can utilize the "tap to transfer" feature to share the video to the target device (the device that receives the shared video). After the target device receives the shared video, the following scenarios may occur depending on whether the video app is installed on the target device and whether direct access to AppGallery is configured:

#### Scenario 1: Target Application Installed

The system directly launches the target app to play the video without going through the browser. This one-tap access significantly enhances convenience and conversion rates.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/4D_U0iWyRQmq3otfNtEiBw/en-us_image_0000002795564590.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=B09C1C56E3E7939C2592694FD784D0355FD9F01493C5567B2D1EF0DD017EA66E)

#### Scenario 2: Target Application Not Installed, but Direct Access to AppGallery Configured

If the target app is not installed and the direct access to AppGallery feature is configured, it will take users directly to the app details page on AppGallery. After installation, the first launch of the app will automatically navigate to the video playback page through the [deferred link](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/applinking-deferredlink), eliminating the need for users to search or perform additional operations.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/L1RV5P5lRD-xdlbM1yrDVQ/en-us_image_0000002795404644.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=579BF5BAF3D7667FAF1D57F1EE460AD517B1B0123EE66F663C63011988351174)

#### Scenario 3: Target Application Not Installed, Direct Access to AppGallery Not Configured, but a Web Page Available

After the target device receives the shared video link, the system opens the web page in the browser, allowing them to directly view the content. The web page can provide a **Download** button to guide users to install the app for a better experience. After installation, they can still access the original content through the [deferred link](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/applinking-deferredlink).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/k4agbDO7Q-Swk7ArMOi6Xw/en-us_image_0000002795404648.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E7F62B5B18DABA62A46A8AFE91D1D82B52C62CB09970BAE983D1FA676C87338)

For apps that do not provide a web page, you are advised to configure direct access to AppGallery to avoid a fragmented user experience caused by content access failure. For details, see [Redirecting to an App Download Page Through Direct Access to AppGallery](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/applinking-direct-to-ag).

#### How to Implement

The "tap to transfer for videos" feature depends on Share Kit and App Linking to ensure that users can quickly share content and access apps through simple device contact. First, the app needs to integrate App Linking to ensure smooth E2E experience from sharing to opening. For details, see [Using App Linking for App-to-App Redirection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-linking-startup).

The following figure shows the process of redirecting to the target app after a video is shared by tapping. Users can obtain a consistent and smooth experience regardless of whether the video app is installed on the target device.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6/v3/Ec6KsoSWSqOg6_OpT6HHFw/en-us_image_0000002823964641.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=C604E225F963275A2506D53AD423229C0A0EEC6A57D365FB4DEAD8B1A6BD049D)

The following figure shows the sequence diagram for tap to transfer for videos:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/ZxnoBpsZRUa6Qr06732pJw/en-us_image_0000002824004623.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=6AA8E3E1D739E88838C6661E8FA4D31E5F263A7A5D6A46CD66510C7CEAA01458)

For details about the environment requirements for tap to transfer, see [Environment Requirements](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/knock-share-between-phones-overview#environment-requirements).

#### How to Develop

This section describes how to use App Linking to implement direct access to a video app via tap to transfer. The development procedure is as follows:

- Configuring App Linking

- Registering and Unregistering a Tap to Transfer Event Listener
- Loading the Preview Image and Initiating Sharing
- Processing Redirection on the Target Device

#### Configuring App Linking

To implement direct access to an app via "tap to transfer", you need to integrate App Linking into your app to ensure the integrity of E2E experience. If "tap to transfer" succeeds, the target device receives the App Linking link shared by the source device. The system automatically starts the corresponding app or browser based on the link configuration to continue playing the video.

For details about how to configure and use App Linking, please refer to [Using App Linking for App-to-App Redirection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-linking-startup). For example, if the App Linking link is https://www.example.com, you need to perform the following configuration in the **module.json5** file of the **entry** module:

```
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
                "host": "www.example.com",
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

#### Registering and Unregistering a Tap to Transfer Event Listener

Before enabling the registering and unregistering a Tap to Transfer event listener function to the video playback page, you need to use the [canIUse()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-syscap#caniuse) API to check whether the device supports this capability. The following encapsulates the logic code related to the tap to transfer into the **KnockController** class file, so that the logic of tap to transfer is separated from the UI, facilitating code maintenance.

**KnockController** is used to manage the registering and unregistering of the Tap to Transfer event listener and the sharing feature. It supports "tap to transfer" feature on mobile phones and PCs. It encapsulates APIs related to [harmonyShare (Huawei Share)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-harmony-share), such as [on('knockShare')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-harmony-share#onknockshare) for registering a Tap to Transfer event listener, [off('knockShare')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-harmony-share#offgesturesshare) for unregistering the listener, and [share()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-harmony-share#share) for sharing functions. Note that registering and unregistering of the Tap to Transfer event listener on the PC require the window ID, as demonstrated in the **immersiveListeningPC()** and **immersiveDisableListeningPC()** methods.

```
import { harmonyShare, systemShare } from '@kit.ShareKit';
import { fileUri } from '@kit.CoreFileKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { uniformTypeDescriptor } from '@kit.ArkData';
import { common } from '@kit.AbilityKit';
// ...
export class KnockController {
  private static controller: KnockController;
  private context: common.UIAbilityContext | undefined = undefined;
  // Knock listening status
  private isKnockListening: boolean = false;

  public static getInstance(context: common.UIAbilityContext): KnockController {
    if (!KnockController.controller) {
      KnockController.controller = new KnockController(context);
    }
    return KnockController.controller;
  }

  constructor(context: common.UIAbilityContext) {
    this.context = context;
  }

  /**
   * knock listening callback
   * @param target After the Huawei Share event is triggered,
   * you can call back the parameters and share them across devices.
   */
  public immersiveCallback(target: harmonyShare.SharableTarget) {
    // ...
  }

  /**
   *  Add knock listening
   */
  public immersiveListening() {
    if (canIUse('SystemCapability.Collaboration.HarmonyShare') && !this.isKnockListening) {
      harmonyShare.on('knockShare', (target: harmonyShare.SharableTarget) => {
        this.immersiveCallback(target);
      });
      this.isKnockListening = true;
    }
  }

  /**
   *  remove knock listening
   */
  public immersiveDisableListening() {
    if (canIUse('SystemCapability.Collaboration.HarmonyShare') && this.isKnockListening) {
      harmonyShare.off('knockShare');
      this.isKnockListening = false;
    }
  }

  /**
   *  Add knock listening in 2in1 device type.
   */
  public immersiveListeningPC() {
    try {
      if (canIUse('SystemCapability.Collaboration.HarmonyShare') && !this.isKnockListening) {
        window.getLastWindow(this.context).then((data) => {
          let mainWindowID: number = data.getWindowProperties().id;
          harmonyShare.on('knockShare', { windowId: mainWindowID }, (target: harmonyShare.SharableTarget) => {
            this.immersiveCallback(target);
          });
        })

        this.isKnockListening = true;
      }
    } catch (err) {
      let error = err as BusinessError;
      Logger.error(TAG, `getWindowProperties err, errCode: ${error.code}, error mesage: ${error.message}`);
    }
  }

  /**
   *  Remove knock listening in 2in1 device type.
   */
  public immersiveDisableListeningPC() {
    try {
      if (canIUse('SystemCapability.Collaboration.HarmonyShare') && this.isKnockListening) {
        window.getLastWindow(this.context).then((data) => {
          let mainWindowID: number = data.getWindowProperties().id;
          harmonyShare.off('knockShare', { windowId: mainWindowID });
        })

        this.isKnockListening = false;
      }
    } catch (err) {
      let error = err as BusinessError;
      Logger.error(TAG, `getWindowProperties err, errCode: ${error.code}, error mesage: ${error.message}`);
    }
  }
}
```

As mentioned above, the tap to transfer function is mainly used on the video playback page. Therefore, you need to add the corresponding event listening and cancellation operations to **VideoPlay.ets**. Register the listening in the **aboutToAppear()** and **onPageShow()** callbacks when the page is displayed. When the page is closed (including the scenario where the app is switched to the background), call the **immersiveDisableListening()** method in the **onPageHide()** method to cancel the listening in a timely manner to avoid resource waste and exception triggering.

```
import { common } from '@kit.AbilityKit';
import { KnockController } from '../controller/KnockController';
// ...
@Entry
@Component
struct VideoPlay {
  // ...
  aboutToAppear(): void {
    // ...
    let context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
    this.knockController = KnockController.getInstance(context);
    if (deviceInfo.deviceType === '2in1') {
      this.knockController?.immersiveListeningPC();
    } else {
      this.knockController?.immersiveListening();
    }
  }
  // ...
  onPageShow(): void {
    if (deviceInfo.deviceType === '2in1') {
      this.knockController?.immersiveListeningPC();
    } else {
      this.knockController?.immersiveListening();
    }
  }

  onPageHide(): void {
    if (deviceInfo.deviceType === '2in1') {
      this.knockController?.immersiveDisableListeningPC();
    } else {
      this.knockController?.immersiveDisableListening();
    }
  }

  aboutToDisappear(): void {
    if (deviceInfo.deviceType === '2in1') {
      this.knockController?.immersiveDisableListeningPC();
    } else {
      this.knockController?.immersiveDisableListening();
    }
    this.videoIndex=0;
    // ...
  }
  // ...
}
```

After receiving the callback of the Tap to Transfer event, call [sharableTarget.share()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-harmony-share#share) to initiate sharing as soon as possible. If the sharing is not initiated within 3 seconds, the sharing may fail.

#### Loading the Preview Image and Initiating Sharing

After receiving the callback of the Tap to Transfer event, call [sharableTarget.share()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-harmony-share#share) to initiate sharing and set the information about the sharing widget, including **title**, **description**, and **thumbnailUri**. The parameters are used to generate a specific widget template. For details, please refer to [Initiating Content Sharing Through the Sharing Panel](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/share-mobilephone-app-share).

Set **utd** to **utd.UniformDataType.HYPERLINK**, indicating that the shared content is a link. Set **content** to the link configured in [Configuring App Linking](#section97421941152319), and append the unique video identifier **videoIndex** to the link.

```
/**
 * knock listening callback
 * @param target After the Huawei Share event is triggered,
 * you can call back the parameters and share them across devices.
 */
public immersiveCallback(target: harmonyShare.SharableTarget) {
  // share app linking
  try {
    let videoIndex: number = AppStorage.get('videoIndex') as number;
    let videoData: VideoData = VIDEO_SOURCES[videoIndex];
    // Video thumbnail image sandbox path
    let filePath: string = this.context?.filesDir + `/${videoData.head}`;
    // Get video thumbnail URI path
    let coverUri: string = fileUri.getUriFromPath(filePath);
    let shareData: systemShare.SharedData = new systemShare.SharedData({
      // Set the shared data type to Link
      utd: uniformTypeDescriptor.UniformDataType.HYPERLINK,
      // The shared App Linking link is replaced with the real address here
      content: `https://www.example.com?videoIndex=${videoIndex}`,
      thumbnailUri: coverUri,
      title: videoData.name,
      description: videoData.description
    });
    // Initiate a share
    target.share(shareData).then(() => {
      Logger.info(TAG, 'Share link success');
    }).catch((error: BusinessError) => {
      Logger.error(TAG, `Share link  error. code: ${error.code}, message: ${error.message}`);
    });
  } catch (err) {
    Logger.error(TAG, `Share link exception. code: ${err.code}, message: ${err.message}`);
  }
}
```

To improve the clarity of the preview template thumbnail and the overall user experience, you are advised to use the **thumbnailUri** parameter to set the thumbnail. Although both **thumbnailUri** and **thumbnail** can be used to implement the thumbnail effect, the **thumbnail** parameter is limited to 32 KB. In actual apps, the image may be blurry, affecting user experience. Therefore, you are advised to use **thumbnailUri** to specify a high-quality thumbnail.

**thumbnailUri** supports only sandbox file URIs or user file URIs. If you want to use a network image as the thumbnail, download the image and save it to the app sandbox. The following code example shows how to save an image in the media directory to the app sandbox path for subsequent image sharing.

```
import { BusinessError } from '@kit.BasicServicesKit';
import { common } from '@kit.AbilityKit';
import { Logger } from './Logger';
import { fileIo } from '@kit.CoreFileKit';

const TAG = 'ImageUtil';

export class ImageUtil {
  /**
   * Save image to sandbox.
   * @param context UIAbility Context.
   */
  public static saveImage(context: common.UIAbilityContext) {
    try {
      [
        [context.resourceManager.getMediaContentSync($r('app.media.video_cover_0').id), '/video_cover_0.png'],
        [context.resourceManager.getMediaContentSync($r('app.media.video_cover_1').id), '/video_cover_1.png'],
        [context.resourceManager.getMediaContentSync($r('app.media.video_cover_2').id), '/video_cover_2.png'],
        [context.resourceManager.getMediaContentSync($r('app.media.video_cover_3').id), '/video_cover_3.png']
      ].forEach(item => {
        let file: fileIo.File | undefined = undefined;
        try {
          file = fileIo.openSync(context.filesDir + item[1], fileIo.OpenMode.READ_WRITE | fileIo.OpenMode.CREATE);
          let writeLen = fileIo.writeSync(file.fd, (item[0] as Uint8Array).buffer);
          Logger.info(TAG, `write data to file succeed and size is: ${writeLen}`);
        } catch (err) {
          Logger.error(TAG, `Failed to save image. code: ${err.code}, message: ${err.message}`);
        } finally {
          fileIo.closeSync(file);
        }
      })
    } catch (err) {
      let error = err as BusinessError;
      Logger.error(TAG, `saveImage err, errCode: ${error.code}, error mesage: ${error.message}`);
    }
  }
}
```

The display effect is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/7y1NWUALTn28_isb5lelLg/en-us_image_0000002795564588.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=79017716B33D8446E69B0B22E7EEA581539BB0A65DABAE9509D8CEC1E2DAE0B2)

#### Processing Redirection on the Target Device

1. App launch
  After the target device receives the shared App Linking, the system launches the app in either of the following ways:
  1. If the app is not running in the background, the app is opened. In this case, you need to obtain the unique video ID videoIndex from the link in the onCreate() method.
    ```
    import { AbilityConstant, ConfigurationConstant, UIAbility, Want } from '@kit.AbilityKit';
    import { BusinessError } from '@kit.BasicServicesKit';
    import { window } from '@kit.ArkUI';
    import { url } from '@kit.ArkTS';
    import { Logger } from '../utils/Logger';
    
    const TAG = 'EntryAbility';
    export default class EntryAbility extends UIAbility {
      private uiContext: UIContext | undefined = undefined;
      private mVideoIndex: string = '';
    
      private getVideoIndex(want: Want): string {
        let uri = want?.uri;
        let videoIndex: string = '';
        // Parse the parameters to obtain the app linking
        if (uri) {
          try {
            let urlObject = url.URL.parseURL(want?.uri);
            videoIndex = urlObject.params.get('videoIndex') as string;
          } catch (err) {
            let error = err as BusinessError;
            Logger.error(TAG, `parseURL err, errCode: ${error.code}, error mesage: ${error.message}`);
          }
          Logger.info(TAG, `getAid aid:${videoIndex}`);
        }
        return videoIndex;
      }
      onCreate(want: Want, launchParam: AbilityConstant.LaunchParam): void {
        // ...
        this.mVideoIndex = this.getVideoIndex(want);
      }
      // ...
    }
    ```
    In the **onWindowStageCreate()** callback, use the **windowStage.loadContent()** API to load the URL of the details page as **pages/VideoPlay**.
    ```
    onWindowStageCreate(windowStage: window.WindowStage): void {
      // ...
      let pageUrl: string = 'pages/Index';
      if (this.mVideoIndex && this.mVideoIndex !== '') {
        AppStorage.setOrCreate('videoIndex', Number.parseInt(this.mVideoIndex));
        pageUrl = 'pages/VideoPlay';
      }
    
      windowStage.loadContent(pageUrl, (err) => {
        // ...
        try {
          let windowObj = windowStage.getMainWindowSync();
          this.uiContext = windowObj.getUIContext();
        } catch (err) {
          let error = err as BusinessError;
          Logger.error(TAG, `getMainWindowSync err, errCode: ${error.code}, error mesage: ${error.message}`);
        }
      });
    }
    ```
  2. If the app is running in the background, you need to obtain the unique video ID videoIndex from the link in the onNewWant() method and implement page redirection by using UIContext.getRouter().pushUrl().
    ```
    export default class EntryAbility extends UIAbility {
      private uiContext: UIContext | undefined = undefined;
      private mVideoIndex: string = '';
    
      private getVideoIndex(want: Want): string {
        // ...
      }
      // ...
      onNewWant(want: Want, launchParam: AbilityConstant.LaunchParam): void {
        let videoIndex: string = this.getVideoIndex(want);
        if (videoIndex && videoIndex !== '') {
          let page = this.uiContext?.getRouter().getState();
          if (page?.name === 'VideoPlay') {
            AppStorage.setOrCreate('videoIndex', Number.parseInt(videoIndex));
          } else {
            this.uiContext?.getRouter().pushUrl({
              url: 'pages/VideoPlay',
              params: {
                videoIndex: videoIndex
              }
            }).catch((error: BusinessError) => {
              Logger.error(TAG, `pushUrl err, errCode: ${error.code}, error mesage: ${error.message}`);
            });
          }
        }
      }
      // ...
    }
    ```
  3. After obtaining the videoIndex, play the corresponding video content on the video playing page based on the videoIndex.
    ```
    @Entry
    @Component
    struct VideoPlay {
      // ...
      @StorageLink('videoIndex') videoIndex: number = 0;
      // ...
      aboutToAppear(): void {
        let params = this.getUIContext().getRouter().getParams() as Record<string, string>;
        if (params && params.videoIndex) {
          this.videoIndex = Number.parseInt(params.videoIndex);
        }
        // ...
      }
      // ...
      build() {
        Column() {
          VideoPlayingView({
            videoList: VIDEO_SOURCES,
            videoIndex: this.videoIndex
          })
          // ...
        }
        .width('100%')
      }
    }
    ```
2. Configuring Direct Access to AppGallery and Deferred Linking
  To improve user experience for users who do not have the app installed, you can configure the direct access to AppGallery feature to guide users to download and install the app. For details, see [Redirecting to an App Download Page Through Direct Access to AppGallery](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/applinking-direct-to-ag). After the configuration, when the target app receives the shared App Linking link from the source device, if the target app is not installed on the device, the system redirects users to the app details page on AppGallery, where they can download and install the app in one tap.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/IIoHYQjoRZiOY_wryBbCQw/en-us_image_0000002824004625.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=BFB73D9D0615304CCEC65958A9A89E81648B3A45CF4AE556045715B7A83EB0CB)
  You also need to implement the [deferred link](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/applinking-deferredlink) feature to ensure that the content can be directly accessed upon the first launch after the app is installed. After the app is installed, you can use the deferred link to redirect users to the video playback page when they open the app for the first time. This process not only optimizes user experience but also helps improve the conversion rate of links.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/9FCNbbw4TYu9nwq8kz2hbA/en-us_image_0000002823964637.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E5B5EFC2A8114081331CF7C3C3B46452428997C6BA53B28ACDADDCA8C8404CE)
  You can use the [deferredLink.popDeferredLink()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/applinking-deferredlink-api#popdeferredlink) API to obtain the original App Linking link and redirect to the video playback page based on the link.
  ```
  @Entry
  @Component
  struct Index {
    // ...
    aboutToAppear(): void {
      // ...
      //Get the deferred link parameter and go to video play page
      deferredLink.popDeferredLink()
        .then((link: string) => {
          Logger.info(TAG, `Succeeded in getting deferred link, result: ${link}`);
          const videoIndex = url.URL.parseURL(link)?.params?.get('videoIndex') as string;
          if (videoIndex) {
            this.getUIContext().getRouter().pushUrl({
              url: 'pages/VideoPlay',
              params: { videoIndex }
            });
          }
        }).catch((error: BusinessError) => {
          Logger.error(TAG, `Failed to get deferred link. code: ${error.code}, message: ${error.message}`);
        });
    }
    // ...
  }
  ```
3. Developing and Deploying a Web Page
  If the app is not installed and direct access to AppGallery feature is not configured, the system opens the browser to load the web page for playing videos. This ensures that users can still play videos even if the app is not installed. The feature is especially useful when combined with [deferred link](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/applinking-deferredlink). For details, please refer to [(Optional) Web Page Development and Deployment](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/social-sharing-redirection#optional-web-page-development-and-deployment).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/qsDW4PVKTb27UOY3dm_RaQ/en-us_image_0000002795564586.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=169D31AFA46CB58A73C285059F74E9491C8917C43A968BE78471CB39196A2CA8)

#### FAQs

#### Target Application Cannot Be Started or Web Page for Playing Videos Cannot Be Redirected After Tap to Transfer

The target app cannot be started after the source app shares an App Linking link with it. For details, see [What should I do if the configuration is successful in AppGallery Connect but the app cannot be launched after the configuration is completed for the target app?](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/social-sharing-redirection#what-should-i-do-if-the-configuration-is-successful-in-appgallery-connect-but-the-app-cannot-be-launched-after-the-configuration-is-completed-for-the-target-app) If the web page cannot be redirected, refer to [How can I handle app redirection exceptions on a web page?](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/social-sharing-redirection#how-can-i-handle-app-redirection-exceptions-on-a-web-page)

For more information about redirection after tap to transfer, please refer to [FAQs](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/social-sharing-redirection#faqs)

#### Preview Image Is Blurry After Tap to Transfer

If the preview image is blurry, the image quality may be low or the **thumbnail** parameter is used to set the preview image. In this case, you need to replace the image with a higher quality one and preferentially use the **thumbnailUri** parameter to set the thumbnail. Because **thumbnail** supports only images smaller than 32 KB, and cannot ensure the HD quality of the preview image.

#### Sample Code

- Tap to Transfer for Videos Through Share Kit
