---
title: "Grab & Drop"
source: https://developer.huawei.com/consumer/en/doc/doccenter-advanced-features/bpta-application-gesture-share
fileName: bpta-application-gesture-share
lang: en
section: "Best practices > Advanced feature development > Technological Innovation > Hopping > Multi-Device Collaboration"
updated: "2026-11-23 13:48:21"
---
# Grab & Drop

#### Overview

[Share Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/share-kit-guide) provides the Grab & drop feature, which allows users to share files (such as images, videos, and documents) and links across devices by simply grabbing and dropping.

|  |  |
| --- | --- |
| File sharing through Grab & drop | When file sharing is triggered through Grab & drop, media files will be stored in the gallery and non-media files will be stored in the file manager if the receiver is a phone or tablet. If the receiver is a PC/2-in-1 device, both media and non-media files will be stored in the file manager. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/VvWCisTlT8WQw2cN86LGhg/en-us_image_0000002823964511.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=314E07D2855E59FA9F6596E9E53979C3FC8EDFB07E2A5662B7771BD504845E0C) |
| Link sharing through Grab & drop | When a link of App Linking is shared through Grab & drop, the specified in-app page will be directly displayed on the receiver if the app has been installed. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/vtHCnzkPS7uDftQ6p66Jaw/en-us_image_0000002824004491.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=F32C08E53CB937249382E723426A489F0DC584F3CDF17E2A3796287715962C58) |

#### How to Implement

#### Key Technologies

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/dhYbwTl8S0609SlMfzQCyQ/en-us_image_0000002795564458.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=5C5F89EA7196F5A8DD89891BA5E97395859448783DD69E7A9A3B2774B3467AAC)

Grab & drop is implemented based on Share Kit. It allows users to share content across devices by simply grabbing and dropping. Currently, this feature is supported on phones, tablets, and PCs with the same user experience. To integrate this feature, an app only needs to call the **harmonyShare.on('gesturesShare')** method.

When a user initiates data sharing through Grab & drop, the sender system triggers a callback. The app can implement data sharing in the callback.

The receiver system manages data reception in a unified manner:

- Stores media files (such as images and videos) in the gallery.
- Stores non-media files in the file manager.
- Opens the target apps specified by links of App Linking. The apps will then process the parameters passed by the links to implement quick access to the content.

#### How to Develop

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/f1wJRg1_S_qapf1qqwuaSA/en-us_image_0000002795404518.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=2CEA997FF9FBEF4899F6BB0829D7410CF6E960A28EF6DFA8C651DB29BBAD9E51)

1. Sharing event listener registration and unregistration: Call harmonyShare.on('gesturesShare') in the lifecycle function (such as aboutToAppear or onPageShow) of the page with shareable items to listen to Grab & drop events. When the page is hidden or the app is switched to the background, call harmonyShare.off('gesturesShare') to unregister the listener.
2. Construction of the data to be shared: Define the data to be shared through SharedData.
3. Data sharing: Call the share() method in the listener callback to share data.
4. File receiving policy and redirection on the receiver:
  1. File sharing: The receiver system handles reception of the files shared through Grab & drop. For details, please refer to File Receiving Policy.
  2. Link sharing: The receiver system processes data as described in Processing Redirection on the Receiver. To share a link through Grab & drop, you need to configure App Linking first.

- Timeout control: The sharableTarget.share method must be called within 3 seconds after a Grab & drop event is triggered. Otherwise, the call may fail.
- Page lifecycle management: Ensure that the listener is unregistered when the page is hidden or the app is switched to the background.
- Data sharing: The shared content can be links or files (such as images, videos, and documents). However, only one type of content can be shared at a time; mixed sharing is not supported.

#### Sharing Files

#### Registering and Unregistering a Sharing Event Listener

