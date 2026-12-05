---
title: "Sharing Content"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/knock-share-between-phones-content
fileName: knock-share-between-phones-content
lang: en
section: "Guides and API references > Guides > Application Services > Share Kit > Tap to Transfer > Tap to Transfer Between Phones"
updated: "2026-12-02 11:49:33"
---
# Sharing Content

#### Registering a Tap to Transfer Event Listener

When a user accesses a page or scenario that supports Tap to Transfer, provide proper guidance and prompts to effectively improve the user's willingness to share.

The following figures show how to provide the guidance:

- Display the message "Tap against a phone with HarmonyOS 5 or later to share".
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7b/v3/kIxsG0QXTl-7bAXw-6qnUA/en-us_image_0000002800110658.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=80992A143B0BCFC1C7E3218B7BB628D894E345E33D200E50FC85F993A8C540C4)
- Display an animated image, suggesting the Tap to Transfer function.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/bjp6Ltl1Q5GhHqrO436QPg/en-us_image_0000002828550551.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=B4E038D35E1E6E9D436DC516EFC721C057E57810A74D29E241D32A8EC699370A)
  Share Kit provides unified animated image resource files for apps to integrate.
  - Click here to download all files in the knock_share_guide directory and place the files in entry/src/main/resources/rawfile of the app.
  - For details about the sample code, click here.

#### Setting the Sharing Preview

When integrating the Tap to Transfer function, you need to use proper widget templates for different types of shared data. For details, please refer to [Tap to Transfer Design Guide](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/onehop-0000002354602581).

#### Setting the Widget Style

To ensure the Tap to Transfer user experience, Share Kit provides three sharing widget templates for phones to choose when initiating Tap to Transfer.

| Template Type | Description | Display Effect |
| --- | --- | --- |
| Image-only template | This template contains only a preview image. It is recommended for scenarios such as file and image sharing, which do not require a title or description. **Usage** When constructing the data to be shared, transfer only the **thumbnailUri** parameter. **Layout requirements** Preview image: The minimum aspect ratio is 1:4. The excess part will be cropped. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/X5jf9kOCRoClJU7NyQc0Ng/en-us_image_0000002828670483.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=4D582F9B0B62000BBDB0FFC05E1BEC5F69EB9FC4347406F9129EC9C0359B8998) |
| Immersive large widget template | This template contains a preview image, title, description, and app icon. This template is recommended for link sharing. **Usage** Both of the following conditions must be met: 1. When constructing the data to be shared, transfer the **title**, **description**, and **thumbnailUri** parameters. 2. **The aspect ratio of a preview image is less than 1:1.** **Layout requirements** 1. Preview image: The minimum aspect ratio is 1:4. The excess part will be cropped. 2. Title: A maximum of two lines can be displayed. Excess text will be truncated with an ellipsis (...). If a title contains important information at the end, you need to keep the title length around 40 characters. 3. Description: Only one line can be displayed. Excess text will be truncated with an ellipsis (...). 4. App icon: You do not need to configure this. The system obtains the app icon and displays it at the bottom of the widget by default. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/oCQhwI99SXCIo3nDCW9ffw/en-us_image_0000002800270596.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=CA2DB9EB1329612FF240A93DDAE22B15F6F8F018FB05725798E15C4682B08628) |
| Two-part white widget template with image above | This template contains a preview image, title, description, and app icon. This template is recommended for link sharing. **Usage** Both of the following conditions must be met: 1. When constructing the data to be shared, transfer the **title**, **description**, and **thumbnailUri** parameters. 2. **The aspect ratio of a preview image is greater than 1:1.** **Layout requirements** 1. Preview image: The preview image is displayed only in the upper part of the widget and does not cover the entire widget. 2. Title: A maximum of two lines can be displayed. Excess text will be truncated with an ellipsis (...). If a title contains important information at the end, you need to keep the title length around 40 characters. 3. Description: Only one line can be displayed. Excess text will be truncated with an ellipsis (...). 4. App icon: You do not need to configure this. The system obtains the app icon and displays it at the bottom of the widget by default. | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/AewB2oHeSICgIHjWJFlwIw/en-us_image_0000002800110660.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=B7EC2716E3E2B70E47C1E31DDBBE1F0D5C69423062DA2A78B494CF4B364B2388) |

#### Setting a Proper Preview Image

The preview image quality directly affects the display effect of the Tap to Transfer widget. Preview images that are too large or too small can lead to experience issues such as slow loading or blurriness. You are advised to set proper preview images according to the recommended settings in the table below.

| Preview Image Source | Recommended Aspect Ratio | Recommended Resolution (Pixels) | Recommended Size (KB) |
| --- | --- | --- | --- |
| Poster created by an app | 3:4 | Minimum resolution: 600 x 800 Maximum resolution: 3000 x 4000 | 512 KB. If the size exceeds 512 KB, the image will be compressed. |
| Image uploaded by a user | No restrictions | Minimum resolution: no restrictions Maximum resolution: 3000 x 4000 | 512 KB. If the size exceeds 512 KB, the image will be compressed. |

