---
title: "Tap to Transfer for Files"
source: https://developer.huawei.com/consumer/en/doc/doccenter-advanced-features/bpta-application-knock-file-share
fileName: bpta-application-knock-file-share
lang: en
section: "Best practices > Advanced feature development > Technological Innovation > Hopping > Multi-Device Collaboration"
updated: "2026-11-23 13:48:20"
---
# Tap to Transfer for Files

#### Overview

As the number of consumer devices continues to grow, sharing text (such as links and text) and files (such as images, videos, and documents) between different devices has become an indispensable part of the daily life of users. HarmonyOS provides the convenient sharing function through [Share Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/share-kit-guide), in which the Tap to Transfer feature enables users to easily share content across devices. PCs running API version 26.0.0 or later support Precise Tap to Transfer. The following elaborates how to implement Tap to Transfer for Files.

#### Feature and Experience

Currently, phones and PCs running HarmonyOS 6.0.0 Beta1 or later support two tapping modes: phone-to-phone and phone-to-PC. Due to device form and operating system restrictions, the two tapping modes have different features and experience.

- To use Tap to Transfer on your phone and PC, you need to log in to the same HUAWEI ID.
- PCs running API version 26.0.0 or later support Precise Tap to Transfer.

|  | Phone-to-Phone | Phone to PC |
| --- | --- | --- |
| Phone sending | Tapping at the top of two phones triggers the feature. The receiving end receives the file and stores the media file in the gallery, while non-media files are stored in the file manager. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/fzRK68rtQa-QM38OGg3KXQ/en-us_image_0000002795564578.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=58663D72FFE2C97B81B547A3C5954A60A707997B757D404471EEF67E2562AD29) | **Tap to connect** Tapping at the top of the phone against the PC window triggers the feature. For details about the usage restrictions, see the section "Restrictions" in [Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/knock-share-pc-phones-overview) of Tap to Transfer between phones and PCs. The file is received by the app to which the window belongs and stored in the sandbox file. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/W7oQ-4uQRAetY73t0tLzJA/en-us_image_0000002824004617.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE9D211C00F857F78FE1D80C469B524D66BB6CDCE95ECC4B21B10DA69DD5B133) **Precise Tap to Transfer** When you tap to transfer a file from your phone to a PC, the system automatically identifies the coordinates of the trigger point on the PC screen. If an image or video is displayed at the trigger point, the received new file is automatically inserted to the trigger point. If there is no image or video element at the trigger point, the received file is appended to the end of the file list by default. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6d/v3/nMJqsCO9SHaSYykuXuR4tQ/en-us_image_0000002823964631.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE6344B71B22FA351FF108319CA0B900D94607FA684F2A79E3041A584C3FC957) |
| Phone receiving | **Tap to connect** Tapping at the top of the phone against the PC window triggers the feature. For details about the usage restrictions, see the section "Restrictions" in [Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/knock-share-pc-phones-overview) of Tap to Transfer between phones and PCs. The file is received by the phone and stored in the gallery (for media files) or file manager (for non-media files). ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d1/v3/Tcopgx05RBK_oV5nXHFYsw/en-us_image_0000002824004615.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=E3336A3EEA9BF9923AAA458BCE33236EFFAFEF07F5159EC9D354814E160AFE53) **Precise Tap to Transfer** When you tap to transfer a file from a PC to a phone, the system automatically identifies the coordinates of the trigger point on the PC screen. If an image or video is displayed at the trigger point, the file is shared. If no image or video element is displayed at the trigger point, no file is sent. ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/ClhCKVkvTLivVTpKyC5Vdg/en-us_image_0000002795404638.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=75E1F516D48AB68E9F8E569E3ABC92B27742A87DD567BB25B2F310917FDDA6A9) |  |

#### How to Implement

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/747IjDlEQCWh4C86jGguiQ/en-us_image_0000002824004611.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=917CF610782EDD8E954243AD732EF6365B36866C081363262CD1A465F06BBE54)

