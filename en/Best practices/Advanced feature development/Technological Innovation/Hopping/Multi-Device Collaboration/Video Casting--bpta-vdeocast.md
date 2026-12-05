---
title: "Video Casting"
source: https://developer.huawei.com/consumer/en/doc/doccenter-advanced-features/bpta-vdeocast
fileName: bpta-vdeocast
lang: en
section: "Best practices > Advanced feature development > Technological Innovation > Hopping > Multi-Device Collaboration"
updated: "2026-11-23 13:48:00"
---
# Video Casting

#### Overview

This function allows users to cast audios and videos from mobile phones to other devices (such as PCs/2-in-1 devices, and HUAWEI Vision) for playback, enabling seamless switching and smooth viewing. To simplify the development process, the system provides a standardized audio and video casting solution. Developers only need to configure resource information, listen to the casting status, and implement playback control (such as play and pause) to quickly integrate this function.

This topic describes how to efficiently use the system casting components and APIs to implement video casting based on actual cases, helping developers improve development efficiency. The key steps are as follows:

- Accessing the media controller: The media controller provides a playback management module for background management of application playback tasks. It is a prerequisite for casting access.
- Controlling the remote device status from the local end: You can directly manage the playback status, progress, volume, and other controls on the remote device through smartphones.
- Returning the remote video status to the local end: The playback progress is synchronized to smartphones in real time.
- Video resource switching and device switching: Video switching and casting device switching are supported during casting.

**Device restrictions**

For details about the version, device, and usage restrictions, see [Restrictions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/distributed-playback-guide#restrictions).

#### User Experience

**Experience videos**

**User journey**

This topic provides two playback modes: local playback and video casting. The following table shows the user journey and interaction flow. Users can play videos either locally or remotely. In casting mode, users can control playback via the remote control UI, including fast-forward or rewind, video selection or switching to the previous or next, volume adjustment (supporting physical key control), and progress bar seeking. When integrating the application, refer to this topic as needed and complete the [Application Development Preparations](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview) to verify basic functionalities and ensure a consistent user experience.

| User Operation Phase | 1. Local Video Playback and Control | 2. Media Controller-Based Local Playback Control | 3. Casting Integration | 4. Application-Based Remote Device Control |
| --- | --- | --- | --- | --- |
| Expected Behavior | 1. The local video plays normally. 2. The local video is controlled properly (video switching, speed, volume, progress, etc.). | 1. The video status of the media controller is the same as the local video. 2. The media controller controls local playback (video switching, speed, volume, progress, etc.). | 1. Initial connection authentication is completed. 2. A device is selected for casting. | 1. The local status is consistent with the remote one. 2. The local media controller can remotely control the remote playback for video switching, speed, volume, progress, etc. 3. Remote playback control via the application can also be performed for video switching, speed, volume, progress, etc. |
|  | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/17/v3/zXgEhFSHRxK1oH0eponOyg/en-us_image_0000002823965457.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=7968BF13EA283A061D8396547F97C5AA753487E0A4ECF189BF039A0F4FF1E4C9) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/Y8-LIUf9QXqqsX77-Nagww/en-us_image_0000002823965463.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=D416284D38977E35A59102C62A2A392DF0C42EFFE62752C0F676C28C533F298A) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d9/v3/OXpUElrmQcWotozh_KDxaw/en-us_image_0000002795405472.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=91CA0FF3A37858441595F1E7DD65191AEE54EF286D49522DC2E6DBA3CEE79736) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/RApUN-HhRfKLGz4Vys7pnw/en-us_image_0000002823965453.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=E1ED2AFD7764F7ABC12A0D1B4CEE7D4F2FF1A878430610C08DAC585AE1FB47DD) |

#### How to Implement

**Definitions**

| **Concept** | **Description** |
| --- | --- |
| **[AVSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avsession)** | The audio-video control service responsible for unified management of all audio and video activities within the system. |
| **[AVCastPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-multimedia-avcastpicker)** | A system-level casting component that is embeddable in application UI. After users tap this component, the system initiates device discovery, connection, authentication, etc. The application only needs to handle related callback information via APIs. |
| **[AVCastController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avcastcontroller)** | An application-initiated API used to control remote playback after casting. It can be used to support capabilities such as play, pause, volume adjustment, playback mode setting, and playback speed control. |