#### Using the Preview Image Update Capability

When an app uses a cloud-hosted image as the preview image, the image may fail to be downloaded to the local device promptly when the Tap to Transfer callback is triggered, resulting in the sharing failure.

To address this issue, Share Kit provides the capability of delayed update of preview images.

1. When receiving the callback triggered by the Tap to Transfer event, the source device can send just the core data content to establish a connection.
2. Share Kit provides the default preview image for widget display.
3. After the cloud-hosted image is downloaded, call the [sharableTarget.updateShareData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-harmony-share#updatesharedata) API to update the preview image information.

```
import { uniformTypeDescriptor as utd } from '@kit.ArkData';
import { systemShare, harmonyShare } from '@kit.ShareKit';
import { fileUri } from '@kit.CoreFileKit';

@Component
export default struct Index {
  aboutToAppear(): void {
    let capabilityRegistry: harmonyShare.SendCapabilityRegistry = {
      windowId: 999 // This is only an example. Replace it with the correct window ID.
    }
    harmonyShare.on('knockShare', capabilityRegistry, (sharableTarget: harmonyShare.SharableTarget) => {
      let shareData: systemShare.SharedData = new systemShare.SharedData({
        utd: utd.UniformDataType.HYPERLINK,
        content: 'http://sharekit/example/hyperlink', // This is only an example. Replace it with the actual link to be shared.
        // Generate a widget template based on title, description, and thumbnailUri. For details, please refer to the "Setting the Widget Style" section.
        title: 'Title on the Tap to Transfer widget.',
        description: 'Description on the Tap to Transfer widget.'
      });
      // If the cloud-hosted preview image cannot be downloaded in a timely manner, send the data first.
      sharableTarget.share(shareData);

      setTimeout(() => {
        // Update the preview image once the download is complete.
        let uiContext: UIContext = this.getUIContext();
        let contextFaker: Context = uiContext.getHostContext() as Context;
        let filePath = contextFaker.filesDir + '/exampleKnock1.jpg'; // This is only an example. Replace it with the actual file path.
        sharableTarget.updateShareData({
          thumbnailUri: fileUri.getUriFromPath(filePath)
        });
      }, 5000);
    });
  }

  aboutToDisappear(): void {
    let capabilityRegistry: harmonyShare.SendCapabilityRegistry = {
      windowId: 999 // This is only an example. Replace it with the correct window ID.
    }
    // Unregister the knockShare event listener.
    harmonyShare.off('knockShare', capabilityRegistry);
  }

  build() {
  }
}
```

#### Security Policies

To enhance information security of the sender and receiver, the Tap to Transfer feature displays the HUAWEI ID or device identifier of the other device during content sharing in HarmonyOS NEXT 5.0.0.123 SP16 and later versions, helping users verify the identity of the sender/receiver. The specific rules are as follows.

| Device | HUAWEI ID Signed In on the Other Device | HUAWEI ID Not Signed In on the Other Device |
| --- | --- | --- |
| Sender of the Tap to Transfer feature | If a HUAWEI ID is signed in on the receiver, the nickname and avatar of this HUAWEI ID will be displayed. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/ts2d2AdARySsZqtS9ZSYBA/en-us_image_0000002828550553.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=CAB692F2330B49A036A9ACD5CAF33FC5F6D3BBDE6A2A8FFE2FE4013FCB54A933) | If no HUAWEI ID is signed in on the receiver, the receiver device information will be displayed. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/zNV1I3c1ScmokHZt6P9RUg/en-us_image_0000002828670485.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=D8E5B2E6ABFFF50E06E8FF8F77053B5D6C1C1D3D8D52788C7F46613C6DC743A2) |
| Receiver of the Tap to Transfer feature | If a HUAWEI ID is signed in on the sender, the nickname and avatar of this HUAWEI ID will be displayed. **Note:** If the sender runs an OS earlier than HarmonyOS NEXT 5.0.0.123 SP16, no information will be displayed. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/Bfc0jWPcRRutjb9_n5Rx_Q/en-us_image_0000002800270598.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=116BB355113FB859D4BA1D043C91383103E2D8AF53F96C17C0E39DA70DDBA477) | If no HUAWEI ID is signed in on the sender, the sender device information will be displayed. **Note:** If the sender runs an OS earlier than HarmonyOS NEXT 5.0.0.123 SP16, no information will be displayed. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/npfYkxMiQq6yDVh3drD_-g/en-us_image_0000002800110662.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=E64D25C569448698B2917A0BF1E3DE994B23CFC10112D5881CDD3C9DD6A8B134) |

#### Sending the Shared Data

Link-based redirection to a specified app can be implemented in either of the following modes: [Using App Linking for App-to-App Redirection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-linking-startup) and [Using Deep Linking for Application Redirection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/deep-linking-startup).

To implement redirection to a specified app, the UTD type must be set to **general.hyperlink** to ensure that Share Kit processes the link correctly.

#### App Linking