Tap to Transfer for files is based on Huawei Share Kit, enabling cross-device file transfer via phone-to-phone tapping or phone-to-PC/2-in-1 device tapping. The app needs to implement the listening method [on('knockShare')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-harmony-share#onknockshare). After the user triggers Tap to Transfer, the file can be shared to the peer device. The file reception is processed by the Share Kit based on [One-Step Access to Received Data on the Target Device](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/share-access-one-step), and is stored in gallery or file manager.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/e3keUEBGQdC2mdQW07uo0g/en-us_image_0000002795564580.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A99A710D4A90BCA114BCB54877EB61EF83A7D83C7F4E50BC447D90B4711345C)

In addition to saving files to file manager by default, the app on PCs/2-in-1 devices can also register the [on('dataReceive')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-harmony-share#ondatareceive) method for listening to the file receiving API. Files shared by the phone will be stored in the app sandbox directory. For details, please refer to [Phone-to-Phone Tap to Transfer](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/knock-share-between-phones) and [Phone-to-PC/2-in-1 Device Tap to Transfer](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/knock-share-pc-phones).

#### How to Develop

#### Initiating Sharing

1. Build sharing data
  When sharing data, the sharing initiator needs to construct a [SharedRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-system-share#sharedrecord). In the file sharing scenario, the sharing initiator must pass the **uri** and **utd** properties when constructing this parameter. The **uri** property is mandatory only in the file sharing scenario. The **content** property is mandatory in the content sharing scenario, and you do not need to pass the **uri** property.
  - uri indicates the URI of the file to be shared, not the file path. For example, the URI of sandbox path content.fileDir should be obtained using fileUri.getUriFromPath().
  - utd indicates the Prebuilt UTDs of the current file. You need to pass the accurate value so that the system can match the exact target app. You are advised to use the uniformTypeDescriptor.getUniformDataTypeByFilenameExtension() method to query the ID of the standard data type based on the given file name extension. For details, please refer to Building Different Types of Sharing Data.
  ```
  /**
   * Knock listening callback.
   *
   * @param target After the Huawei Share event is triggered,
   * you can call back the parameters and share them across devices.
   */
  public immersiveCallback(target: harmonyShare.SharableTarget) {
    if (deviceInfo.deviceType === '2in1' && deviceInfo.apiAvailable('26.0.0')) {
      this.immersiveCallbackPcFileList(target);
      return;
    }
    this.immersiveCallbackDefault(target);
  }
  
  private immersiveCallbackDefault(target: harmonyShare.SharableTarget) {
    let fileShare = AppStorage.get(AppConstants.FILE_SHARE) as number[];
    let videoDataList = AppStorage.get(AppConstants.VIDEO_DATA_LIST) as FileData[];
    if (!fileShare || fileShare.length === 0) {
      return;
    }
    this.shareFiles(target, videoDataList, fileShare);
  }
  
  private immersiveCallbackPcFileList(target: harmonyShare.SharableTarget) {
    let fileShare = AppStorage.get(AppConstants.FILE_SHARE) as number[];
    let videoDataList = AppStorage.get(AppConstants.VIDEO_DATA_LIST) as FileData[];
    let indicesToShare: number[] = [];
    let hitIndex: number = -1;
    if (fileShare && fileShare.length > 0) {
      indicesToShare = [...fileShare];
    } else {
      if (deviceInfo.apiAvailable('26.0.0')) {
        let info = target.getInfo().coordinate;
        if (!info) {
          return;
        }
        const knockX = info.screenX;
        const knockY = info.screenY;
        hitIndex = this.hitTestFileItems(knockX, knockY, videoDataList.length, HitTypes.TYPE_SEND);
      }
  
      if (hitIndex >= 0) {
        indicesToShare = [hitIndex];
      }
    }
  
    if (indicesToShare.length === 0) {
      return;
    }
    this.shareFiles(target, videoDataList, indicesToShare);
  }
  
  private hitTestFileItems(x: number, y: number, fileCount: number, hitType: HitTypes): number {
    let uiContext = this.uiContextProvider?.();
    if (!uiContext) {
      return -1;
    }
    let componentIds = this.fileItemIdProvider?.() ??
      KnockRectUtil.buildFileItemIds(fileCount, AppConstants.FILE_ITEM_ID_PREFIX);
    return KnockRectUtil.hitTestComponentIds(uiContext, x, y, componentIds, hitType);
  }
  
  private shareFiles(target: harmonyShare.SharableTarget, videoDataList: FileData[], indices: number[]) {
    let shareData: systemShare.SharedData =
      new systemShare.SharedData(this.getShareRecord(videoDataList[indices[0]]));
    for (let i = 1; i < indices.length; i++) {
      try {
        shareData.addRecord(this.getShareRecord(videoDataList[indices[i]]));
      } catch (e) {
        Logger.error(TAG, `addRecord failed ${JSON.stringify(e)}`);
      }
    }
    target.share(shareData);
  }
  
  /**
   * Get shared data.
   *
   * @param data File data to be shared.
   * @returns systemShare.SharedRecord.
   */
  getShareRecord(data: FileData): systemShare.SharedRecord {
    let suffix = '.' + data.url.split('.').pop();
    // Obtain the UTD through the file extension.
    let utd = uniformTypeDescriptor.getUniformDataTypeByFilenameExtension(suffix);
    Logger.info(TAG, `getShareRecord utd ${utd}`)
    return {
      utd: utd,
      uri: data.url,
      thumbnailUri: data.thumbnail,
      title: data.name,
      description: data.description
    };
  }
  ```
2. Register share event
  The [harmonyShare (Huawei Share)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-harmony-share) module provides the **on('knockShare')** method to listen for the Tap to Transfer event. In the callback, call the **this.immersiveCallback()** method to construct the sharing data, and call the **sharableTarget.share()** method to transfer the file data.
  The **Huawei Share** module also provides the [off('knockShare')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-harmony-share#offknockshare) method to cancel listening. When the app does not need to share files by Tap to Transfer or leaves the page (for example, the app is switched to the background), you need to call the **off('knockShare')** method in a timely manner to avoid resource waste and exception triggering.
  Note that registering and unregistering of the Tap to Transfer event listener on the PC require the window ID, as demonstrated in the **immersiveListeningPC()** and **immersiveDisableListeningPC()** methods.
  ```
  /**
   *  Add knock listening.
   */
  public immersiveListening() {
    if (canIUse('SystemCapability.Collaboration.HarmonyShare')) {
      harmonyShare.on('knockShare', (target: harmonyShare.SharableTarget) => {
        this.immersiveCallback(target);
      });
    }
  }
  
  /**
   *  Add knock listening in 2in1 device type.
   */
  public immersiveListeningPC() {
    if (canIUse('SystemCapability.Collaboration.HarmonyShare')) {
      window.getLastWindow(this.context).then((data) => {
        let mainWindowID: number = data.getWindowProperties().id;
        harmonyShare.on('knockShare', { windowId: mainWindowID }, (target: harmonyShare.SharableTarget) => {
          this.immersiveCallback(target);
        });
      }).catch((error: BusinessError) => {
        Logger.error(TAG, `getLastWindow failed ${JSON.stringify(error)}`);
      });
    }
  }
  /**
   *  remove knock listening.
   */
  public immersiveDisableListening() {
    if (canIUse('SystemCapability.Collaboration.HarmonyShare')) {
      harmonyShare.off('knockShare');
    }
  }
  
  /**
   *  remove knock listening.
   */
  public immersiveDisableListeningPC() {
    if (canIUse('SystemCapability.Collaboration.HarmonyShare')) {
      window.getLastWindow(this.context).then((data) => {
        let mainWindowID: number = data.getWindowProperties().id;
        harmonyShare.off('knockShare', { windowId: mainWindowID });
      }).catch((error: BusinessError) => {
        Logger.error(TAG, `getLastWindow failed ${JSON.stringify(error)}`);
      });
    }
  }
  ```

#### Receiving Files

The [harmonyShare (Huawei Share)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-harmony-share) module provides the **harmonyShare.on('dataReceive')** method to register a listener for the file receiving event of the app sandbox. Note that this API works on 2-in-1 devices. On other devices, it returns error code 801.

PC/2-in-1 device apps can register a listener for file receiving events of the app sandbox by listening to the **harmonyShare.on('dataReceive')** method. This method requires inputting the window ID of the current app and the **capabilities** property. The capabilities property indicates the standard data type of files that the current app supports receiving, as well as the maximum receiving quantity, and cannot be an empty array.

In the **dataReceive** callback method, use **receiveTarget.receive()** to pass the sandbox path for the app to receive files. When the app receives the file shared via Tap to Transfer, the **onDataReceived** callback is triggered. You can use the callback parameter **shareData.getRecords()** to obtain the shared data. After the Tap to Transfer event ends, the **onResult** callback is triggered and the **resultCode** parameter is used to determine whether the sharing and receiving event is successful.

```
/**
 * Add dataReceive listening in 2in1 device type.
 */
public dataReceiveListeningPC() {
  if (!canIUse('SystemCapability.Collaboration.HarmonyShare')) {
    return;
  }
  let uiContext = this.uiContextProvider?.();
  if (!uiContext) {
    return;
  }
  window.getLastWindow(this.context).then(((data) => {
    let mainWindowID: number = data.getWindowProperties().id;
    harmonyShare.on('dataReceive', { windowId: mainWindowID, capabilities: [
      {
        'utd': uniformTypeDescriptor.UniformDataType.MEDIA,
        'maxSupportedCount': 5
      },
      {
        'utd': uniformTypeDescriptor.UniformDataType.FILE,
        'maxSupportedCount': 5
      }
    ] },
      (receiveTarget: harmonyShare.ReceivableTarget) => {
        if (!this.context) {
          return;
        }
        let knockX: number = 0;
        let knockY: number = 0;
        let hitIndex: number = -1;
        if (deviceInfo.apiAvailable('26.0.0')) {
          let info = receiveTarget.getInfo();
          if (info.coordinate) {
            knockX = info.coordinate.screenX;
            knockY = info.coordinate.screenY;
            const videoDataListTemp = AppStorage.get(AppConstants.VIDEO_DATA_LIST) as FileData[];
            hitIndex = this.hitTestFileItems(knockX, knockY, videoDataListTemp.length, HitTypes.TYPE_RECEIVE);
          }
        }
        // Process the received file data.
        receiveTarget.receive(fileUri.getUriFromPath(this.context.filesDir), {
          onDataReceived: (shareData: systemShare.SharedData) => {
            let shareRecords = shareData.getRecords();
            let videoDataList = AppStorage.get(AppConstants.VIDEO_DATA_LIST) as FileData[];
            shareRecords.forEach(async (record: systemShare.SharedRecord) => {
              if (!record.uri) {
                return;
              }
              // Get video thumbnails.
              let fileName = record.uri.split('/').pop()?.split('.')[0];
              let thumbPath: string = videoDataList[0].thumbnail;
              if (record.uri.endsWith('mp4') || record.uri.endsWith('mkv')) {
                thumbPath = record.uri.slice(0, record.uri.lastIndexOf('.')) + 'thumb.png';
                let result = await new FileUtil().getVideoThumbnail(record.uri, thumbPath);
                if (!result) {
                  thumbPath = videoDataList[0].thumbnail;
                }
              } else if (record.uri.endsWith('png') || record.uri.endsWith('jpg') || record.uri.endsWith('jpeg')) {
                thumbPath = record.uri;
              } else {
                thumbPath = videoDataList[0].thumbnail;
              }
              const insertFileData: FileData = {
                url: record.uri,
                name: fileName,
                description: record.description,
                thumbnail: thumbPath,
                index: videoDataList.length
              };
              if (hitIndex < 0) {
                videoDataList.push(insertFileData);
              } else {
                videoDataList.splice(hitIndex, 0, insertFileData);
              }
            });
          },
          onResult(resultCode: harmonyShare.ShareResultCode) {
            if (resultCode === harmonyShare.ShareResultCode.SHARE_SUCCESS) {
              Logger.info(TAG, 'receive file success');
            } else {
              Logger.error(TAG, 'receive failed ' + resultCode);
            }
          }
        });
      });
  })).catch((error: BusinessError) => {
    Logger.error(TAG, `failed to obtain the window. cause ${error.code} ${error.message}`);
  });
}
```

#### Precise Tap to Transfer

#### How to Develop

1. Verify the device version.
  During development, add double verification. Check whether the device is a PC and whether the system API version is 26.0.0 or later. If the conditions are not met, disable the precise Tap to Transfer logic and downgrade it to common Tap to Transfer sharing.
  ```
  public immersiveCallback(target: harmonyShare.SharableTarget) {
    if (deviceInfo.deviceType === '2in1' && deviceInfo.apiAvailable('26.0.0')) {
      this.immersiveCallbackPcFileList(target);
      return;
    }
    this.immersiveCallbackDefault(target);
  }
  ```
2. Adapt to trigger point location monitoring.
  Monitor the Tap to Transfer event based on the PC window ID, obtain the coordinates of the Tap to Transfer trigger point on the screen, and associate the image element position on the page to implement location matching and file insertion/sharing logic.
  - Reuse the original on('knockShare') and on('dataReceive') listening APIs.
  - The BaseCapabilityRegistry and RecvCapabilityRegistry configurations still need to be passed on the PC. The API calling rules are the same as those for common Tap to Transfer.
    ```
    public immersiveListeningPC() {
      if (canIUse('SystemCapability.Collaboration.HarmonyShare')) {
        window.getLastWindow(this.context).then((data) => {
          let mainWindowID: number = data.getWindowProperties().id;
          harmonyShare.on('knockShare', { windowId: mainWindowID }, (target: harmonyShare.SharableTarget) => {
            this.immersiveCallback(target);
          });
        }).catch((error: BusinessError) => {
          Logger.error(TAG, `getLastWindow failed ${JSON.stringify(error)}`);
        });
      }
    }
    ```
    ```
    window.getLastWindow(this.context).then(((data) => {
      let mainWindowID: number = data.getWindowProperties().id;
      harmonyShare.on('dataReceive', { windowId: mainWindowID, capabilities: [
        {
          'utd': uniformTypeDescriptor.UniformDataType.MEDIA,
          'maxSupportedCount': 5
        },
        {
          'utd': uniformTypeDescriptor.UniformDataType.FILE,
          'maxSupportedCount': 5
        }
      ] },
        (receiveTarget: harmonyShare.ReceivableTarget) => {
          // ...
        });
    })).catch((error: BusinessError) => {
      Logger.error(TAG, `failed to obtain the window. cause ${error.code} ${error.message}`);
    });
    ```
3. Service logic branch processing
  - Receiving device: In the **onDataReceived** callback, use the getInfo API to obtain the touch point position and insert data at the specified position or append data to the end of the list based on the trigger point position.
    ```
    let knockX: number = 0;
    let knockY: number = 0;
    let hitIndex: number = -1;
    if (deviceInfo.apiAvailable('26.0.0')) {
      let info = receiveTarget.getInfo();
      if (info.coordinate) {
        knockX = info.coordinate.screenX;
        knockY = info.coordinate.screenY;
        const videoDataListTemp = AppStorage.get(AppConstants.VIDEO_DATA_LIST) as FileData[];
        hitIndex = this.hitTestFileItems(knockX, knockY, videoDataListTemp.length, HitTypes.TYPE_RECEIVE);
      }
    }
    ```
  - Sending device: If no file is manually selected, the sending device uses the getInfo API to obtain the touch point position and matches the image based on the trigger point position. If no image is matched, the sharing process is terminated.
    ```
    private immersiveCallbackPcFileList(target: harmonyShare.SharableTarget) {
      let fileShare = AppStorage.get(AppConstants.FILE_SHARE) as number[];
      let videoDataList = AppStorage.get(AppConstants.VIDEO_DATA_LIST) as FileData[];
      let indicesToShare: number[] = [];
      let hitIndex: number = -1;
      if (fileShare && fileShare.length > 0) {
        indicesToShare = [...fileShare];
      } else {
        if (deviceInfo.apiAvailable('26.0.0')) {
          let info = target.getInfo().coordinate;
          if (!info) {
            return;
          }
          const knockX = info.screenX;
          const knockY = info.screenY;
          hitIndex = this.hitTestFileItems(knockX, knockY, videoDataList.length, HitTypes.TYPE_SEND);
        }
    
        if (hitIndex >= 0) {
          indicesToShare = [hitIndex];
        }
      }
    
      if (indicesToShare.length === 0) {
        return;
      }
      this.shareFiles(target, videoDataList, indicesToShare);
    }
    ```

#### System Blocking Policy

The receiving device complies with the unified rules when receiving data. For details, see [One-Step Access to Received Data on the Target Device](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/share-access-one-step).

#### Building Different Types of Sharing Data

To share a file using Tap to Transfer, you need to pay attention to the file type. The file type is transferred as a parameter when [initiating sharing](#section0997243321). The system provides standard data types to solve the problem of data type ambiguity during cross-device transmission. With unified data format identifiers, the receiving end can accurately identify file properties. For example, images are automatically matched with the gallery app for receiving, and document files are automatically matched with the file manager for receiving, implementing automatic binding between data and processing programs. If the **utd** of the passed sharing parameter is **uniformTypeDescriptor.UniformDataType.IMAGE** and the file is confirmed as an image file, the receiver stores the file in the gallery by default. If the **utd** of the passed sharing parameter is **uniformTypeDescriptor.UniformDataType.FILE**, the file is stored in the file manager by default. Some common types are preset in the system. For more types, see [Prebuilt UTDs](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/uniform-data-type-list).

| **File Name Extension** | **UTD-ID** | **MIME Type** | **Description** |
| --- | --- | --- | --- |
| .png | general.png | image/png | PNG image format. |
| .jpg, .jpeg, .jpe | general.jpeg | image/jpeg | JPEG image format. |
| .mp4, .mp4v, .mpeg4 | general.mpeg-4 | video/mp4, video/mp4v | MPEG-4 video format. |
| .avi, .vfw | general.avi | video/avi, video/msvideo, video/x-msvideo | Audio Video Interleave (AVI) video format. |
| .txt, .text | general.plain-text | text/plain | Text without specific encoding or identifier. |
| .doc | com.microsoft.word.doc | application/msword | Microsoft Word. |
| .xls | com.microsoft.excel.xls | application/vnd.ms-excel | Microsoft Excel. |
| .ppt | com.microsoft.powerpoint.ppt | application/vnd.ms-powerpoint | Microsoft PowerPoint. |
| ... | ... | ... | ... |

#### FAQs

#### Data is discarded during sharing, or a message is displayed indicating invalid data type.

The Share Kit supports content sharing and file sharing, but does not support mixed sharing of the two. During mixed sharing, data may be discarded or a message may be displayed indicating invalid data type. For details, please refer to [Unsupported Shared Data Type](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/share-faq-2).

#### Sample Code

- Tap to Transfer for Files Using Share Kit