The [harmonyShare (Huawei Share)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-harmony-share) module provides the [on('gesturesShare')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-harmony-share#ongesturesshare) method to register a Grab & drop event listener and the [off('gesturesShare')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-harmony-share#offgesturesshare) method to unregister the listener.

Method for registering a Grab & drop event listener:

on(event: 'gesturesShare', capability: SendCapabilityRegistry, callback: Callback<SharableTarget>): void

This method requires the **capability** parameter of the [SendCapabilityRegistry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-harmony-share#sendcapabilityregistry) type, which is inherited from [BaseCapabilityRegistry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-harmony-share#basecapabilityregistry). This parameter contains the **windowId** property, which should be set to the window ID of the current app. On a tablet in free window mode or a PC/2-in-1 device, the system determines whether the current app has obtained window focus based on the window ID. Only after the app obtains window focus will the registered Grab & drop method be called when a user initiates data sharing through Grab & drop.

This method is supported on phones, tablets, and PCs/2-in-1 devices. You are advised to use this method when developing apps for multiple device types.

Define the **ShareModel** class to encapsulate sharing-related methods, facilitating method calling by the page with shareable items. You need to import the related modules first, among which harmonyShare and systemShare are modules provided by Share Kit.

```
import { harmonyShare, systemShare } from '@kit.ShareKit';
import { uniformTypeDescriptor } from '@kit.ArkData';
import { fileUri } from '@kit.CoreFileKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { common } from '@kit.AbilityKit';
import { window } from '@kit.ArkUI';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { FileData, ShareType, VIDEO_SOURCES } from './FileData';
```

Encapsulate the [on('gesturesShare')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-harmony-share#ongesturesshare) method for registering a Grab & drop event listener as the **immersiveListening()** method and the [off('gesturesShare')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-harmony-share#offgesturesshare) method for unregistering such a listener as the **immersiveDisableListening()** method. On the page with shareable items, you can initialize the **ShareModel** class and call the **immersiveListening()** method to register a Grab & drop event listener, and call the **immersiveDisableListening()** method to unregister such a listener.

```
/**
 *  Add gesturesShare listening.
 */
public immersiveListening(shareType: ShareType) {
  if (canIUse('SystemCapability.Collaboration.HarmonyShare')) {
    window.getLastWindow(this.context).then((data) => {
      try {
        let mainWindowID: number = data.getWindowProperties().id;
        harmonyShare.on('gesturesShare', { windowId: mainWindowID }, (target: harmonyShare.SharableTarget) => {
          this.immersiveCallback(target, shareType);
        });
      } catch (err) {
        let error = err as BusinessError;
        hilog.error(0x0000, 'GesturesShare', `getWindowProperties error ${error.code} ${error.message}`);
      }
    }).catch((error: BusinessError) => {
      hilog.error(0x0000, 'GesturesShare', `immersiveListening error ${error.code} ${error.message}`);
    })
  }
}

/**
 *  Remove gesturesShare listening.
 */
public immersiveDisableListening() {
  if (canIUse('SystemCapability.Collaboration.HarmonyShare')) {
    window.getLastWindow(this.context).then((data) => {
      try {
        let mainWindowID: number = data.getWindowProperties().id;
        harmonyShare.off('gesturesShare', { windowId: mainWindowID });
      } catch (error) {
        let err = error as BusinessError;
        hilog.error(0x0000, 'GesturesShare', `getWindowProperties error ${err.code} ${err.message}`);
      }
    }).catch((error: BusinessError) => {
      hilog.error(0x0000, 'GesturesShare', `immersiveDisableListening error ${error.code} ${error.message}`);
    })
  }
}
```

When a user accesses a page with shareable items, your app calls the method for registering a Grab & drop event listener. When the user no longer needs to share files through Grab & drop or leaves the page (including switching the app to the background), your app needs to call the method for unregistering the listener. The ShareModel module provides custom encapsulation of sharing-related methods. You can call the **this.shareModel.immersiveListening()** method and pass **ShareType.FILE_SHARE** to register a file sharing event listener, and call **this.shareModel.immersiveDisableListening()** to unregister the listener.

When a user selects or deselects files on the file sharing page, the **onChange()** method is triggered. In this method, you should call the **setFileShare()** method to store the index data of the files to be shared to the **shareModel** instance, so that the index data can be used for generating the data to be shared.

```
import { common } from '@kit.AbilityKit';
import { filePreview } from '@kit.PreviewKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { FileData, FILE_SOURCES, ShareType } from '../model/FileData';
import { ShareModel } from '../model/ShareModel';
import { FileUtil, BreakpointConstants, BreakpointType } from '@ohos/common';

@Component
export struct FileSharePageComponent {
  // ...
  // Pending shared data index.
  @State fileShare: number[] = [];
  // All file data collection.
  @State dataList: FileData[] = FILE_SOURCES;

  build() {
    NavDestination() {
      List({ space: 16 }) {
        ForEach(this.dataList, (item: FileData, index: number) => {
          ListItem() {
            Stack() {
              // ...
              Column() {
                Checkbox({ name: index + '', group: 'checkboxGroup'})
                  // ...
                  .onChange((value: boolean) => {
                    if (value) {
                      this.fileShare.push(index);
                    } else {
                      this.fileShare.splice(this.fileShare.indexOf(index), 1);
                    }
                    this.shareModel = ShareModel.getInstance(this.context);
                    this.shareModel.setFileShare(this.fileShare);
                    this.shareModel.setVideoDataList(this.dataList);
                  })
                // ...
    }
    // ...
    .onShown(() => {
      // ...
      this.shareModel = ShareModel.getInstance(this.context);
      this.shareModel.immersiveListening(ShareType.FILE_SHARE);
    })
    .onHidden(() => {
      this.shareModel = ShareModel.getInstance(this.context);
      this.shareModel.immersiveDisableListening();
    })
  }
}
```

#### Constructing the Data to Be Shared

When sharing data, the sharing initiator needs to construct a [SharedRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-system-share#sharedrecord) object. In the file sharing scenario, the sharing initiator must pass the **uri** and **utd** properties when constructing this parameter.

- uri indicates the URI of the file to be shared, not the file path. For example, the URI of sandbox path content.fileDir should be obtained using fileUri.getUriFromPath.
- utd indicates the Uniform Type Descriptor of the current file. You need to pass the correct UTD for the data to be shared so that the system can match the exact target app. You are advised to use the uniformTypeDescriptor.getUniformDataTypeByFilenameExtension method to query the ID of the UTD based on the given file name extension.

Define the **getShareRecord()** method in the ShareModel module to construct the data to be shared based on the current file type. Define the **getFileShareData()** method, which iterates to retrieve the shared data when multiple files are shared.

```
/**
 * Get file Share data.
 * @returns systemShare.SharedData.
 */
private getFileShareData(): systemShare.SharedData {
  let shareData: systemShare.SharedData =
    new systemShare.SharedData(this.getShareRecord(this.videoDataList[this.fileShare[0]]));
  try {
    for (let i = 1; i < this.fileShare.length; i++) {
      shareData.addRecord(this.getShareRecord(this.videoDataList[this.fileShare[i]]));
    }
  } catch (err) {
    let error = err as BusinessError;
    hilog.error(0x0000, 'GesturesShare', `shareData.addRecord error ${error.code} ${error.message}`);
  }
  return shareData;
}

/**
 * Get shared data.
 *
 * @param data File data to be shared.
 * @returns systemShare.SharedRecord.
 */
private getShareRecord(data: FileData): systemShare.SharedRecord {
  let suffix = '.' + data.url.split('.').pop();
  // Obtain the UTD through the file extension.
  let utd = uniformTypeDescriptor.getUniformDataTypeByFilenameExtension(suffix);
  hilog.info(0x0000, 'GesturesShare', `getShareRecord utd ${utd}`);
  return {
    utd: utd,
    uri: data.url,
    thumbnailUri: data.thumbnail,
    title: data.name,
    description: data.description
  };
}
```

#### Sharing Data

In the Grab & drop event callback, call the **this.immersiveCallback()** method to determine whether it's file sharing or link sharing based on the input **ShareType** value. For file sharing, call the **getFileShareData()** method to construct the data to be shared and call the **sharableTarget.share()** method to share the data.

```
public immersiveCallback(target: harmonyShare.SharableTarget, shareType: ShareType) {
  if (shareType === ShareType.FILE_SHARE) {
    if (!this.fileShare || this.fileShare.length === 0) {
      return;
    }
    let shareData: systemShare.SharedData = this.getFileShareData();
    target.share(shareData);
  } else {
    let shareData: systemShare.SharedData = this.getLinkShareData();
    target.share(shareData);
  }
}
```

#### File Receiving Policy

The receiver complies with the unified rules when receiving data. For details, please refer to [One-Step Access to Received Data on the Target Device](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/share-access-one-step). If the passed **utd** is **uniformTypeDescriptor.UniformDataType.IMAGE** and the file is confirmed as an image file, the file is stored in the gallery by default when the receiver is a phone or tablet. If the passed **utd** is **uniformTypeDescriptor.UniformDataType.FILE**, the file is stored in the file manager by default. If the receiver is a PC/2-in-1 device, both media and non-media files are stored in the file manager. Common types have been preset in the system. For details, please refer to [Prebuilt UTDs](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/uniform-data-type-list).

#### Sharing Links

You can share links of App Linking to implement seamless redirection between apps and direct content access. When a user shares a link through Grab & drop, the receiver processes as follows after receiving the link:

- If the target app has been installed, the receiver directly starts the target app.
- If the target app has not been installed, the receiver directly redirects the user to AppGallery or opens the web page in the browser.

For details, please refer to [Typical Scenarios](https://developer.huawei.com/consumer/en/doc/doccenter-advanced-features/bpta-application-knock-video-share#section95975396464) in "Tap to Transfer for Videos".

#### Registering and Unregistering a Sharing Event Listener

The process of registering and unregistering a sharing event listener for link sharing is the same as that for file sharing. You can refer to [Registering and Unregistering a Sharing Event Listener](#section18279162912273) in file sharing for details. You need to call the **immersiveListening()** method and pass **ShareType.LINK_SHARE** to register a link sharing event listener and call **this.shareModel.immersiveDisableListening()** to unregister the listener.

When a user taps a different episode on the link sharing page, the **onClick()** method is triggered. In this method, you need to call the **setVideoIndex()** method to store the current episode number to the **shareModel** instance, which will be used for generating the link to be shared.

```
import { common } from '@kit.AbilityKit';
import { JSON } from '@kit.ArkTS';
import { FileData, ShareType, VIDEO_SOURCES } from '../model/FileData';
import { ShareModel } from '../model/ShareModel';
import { BreakpointConstants } from '@ohos/common';

@Component
export struct LinkSharePageComponent {
  // ...
  // Current playing video index.
  @State currentVideoIndex: number = 0;
  @State url: ResourceStr = $rawfile(this.dataList[this.currentVideoIndex].url);

  build() {
    NavDestination() {
      Scroll() {
        Column() {
          // ...
          Column() {
            // ...
            Scroll() {
              Row({ space: 10 }) {
                ForEach(this.dataList, (item: FileData, index) => {
                  RelativeContainer() {
                    // ...
                  }
                  // ...
                  .onClick(() => {
                    this.currentVideoIndex = index;
                    this.shareModel = ShareModel.getInstance(this.context);
                    this.shareModel.setVideoIndex(this.currentVideoIndex);
                    this.videoController.reset();
                    this.url = $rawfile(item.url);
                  })
                  // ...
    }
    // ...
    .onShown(() => {
      // ...
      this.shareModel = ShareModel.getInstance(this.context);
      this.shareModel?.immersiveListening(ShareType.LINK_SHARE);
    })
    .onHidden(() => {
      this.shareModel = ShareModel.getInstance(this.context);
      this.shareModel?.immersiveDisableListening();
    })
  }

  // ...
}
```

#### Constructing and Sharing Data

In the Grab & drop event callback, call the **this.immersiveLinkCallback()** method to construct the data to be shared. In the link sharing scenario, the sharing initiator must pass the **content** and **utd** properties when constructing the [SharedRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-system-share#sharedrecord) parameter and transfer data using the **sharableTarget.share()** method to complete link sharing.

- Set utd to utd.UniformDataType.HYPERLINK, indicating that the shared content is a link. Set content to the link configured in Configuring App Linking, and append the unique video identifier videoIndex to the link.
- To improve the clarity of the preview template thumbnail and the overall user experience, you are advised to use the thumbnailUri parameter to set the thumbnail. Although both thumbnailUri and thumbnail can be used to implement the thumbnail effect, the 32 KB limit on thumbnail may result in blurry images in actual application, negatively impacting user experience. Therefore, you are advised to use thumbnailUri to specify a high-quality thumbnail.

```
getLinkShareData(): systemShare.SharedData {
  // share app linking.
  let videoData: FileData = VIDEO_SOURCES[this.videoIndex];
  // Video thumbnail image sandbox path.
  let filePath: string = this.context?.filesDir + `/${videoData.thumbnail}`;
  // Get video thumbnail URI path.
  let coverUri: string = fileUri.getUriFromPath(filePath);
  let shareData: systemShare.SharedData = new systemShare.SharedData({
    // Set the shared data type to Link.
    utd: uniformTypeDescriptor.UniformDataType.HYPERLINK,
    // The shared App Linking link is replaced with the real address here.
    content: `https://www.example.com?videoIndex=${this.videoIndex}`,
    thumbnailUri: coverUri,
    title: videoData.name,
    description: videoData.description
  });
  return shareData;
}
```

#### Configuring App Linking

You can configure and use App Linking by referring to [Using App Linking for App-to-App Redirection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-linking-startup). For example, if the link of App Linking is www.example.com, you need to perform the following configuration in the **module.json5** file of the entry module:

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

#### Processing Redirection on the Receiver

If the target app has been installed on the receiver, the system will launch the app when receiving the shared link of App Linking. The processing varies depending on whether the app is running.

If the app is not running, you need to implement the following in the **onCreate()** method: Obtain the unique video ID (**videoIndex**) from the link and store it in AppStorage, and store **GesturesShare_isShareLink** as **true**, indicating that the app is started through the sharing system. In this way, you can redirect the user to the specified page of the shared link to watch the video.

```
onCreate(want: Want, launchParam: AbilityConstant.LaunchParam): void {
  // ...
  let videoIndex = this.getVideoIndex(want);
  if (videoIndex !== '') {
    AppStorage.setOrCreate('GesturesShare_shareVideoIndex', Number.parseInt(videoIndex));
    AppStorage.setOrCreate('GesturesShare_isShareLink', true);
  }
}
```

If the app is running, you need to implement the following in the **onNewWant()** method: Obtain the unique video ID (**videoIndex**) from the link and store it in AppStorage, and store **GesturesShare_isShareLink** as **true**, indicating that the app is started through the sharing system. In this way, you can redirect the user to the specified page of the shared link to watch the video.

```
onNewWant(want: Want, launchParam: AbilityConstant.LaunchParam) {
  let videoIndex = this.getVideoIndex(want);
  if (videoIndex !== '') {
    AppStorage.setOrCreate('GesturesShare_shareVideoIndex', Number.parseInt(videoIndex));
    AppStorage.setOrCreate('GesturesShare_isShareLink', true);
  }
}
```

Define the **getVideoIndex()** method to obtain the parameters in the shared link from **want**.

```
private getVideoIndex(want: Want): string {
  try {
    let uri = want?.uri;
    let videoIndex: string = '';
    // Parse the parameters to obtain the app linking
    if (uri) {
      let urlObject = url.URL.parseURL(want?.uri);
      videoIndex = urlObject.params.get('videoIndex') as string;
      hilog.info(0x0000, 'GesturesShare', `getAid aid:${videoIndex}`);
    }
    return videoIndex;
  } catch (err) {
    let error = err as BusinessError;
    hilog.error(0x0000, 'GesturesShare', `Failed to getVideoIndex, error: ${error.code} ${error.message}`);
  }
  return '';
}
```

On the app home page, check whether **GesturesShare_isShareLink** is **true**. If yes, redirect the user to the corresponding page of the shared link.

```
onPageShow(): void {
  if (this.isShareLink) {
    this.pageInfos.pushPathByName('LinkSharePage', null, true);
  }
}
```

#### FAQs

#### What can I do if data is discarded during sharing or a message is displayed indicating invalid data type?

Share Kit supports link sharing and file sharing, but does not support mixed sharing of the two. During mixed sharing, data may be discarded or a message may be displayed indicating invalid data type. For details, please refer to [Unsupported Shared Data Type](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/share-faq-2).

#### Sample Code

- Grabbing and Dropping Files and Links Using Share Kit