When App Linking is used for redirection, users can access the content of the link regardless of whether the app is installed.

With the capability provided by [App Linking Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/applinking-introduction), users can be redirected to AppGallery if the specified app is not installed, improving user experience.

- If the app has been installed, App Linking can directly launch the app.
- If the app has not been installed, App Linking opens the web page of the link using the system browser by default. With the App Linking Kit's capability of direct access to AppGallery, users can be directly redirected to AppGallery if the specified app is not installed. For details, please refer to [Direct Access to AppGallery](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/applinking-direct-to-ag). With the [Deferred Link](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/applinking-deferredlink) capability, even if an app is not installed when Tap to Transfer is triggered, the app can still obtain the shared link after being downloaded and launched. This enhances user experience and boosts the link conversion rate.

Sample code:

```
import { uniformTypeDescriptor as utd } from '@kit.ArkData';
import { harmonyShare, systemShare } from '@kit.ShareKit';
import { fileUri } from '@kit.CoreFileKit';

@Component
export default struct Index {
  // Entry component code snippet.
  onPageHide(): void {
    let uiContext: UIContext = this.getUIContext();
    let context: Context = uiContext.getHostContext() as Context;
    context.eventHub.emit('onBackGround');
  }

  aboutToAppear(): void {
    this.immersiveListening();
    let uiContext: UIContext = this.getUIContext();
    let context: Context = uiContext.getHostContext() as Context;
    context.eventHub.on('onBackGround', this.onBackGround);
  }

  aboutToDisappear(): void {
    this.immersiveDisablingListening();
    let uiContext: UIContext = this.getUIContext();
    let context: Context = uiContext.getHostContext() as Context;
    context.eventHub.off('onBackGround', this.onBackGround);
  }

  build() {
  }

  private onBackGround = () => {
    this.immersiveDisablingListening();
  }

  private immersiveCallback = (sharableTarget: harmonyShare.SharableTarget) => {
    let uiContext: UIContext = this.getUIContext();
    let contextFaker: Context = uiContext.getHostContext() as Context;
    let filePath = contextFaker.filesDir + '/exampleKnock1.jpg'; // This is only an example. Replace it with the actual file path.
    let shareData: systemShare.SharedData = new systemShare.SharedData({
      utd: utd.UniformDataType.HYPERLINK,
      content: 'http://sharekit/example/hyperlink', // This is only an example. Replace it with the actual link to be shared.
      // Generate a widget template based on title, description, and thumbnailUri. For details, please refer to the "Setting the Widget Style" section.
      thumbnailUri: fileUri.getUriFromPath(filePath),
      title: 'Title on the Tap to Transfer widget.',
      description: 'Description on the Tap to Transfer widget.'
    });
    sharableTarget.share(shareData);
  }

  private immersiveListening() {
    harmonyShare.on('knockShare', this.immersiveCallback);
  }

  private immersiveDisablingListening() {
    harmonyShare.off('knockShare', this.immersiveCallback);
  }
}
```

#### Deep Linking

When Deep Linking is used for redirection, the system searches only the installed apps on the local device for the target app. If no match is found, a message is displayed, indicating "No available opening mode".

#### Stopping Sharing in Unexpected Scenarios

When a user goes to the page to be shared, the host app calls [harmonyShare.on('knockShare')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-harmony-share#onknockshare) to register a Tap to Transfer event listener. When the host app receives the Tap to Transfer event callback from Share Kit, the sharing may fail to be initiated due to certain reasons. To ensure user experience, the host app needs to stop sharing promptly to avoid long-time waiting.

The handling varies depending on the actual scenario.

#### No Shareable Content on the Current Page

Since version 6.0.2 (22), if the content on the current page cannot be shared using Tap to Transfer, you can call [sharableTarget.clarifyNonShare()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-harmony-share#clarifynonshare) to terminate the sharing and guide the user to a shareable page to try again.

The display effect is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/vDFMTuWwQomCB-VboFJ75g/en-us_image_0000002828550555.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=82062C8C6575046AA3C56B64A6363F0B9B12DC4068859F5E10D2F36F14FA86F0)

Sample code:

```
import { harmonyShare } from '@kit.ShareKit';

aboutToAppear(): void {
  harmonyShare.on('knockShare', (sharableTarget: harmonyShare.SharableTarget) => {
    sharableTarget.clarifyNonShare({ message: 'Try again on a page that supports Tap to Transfer.' });
  });
}
```

#### Other Exceptions Such as Content Download Failure

Since version 5.0.3(15), if sharing cannot be initiated due to network or service reasons, you can call [sharableTarget.reject()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-harmony-share#reject) to terminate the sharing and notify the user of the termination reason.

Sample code:

```
import { harmonyShare } from '@kit.ShareKit';

aboutToAppear(): void {
  harmonyShare.on('knockShare', (sharableTarget: harmonyShare.SharableTarget) => {
    sharableTarget.reject(harmonyShare.SharableErrorCode.DOWNLOAD_ERROR);
  });
}
```