The casting function establishes a device connection through **AVSession**, and the AVCastController controls remote playback. For details, see the [Working Principles](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/distributed-playback-overview#working-principles).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/w6GsYSd_RtuA-m63dwoCbQ/en-us_image_0000002795405466.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=1AC9BE7E82A094DC5F063CD0E7A6704E639CD0ACE9C7D3935F56648D9F5EF5AE)

#### Module Design

It is recommended that the following three modules are encapsulated for applications:

- VideoPlayerController: an application-encapsulated local video controller for managing local video playback, including pause, play, progress, volume, and speed.
- VideoSessionController: an application-encapsulated media session controller for synchronizing video status between applications and the media controller. It is also used to initiate and terminate casting by switching devices.
- VideoCastController: an application-encapsulated casting controller for managing remote video playback, including pause, play, progress, volume, and speed.

To complete video casting, it is recommended to follow the integration flow outlined below. The local video display and control may be implemented according to specific functional requirements, using available video playback solutions such as the [Video Playback (Video)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-components-video-player), [Using AVPlayer to Play Videos (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-playback), or [Using AVPlayer to Play Videos (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-ndk-avplayer-for-video-playback). The following describes how to access the media controller.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/FriXFWw0Tb6RTtpVne-w1g/en-us_image_0000002824005451.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=011890E06DA1C9C999E51DE23BF557B3DF3F7C5CBAF4B9B8200F9CB91C78DD70)

#### Accessing the Media Controller

The casting function depends on the media controller. Therefore, accessing the media controller is required for video casting. The media controller not only manages playback on the local device but also supports remote playback control. This section outlines the process of integrating the media controller into an application.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/y7nOSBQhT62pGME8Fe9Ssw/en-us_image_0000002823965467.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=95EE377F1D66466D79D013677E429060590BBA3D7FAEE62EBE1F095BABD60929)

#### Initializing AVSession

1. Create an AVSession of the video type using avSession.createAVSession().
2. Set a continuous background task to ensure that the playback does not stop even when the application is switched to the background.
3. Set a WantAgent instance for launching the Ability using videoSession.setLaunchAbility().
4. Activate the videoSession using videoSession.activate().

```
let videoSession = await avSession.createAVSession(context, 'VIDEO_SESSION', 'video');
// Create a background task.
BackgroundTaskManager.startContinuousTask(context);
const wantAgentInfo: wantAgent.WantAgentInfo = {
  wants: [
    {
      bundleName: context.abilityInfo.bundleName,
      abilityName: context.abilityInfo.name
    }
  ],
  operationType: wantAgent.OperationType.START_ABILITIES,
  requestCode: 0,
  wantAgentFlags: [wantAgent.WantAgentFlags.UPDATE_PRESENT_FLAG]
};
let agent = wantAgent.getWantAgent(wantAgentInfo);
videoSession.setLaunchAbility(agent);
videoSession.activate();
return new VideoSessionController(videoSession);
```

#### Setting AVSession Metadata

Upload metadata to be displayed in the media controller using [VideoSession.setAVMetadata()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avsession#setavmetadata10). The metadata includes the media ID (**assetId**), title (**title**), image displayed (**mediaImage**), and media duration (**duration**).

```
let metadata: avSession.AVMetadata = {
  assetId: `${curSource.index}`,
  title: curSource.name,
  mediaImage: headPixel,
  duration: duration,
  filter: avSession.ProtocolType.TYPE_DLNA | avSession.ProtocolType.TYPE_CAST_PLUS_STREAM
};
await this.videoSession.setAVMetadata(metadata);
```

#### Synchronizing the Playback Status to the Media Controller

Once the metadata is set, the media controller will display the progress bar and automatically calculates the playback progress. However, certain playback status change (such as pause, play, and seek), volume adjustment, and speed setting will not be automatically synchronized to the media controller. To ensure the status consistency between the two ends, developers have to actively listen to local playback status changes and actively report updated statuses to the media controller.

Below is the sample code for updating the videoSession status. Note that to update the progress status, both updateTime (the current timestamp) and the elapsedTime (the current playback position) must be provided.

```
await this.videoSession.setAVPlaybackState({
  state: state === 'playing' ? avSession.PlaybackState.PLAYBACK_STATE_PLAY :
  avSession.PlaybackState.PLAYBACK_STATE_PAUSE,
});
```

#### Controlling Application Playback in the Media Controller

When users perform operations (such as play, pause, stop, seek, fast-forward, and rewind) in the media controller, these operations will not be automatically synchronized to the app. Developers have to actively listen for control events using **avSession.on()** and update the playback status of the app in the callback function to ensure synchronization. For example, call the **play()** method of the local player upon receiving a play command; adjust the playback progress upon receiving a seek command. In this way, the operation statuses of both ends remain fully consistent.

```
this.videoSession.on('play', () => avPlayerController.setAVPlayerPlaying());
this.videoSession.on('pause', () => avPlayerController.setAVPlayerPause());
```

It is recommended to destroy all **on()** event listeners registered here using the **videoSession.off()** event when the playback page is exited.

#### Basic Casting Functions

To ensure that the casting function works properly, the application must complete the [AVSession Initialization](#section15774202314195) of the media controller before initiating casting. Otherwise, the casting function will not be available.

#### Creating a Casting Task

After a casting task is created, the remote device will begin video playback, while playback on the local device will stop and the page will navigate accordingly.

When creating a casting task, the application needs to call **setExtras()** to notify the system that the casting is available, draw the **AVCastPicker**, and set up a video session to listen for device change events. After the user taps the **AVCastPicker** component, a semi-modal device selection panel appears. Once a device is selected, the application needs to set the media information for casting and call prepare and start to begin playback. The sequence diagram is as follows.

**Sequence Diagram**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/62/v3/5LUrNQIFT2iWiLZr6LPdtQ/en-us_image_0000002795565412.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=D2AA36EE82B825D98BEED6FBDE7DED1D3D80848EFDA60916857496110CFBDF5A)

**How to Develop**

1. After the video session is created and before initiating casting, the application must declare its support for casting.
  ```
  await videoSession.setExtras({
    'requireAbilityList': ['url-cast']
  })
  ```
2. Draw the AVCastPicker component for casting. After the user taps it, a semi-modal device selection panel appears.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/SgKdHsSMSvao_bud02yPiw/en-us_image_0000002795405478.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=2AABF9757848AD2C40B613B4581893FA9234994AA9277265286F00DDE7DC8116)
  ```
  AVCastPicker({
    normalColor: Color.White,
    pickerStyle: AVCastPickerStyle.STYLE_PANEL,
    sessionType: 'video',
    // ...
  })
  ```
3. When a user selects a device and successfully switches the device, the videoSession.on('outputDeviceChange') event is triggered. The application can choose to stop local playback and navigate to the remote control page (or continue local playback). From this point on, the media controller automatically takes over the playback control of the remote device, and no additional settings are required.
  ```
  try {
    videoSession.on('outputDeviceChange', async (connectState: avSession.ConnectionState,
      device: avSession.OutputDeviceInfo) => {
      hilog.info(0x0000, TAG, `device ${JSON.stringify(device)}`);
      hilog.info(0x0000, TAG, `connectState ${JSON.stringify(connectState)}`);
      if (this.avSessionController) {
        this.avSessionController.connectionState = connectState;
        this.avSessionController.deviceName = device.devices[0].deviceName;
      }
      this.connectionState = connectState;
      this.deviceName = device.devices[0].deviceName;
      // The linked device is a remote device.
      if (device.devices[0].castCategory === avSession.AVCastCategory.CATEGORY_REMOTE &&
        connectState === avSession.ConnectionState.STATE_CONNECTED) {
        // Page jump
        this.remoteControlPathStack.replacePath({ name: 'detail', param: this.currentTime });
        this.castingList.push(this.videoType);
        await this.releaseAVPlayer();
        // The linked device is the local device.
      } else if (device.devices[0].castCategory === avSession.AVCastCategory.CATEGORY_REMOTE &&
        connectState === avSession.ConnectionState.STATE_DISCONNECTED) {
        if (this.avCastController) {
          await this.avCastController.releaseAVCast();
          await this.avSessionController!.stopCasting();
          this.avCastController = undefined;
        }
      }
      else if (device.devices[0].castCategory === avSession.AVCastCategory.CATEGORY_LOCAL) {
        this.remoteControlPathStack.clear();
        let videoType = this.castingList[0];
        this.castingList = [];
        let videoPlayParam = new VideoPlayParam(videoType, 0, this.avplayerContinueIndex);
        this.videoPlayPathStack.replacePath({ name: 'detail', param: videoPlayParam });
        if (this.avCastController) {
          await this.avCastController.releaseAVCast();
          await this.avSessionController!.stopCasting();
          this.avCastController = undefined;
        }
      }
    })
  } catch (error) {
    let err = error as BusinessError
    if (err.code) {
      hilog.error(0x0000, TAG, 'testTag', 'init AVCast picker failed, cause: %{public}s', JSON.stringify(err));
    }
  }
  ```
4. Set resources for the avCastController component. Complete the following three steps to enable video casting on the remote device. The following uses network resources as an example.
  1. Create an AV session using avSession.AVQueueItem. The assetId (ID of the playlist, defined by the application), title (media title), artist (media album author), mediaUri (media URI), mediaType (media type), mediaImage (media image pixel data), and duration (media playback duration) need to be provided.
  2. Prepare the media for playback using avCastController.prepare(playItem) to load and buffer media resources.
  3. avCastController.start(playItem) ditto starts the media for playback.
    ```
    let playItem: avSession.AVQueueItem = {
      itemId: videoIndex,
      description: {
        assetId: 'VIDEO-' + JSON.stringify(videoIndex) + '-' + JSON.stringify(token),
        title: this.videoDataArray[videoIndex].name,
        subtitle: 'video',
        mediaUri: this.videoDataArray[videoIndex].url as string,
        mediaType: 'VIDEO',
        mediaImage: imgPixel,
        startPosition: startPosition,
        duration: this.videoDataArray[videoIndex].duration
      }
    };
    await this.avCastController.prepare(playItem).catch((err: BusinessError) => {
      hilog.error(0x0000, TAG,
        `avCastController prepare failed, errCode = ${err.code}, errMessage = ${err.message}.`);
    });
    // ...
    await this.avCastController.start(playItem).catch((err: BusinessError) => {
      hilog.error(0x0000, TAG,
        `avCastController start failed, errCode = ${err.code}, errMessage = ${err.message}.`);
    });
    ```
  To cast local resources, the sandbox file must be opened and **fd** should be passed to **fdSrc**.
  ```
  let file = await fileIo.open(context.filesDir + '/' + this.videoDataArray[videoIndex].url);
  let avFileDescriptor: media.AVFileDescriptor = { fd: file.fd };
  let playItem: avSession.AVQueueItem = {
    itemId: videoIndex,
    description: {
      assetId: 'VIDEO-' + JSON.stringify(videoIndex) + '-' + JSON.stringify(token),
      title: this.videoDataArray[videoIndex].name,
      subtitle: 'video',
      mediaType: 'VIDEO',
      mediaImage: imgPixel,
      fdSrc: avFileDescriptor,
      startPosition: startPosition,
      duration: this.videoDataArray[videoIndex].duration
    }
  };
  await this.avCastController.prepare(playItem).catch((err: BusinessError) => {
    hilog.error(0x0000, TAG,
      `avCastController prepare failed, errCode = ${err.code}, errMessage = ${err.message}.`);
  });
  // ...
  await this.avCastController.start(playItem).catch((err: BusinessError) => {
    hilog.error(0x0000, TAG,
      `avCastController start failed, errCode = ${err.code}, errMessage = ${err.message}.`);
  });
  ```

#### Device Switching

Device switching depends on the device change event listened via a video session. Casting can be terminated or switched to another device via **stopCasting**, or switched directly using [avCastPicker.select()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avcastpickerhelper#select14). Both actions trigger the [videoSession.on('outputDeviceChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avsession#onoutputdevicechange10) event. When switching to remote device playback, the local device should navigate to the remote control UI. When switching back to local playback, casting should be stopped and the application should navigate to the video playback page. The application sequence diagram is shown below.

**Sequence Diagram**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/TQzZlwY6SJeIRXzGCgUy4A/en-us_image_0000002795565406.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C9368419CABD0D2939A06E8427053BD4A8D0A07D38CF5615847268C59D63B32)

**How to Develop**

Device switching can be performed directly using **AVCastPicker**. The system automatically displays a semi-modal device selection panel, allowing users to choose the target device and complete the switch. Developers do not need to handle any additional processing logic. Device switching can also be performed via [avCastPicker.select()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avcastpickerhelper#select14).

When the device is switched, the [videoSession.on('outputDeviceChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avsessioncontroller#onoutputdevicechange10) event is triggered. Developers can handle the switching logic in the callback: if the target is a remote device, navigate to the remote control page; if switched back to the local device, resume local playback for seamless playback control across devices.

```
try {
  videoSession.on('outputDeviceChange', async (connectState: avSession.ConnectionState,
    device: avSession.OutputDeviceInfo) => {
    hilog.info(0x0000, TAG, `device ${JSON.stringify(device)}`);
    hilog.info(0x0000, TAG, `connectState ${JSON.stringify(connectState)}`);
    if (this.avSessionController) {
      this.avSessionController.connectionState = connectState;
      this.avSessionController.deviceName = device.devices[0].deviceName;
    }
    this.connectionState = connectState;
    this.deviceName = device.devices[0].deviceName;
    // The linked device is a remote device.
    if (device.devices[0].castCategory === avSession.AVCastCategory.CATEGORY_REMOTE &&
      connectState === avSession.ConnectionState.STATE_CONNECTED) {
      // Page jump
      this.remoteControlPathStack.replacePath({ name: 'detail', param: this.currentTime });
      this.castingList.push(this.videoType);
      await this.releaseAVPlayer();
      // The linked device is the local device.
    } else if (device.devices[0].castCategory === avSession.AVCastCategory.CATEGORY_REMOTE &&
      connectState === avSession.ConnectionState.STATE_DISCONNECTED) {
      if (this.avCastController) {
        await this.avCastController.releaseAVCast();
        await this.avSessionController!.stopCasting();
        this.avCastController = undefined;
      }
    }
    else if (device.devices[0].castCategory === avSession.AVCastCategory.CATEGORY_LOCAL) {
      this.remoteControlPathStack.clear();
      let videoType = this.castingList[0];
      this.castingList = [];
      let videoPlayParam = new VideoPlayParam(videoType, 0, this.avplayerContinueIndex);
      this.videoPlayPathStack.replacePath({ name: 'detail', param: videoPlayParam });
      if (this.avCastController) {
        await this.avCastController.releaseAVCast();
        await this.avSessionController!.stopCasting();
        this.avCastController = undefined;
      }
    }
  })
} catch (error) {
  let err = error as BusinessError
  if (err.code) {
    hilog.error(0x0000, TAG, 'testTag', 'init AVCast picker failed, cause: %{public}s', JSON.stringify(err));
  }
}
```

#### Returning the Remote Video Status to the Local End

When the video is played on a remote device, the application needs to listen to the remote video playback status and synchronize it to the local end for control. Whether the playback is controlled by the remote device or the local media controller, the remote playback status will be directly changed, and the [avCastController.on('playbackStateChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avcastcontroller#onplaybackstatechange10) event is triggered. The application sequence diagram is shown below.

**Sequence Diagram**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/b6hJvvZVRnqDUwasw_KG6g/en-us_image_0000002823965469.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=1CBCE2D4F22C0C3894DF3CFC19B740AC3858620778A015F4E488AAC23E83AA04)

**How to Develop**

When the remote video playback status needs to be synchronized to the local remote control UI, [avCastController.on('playbackStateChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avcastcontroller#onplaybackstatechange10) can be used to listen to status changes and filters can be applied to target specific statuses.

It is recommended that the **@Track** decorator be used to mark frequently changing status variables, enabling pages to automatically respond to data updates. This mechanism can be used to obtain the playback status (such as play or pause), volume, total duration, and playback speed. The following code demonstrates how to obtain the playback status:

```
@Observed
export class VideoCastController {
  @Track state: avSession.PlaybackState = avSession.PlaybackState.PLAYBACK_STATE_INITIAL;
  // ...
  /**
   * Sets up AV cast playback state change callbacks.
   * Handles playback completion, position updates, volume changes and errors.
   */
  setAVCastCallback() {
    this.avCastController.on('playbackStateChange', ['state'], async (playbackState: avSession.AVPlaybackState) => {
      if (playbackState.state) {
        this.state = playbackState.state;
      }
    });
    // ...
  }

  // ...
}
```

#### Controlling the Remote Device Status on the Local End

**Sequence Diagram**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/9xGqmtbEQDC1xbCxcAaDMQ/en-us_image_0000002795565402.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=E73829271D1703800AF5168A070D520B4A8C785A82E977655D76B6DD4CD05CD7)

**How to Develop**

The remote device status can be controlled via the [avCastController.sendControlCommand()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avcastcontroller#sendcontrolcommand10) API, which supports plenty of playback control commands, including pause, stop, next, previous, fast-forward, rewind, seek, volume adjustment, and speed setting. Different functions can be invoked by modifying the **command** field. For the mapping between specific commands and their corresponding functionalities, refer to [AVCastControlCommandType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-t#avcontrolcommandtype10).

```
public async setAVCastPlay() {
  let avCommand: avSession.AVCastControlCommand = { command: 'play' };
  await this.avCastController.sendControlCommand(avCommand);
}
```

When controlling the seek, volume adjustment, and speed setting, the time (in ms), volume, and speed parameters need to be provided.

```
public async setAVCastSeek(timeMS: number) {
  let avCommand: avSession.AVCastControlCommand = { command: 'seek', parameter: timeMS };
  await this.avCastController.sendControlCommand(avCommand);
}

public async setAVCastVolume(volume: number) {
  let avCommand: avSession.AVCastControlCommand = { command: 'setVolume', parameter: volume };
  await this.avCastController.sendControlCommand(avCommand);
}

public async setAVCastSpeed(speed: media.PlaybackSpeed) {
  let avCommand: avSession.AVCastControlCommand = { command: 'setSpeed', parameter: speed };
  await this.avCastController.sendControlCommand(avCommand);
}
```

#### Resource Switching

When the current episode ends or the user switches videos, you only need to reset the media resource instead of disconnecting.

1. Create avSession.AVQueueItem.
2. Create avCastController.prepare(playItem).
3. Create avCastController.start(playItem).
  ```
  let playItem: avSession.AVQueueItem = {
    itemId: videoIndex,
    description: {
      assetId: 'VIDEO-' + JSON.stringify(videoIndex),
      title: this.videoDataArray[videoIndex].name,
      subtitle: 'video',
      mediaUri: this.videoDataArray[videoIndex].url as string,
      mediaType: 'VIDEO',
      mediaImage: imgPixel,
      startPosition: startPosition,
      duration: this.videoDataArray[videoIndex].duration
    }
  };
  await this.avCastController.prepare(playItem);
  await this.avCastController.start(playItem);
  ```

#### Extended Functions

#### Floating Ball

It is recommended that applications integrate the floating ball to allow users to quickly return to the casting page for operation control. Below shows the implementation effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/SPdri7xaRlSjv4adEPFSSw/en-us_image_0000002824005445.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=F3971FA78980884D321F7AC4B7581C87B7688613C41EADCAF38E6CC676072D94)

This can be achieved by setting overlays over pages.

```
.overlay(this.OverlayNode(), {
  align: Alignment.BottomEnd,
  offset: { x: -24,
    y: -136 }
})
```

```
@Builder
OverlayNode() {
  // ...
}
```

#### Synchronizing Physical Key Volumes from Smartphones to Mobile Devices

Volume synchronization is achieved through focus management and key event listening on the remote control page. Specifically, when the remote control page gains focus, the volume up and down key events are monitored. In the event callback, the volume adjustment function is invoked and the media controller status is updated accordingly. A typical implementation example is as follows:

```
let upOptions: inputConsumer.KeyPressedConfig = {
  key: KeyCode.KEYCODE_VOLUME_UP,
  action: 1,
  isRepeat: true,
}
inputConsumer.on('keyPressed', upOptions, async () => {
  if (this.avCastPlayerController) {
    console.log('currentVolume' + JSON.stringify(this.currentVolume));
    let volume = this.currentVolume + 10;
    await this.avCastPlayerController.setAVCastVolume(volume);
  }
})
let downOptions: inputConsumer.KeyPressedConfig = {
  key: KeyCode.KEYCODE_VOLUME_DOWN,
  action: 1,
  isRepeat: true,
}
inputConsumer.on('keyPressed', downOptions, async () => {
  if (this.avCastPlayerController) {
    let volume = this.currentVolume - 10;
    if (volume < 0) {
      await this.avCastPlayerController.setAVCastVolume(0);
    }
    await this.avCastPlayerController.setAVCastVolume(volume);
  }
})
```

#### Switching from Screen Projection to Casting

Users initiate wireless projection to mirror mobile phones and other devices to large screens, and then launch a video application to start playback. In this case, the system automatically switches to resource casting. For details, see [Automatic Switching to Resource Casting](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/distributed-playback-guide#automatic-switching-to-resource-casting). Currently, casting does not support the video bullet comment. If an application prioritizes the bullet comment experience, it may choose not to integrate this function.

#### FAQs

#### Progress Inconsistency Across Media Controller, Local Application, and Remote Casting

**Symptom**

During casting, the progress bars are displayed on the local end, remote end, and media controller. However, inconsistencies in playback positions may occur across the three.

**Solution**

1. The progress on the remote end and media controller is automatically synchronized. No additional configuration is required.

2. The local end should listen to the progress events from the remote device for update and synchronization. During control, **avCastController.sendControlCommand(avCommand)** is invoked to change the playback status and progress. The local display status should not be updated proactively.

**Reference**

[Returning the Remote Video Status to the Local End](#section13876193232918)

#### AVCastPicker Fails to Detect Devices During Casting

**Symptom**

No target device is detected when using **AVCastPicker** for casting.

**Solution**

1. Verify the status of the remote device. It cannot be detected when the screen is locked or turned off.
2. Access AVSession.
3. Check whether the media information is properly set in the application.
4. Ensure that AVSession is not destroyed or rebuilt during the display via AVCastPicker.
5. After AVSession is accessed, the application should explicitly declare its support for casting.
  ```
  await videoSession.setExtras({
    'requireAbilityList': ['url-cast']
  })
  ```
6. Check whether the device is filtered.

#### Black Screen on the Remote Device After Casting

**Symptom**

After casting, the remote screen turns black and fails to play the video.

**Solution**

1. Check whether the metadata is correctly configured.

2. Call **prepare()** and **start()**.

#### Media Controller Buttons Are Grayed Out After Casting

**Symptom**

After casting, the media controller buttons are grayed out and cannot be used for control.

**Solution**

For play, pause, and volume change: listen to **AVCastController.on('playbackStateChange')**.

For previous video: listen to **AVCastController.on('playPrevious')**.

For next video: listen to **AVCastController.on('playNext')**.

For fast-forward, rewind, and progress bar: listen to **AVCastController.on('seekDone')**.

#### AVCastPicker Cannot Directly Switch Resources

**Symptom**

Once video A is successfully cast, clicking **AVCastPicker** on the playback page of video B only invokes a device-switching semi-modal page for video A.

**Solution**

During video casting, the application can draw a AVCastPicker button and invoke the [Resource Switching](#section1133113013013) function to implement it in the click event.

#### Sample Code

- Video Casting
