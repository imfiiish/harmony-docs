---
title: "Audio Casting"
source: https://developer.huawei.com/consumer/en/doc/doccenter-advanced-features/bpta-audio-cast
fileName: bpta-audio-cast
lang: en
section: "Best practices > Advanced feature development > Technological Innovation > Hopping > Multi-Device Collaboration"
updated: "2026-11-23 13:48:09"
---
# Audio Casting

#### Overview

This function allows users to effortlessly stream audio and video from their mobile devices to other devices (such as PCs, 2-in-1 devices, and HUAWEI Vision) for playback, facilitating seamless device switching without the use of cables. To simplify the development process, the system provides a standardized audio and video casting solution. You only need to configure resource information, listen for the casting state, and implement playback control (such as play and pause) to quickly integrate this function.

This topic describes how to efficiently use the system casting components and APIs to implement audio casting based on actual cases. The key steps are as follows:

- Integration with media controller: The media controller provides unified audio and video management as well as backend control functions necessary for casting access.
- Casting initiation: By calling the device selection API of the casting component and registering a device-change event listener for the media session, you can smoothly transfer audio and video content from a mobile phone to a designated remote device for playback.
- [Local control of remote audio playback](#section23051450141317): You have direct control over the audio playback state on the remote device from your mobile phone, enabling you to play, pause, and track playback progress seamlessly.
- Remote audio playback state returning: The playback state on the remote device is synchronized in real-time with the mobile phone, encompassing the play/pause state and playback progress.
- Resource switching and casting audio quality switching: You can switch between different audio content and audio quality during casting.

For details about the casting device specifications and restrictions, see [Restrictions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/distributed-playback-guide#restrictions).

#### User Experience

**Experience videos**

**Figure 1**Audio casting process

**User journey**

You can play audio either locally or remotely. In casting mode, you can manage audio playback on the remote device from the local player page or media controller. Functions include playing, pausing, seeking, skipping to the previous or next track, and switching audio sources. The table below shows the interaction process. When integrating the application, refer to this topic as needed and complete the [Application Development Preparations](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview) to verify basic functionalities and ensure a consistent user experience.

| User Operation Phase | Local Audio Playback Control | Media Controller–Based Local Audio Playback Control | Audio Casting Integration | Local Control of Remote Audio Playback |
| --- | --- | --- | --- | --- |
| Expected results | The local audio plays properly. The local audio playback can be controlled on the local player page. | The audio playback state on the media controller is consistent with that on the local device. The local audio playback can be controlled on the media controller. | The initial connection authentication is implemented. The casting device selection is implemented. | The audio playback state on the remote device is consistent with that on the local device. The audio playback on the remote device can be controlled from the local player page. The audio playback on the remote device can be controlled from the media controller. |
| Operation instructions | **Figure 2**   ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/1TMbDCGcQ5K2OwqqENdu3g/en-us_image_0000002795564392.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4485501129C2E6AE2301CE4ADE9560EC4241D0734B450DA16763CEF28F90A76) | **Figure 3**   ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/lgBJQMLnQny81HIvsNAJsg/en-us_image_0000002795404450.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=68D920981C976C61A97E9BEB437C929978E6AB18810B047ADB7DFA9A6456C353) | **Figure 4**   ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/ApLPOR4IQpacl3w2joKYhA/en-us_image_0000002795404458.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=D2765736839CC089D798979DC45864912F078BB787BE98746333A699BBE87AAB) | **Figure 5**   ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/wS5nOdzbSSKiQb_uamR-xg/en-us_image_0000002823964437.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=476695598D062D9DFF2C5618B88D99D037396F0CE4EA88EA6D6646A4A3ACB5A7) |

#### How to Implement

**Definitions**

| Concept | Description |
| --- | --- |
| [Audio and Video Session (AVSession) Kit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avsession) | The audio-video control service responsible for unified management of activities of all audio and video accessed to the media controller. |
| [AVCastPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-multimedia-avcastpicker) | System-level casting component, which can be embedded into the UI component of an application. After you tap this component, the system performs device discovery, connection, and authentication. The application only needs to call APIs to obtain the casting related callback. |
| [AVCastController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avcastcontroller) | API initiated by an application to control remote playback after casting. It can be used to play, pause, seek, and skip to the previous or next track. |

The casting function is achieved through the collaboration of AVSession and AVCastController. AVSession establishes device connections, while AVCastController sends control instructions to the Cast+ service. You should concentrate on two main phases: monitoring device connections with AVSession and managing remote audio playback and state synchronization with AVCastController. For details, see [Working Principles](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/distributed-playback-overview#working-principles).

**Figure 6**Audio and video casting working principles 
 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/EhK0KoJZSxyxBri7l6y2Ig/en-us_image_0000002795564394.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=A0689026391CEFB13BAEA76DA6BD81E89F277430E1A0067F35BADDFA7DC6AFC4)

#### Module Design

It is recommended that the following three modules be encapsulated for applications:

- Local audio controller: plays, pauses, skips to the previous or next track, and controls the playing progress of audio played on the local device.
- Media session controller: connects the audio played on the local device to the media controller, enabling the application to start casting, stop casting, and synchronize playback state with the media controller.
- Audio casting controller: plays, pauses, skips to the previous or next track, and controls the playing progress of audio played on the remote device.

Implement the audio casting function by referring to the process figure below. For details about local audio playback and control, see [Using AVPlayer to Play Audio (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-avplayer-for-playback) and [Using AudioRenderer for Audio Playback](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-audiorenderer-for-playback). The instructions described here start from the integration to the media controller.

**Figure 7**Audio casting integration process 
 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/NXsyngZbSIGmQbD-c1VhHg/en-us_image_0000002795564398.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=531B6F6B934B486BE143AB3C0850796FDF06F48CAA3FF5F14D5D94EA9D38753C)

#### Integration with the Media Controller

[AVSession Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avsession-overview) is used to centrally manage all audio and video activities within the system. You utilize the media controller to enable casting functionality, allowing playback control on both local and remote devices.

**Figure 8**Controlling audio playback on the media controller 
 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/8GF1SqVcRWmrCFNFB9RGPw/en-us_image_0000002795404452.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F367DFD3FC83A0BF83445E0D41ECF541A8DD1C2051821FBCFD5B4772290DF39)

This application exchanges information with the system media controller through AVSession. Upon creating and initializing the AVSession instance, the application is required to set session metadata using [setAVMetaData()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avsession#setavmetadata10), synchronize the current playback state with the media controller through [setAVPlaybackState()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avsession#setavplaybackstate10), and establish an event listener with **on('controlCommand')** to promptly handle audio operation events from the media controller. This approach enables bidirectional state synchronization between the application and the media controller, guaranteeing data consistency on both ends. The following describes the process of integrating the media controller with an application.

#### AVSession Initialization

1. Create an AVSession instance whose session type is audio by calling avSession.createAVSession().
  ```
  this.AVSession = await avSession.createAVSession(this.context, "PLAY_AUDIO", 'audio');
  ```
2. Set a WantAgent instance for launching the Ability using AVSession.setLaunchAbility().
  ```
  let wantAgentInfo: wantAgent.WantAgentInfo = {
    wants: [
      {
        bundleName: this.context.abilityInfo.bundleName,
        abilityName: this.context.abilityInfo.name
      }
    ],
    actionType: wantAgent.OperationType.START_ABILITIES,
    requestCode: 0,
    wantAgentFlags: [wantAgent.WantAgentFlags.UPDATE_PRESENT_FLAG]
  };
  wantAgent.getWantAgent(wantAgentInfo).then((agent) => {
    if (this.AVSession) {
      this.AVSession.setLaunchAbility(agent);
    }
  }).catch(() => {
    hilog.error(0x0000, TAG, `getWantAgent failed.`);
  });
  ```
3. Activate AVSession by calling AVSession.activate().
  ```
  await this.AVSession.activate();
  ```

#### AVSession Metadata Setting

Upload metadata by calling [AVSession.setAVMetadata()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avsession#setavmetadata10) to display audio information such as media ID (**assetId**), title (**title**), image (**mediaImage**), and duration (**duration**) on the media controller.

```
let metadata: avSession.AVMetadata;
// ...
  metadata = {
    assetId: 'AUDIO-' + JSON.stringify(this.musicIndex),
    title: this.songList[this.musicIndex].title,
    artist: this.songList[this.musicIndex].singer,
    filter: avSession.ProtocolType.TYPE_DLNA | avSession.ProtocolType.TYPE_CAST_PLUS_STREAM,
    mediaImage: mediaImage,
    duration: this.getDuration(),
  };
  // ...
if (this.AVSession) {
  await this.AVSession.setAVMetadata(metadata);
}
```

#### Application Playback State Synchronization to the Media Controller

After setting metadata, you need to proactively listen for the changes of the local audio playback state (such as playing, pausing, skipping to the previous or next track, and seeking) and synchronize the changes to the media controller to ensure that the playback state is consistent on the local and remote devices.

In the following sample code, the application calls the play/pause method of the local player and updates the play/pause state on the media controller through AVSession to synchronize the audio playback state on both ends.

```
await this.AVSession?.setAVPlaybackState({
  state: isPlay ? avSession.PlaybackState.PLAYBACK_STATE_PLAY :
  avSession.PlaybackState.PLAYBACK_STATE_PAUSE,
});
```

When updating the playback progress, you need to transfer the audio playback progress (**elapsedTime**) and current timestamp (**updateTime**). The following is the sample code:

```
await this.AVSession?.setAVPlaybackState({
  position: {
    elapsedTime: position,
    updateTime: new Date().getTime()
  }
});
```

#### Application Playback Control via the Media Controller

When you perform operations on audio playback (such as playing, pausing, skipping to the previous or next track, and seeking) in the media controller, these operations are not automatically synchronized to the application. You need to use **AVSession.on('controlCommand')** to listen for these operation events and update the playback state of the application in the callback function to ensure that the playback state of the application is consistent with that of the media controller.

In the following sample code, the application listens for the play/pause operation event of the media controller and calls the play/pause method of the local player to synchronize the playback state on both ends.

```
this.AVSession?.on('play', () => controller?.setPlaying());
this.AVSession?.on('pause', () => controller?.setPause());
```

When the audio no longer requires interaction with the media controller, it is recommended that you call **AVSession.off()** to unregister the interaction event listener previously set up with **AVSession.on()**.

#### Basic Casting Functions

To enable the casting function, you need to integrate the application with the media controller.

#### Casting Initiation

**Figure 9**Audio casting to the remote device

To create a casting task, call **setExtras()** to declare that the application supports the casting function, initialize the **AVCastPicker** component, and register the listener for device change event through the AVSession. When you initiate a casting operation, the **AVCastPicker** component activates a semi-modal pop-up window for selecting the device. Once a target device is selected, the application must configure the details of the media to be cast, prepare the necessary media resources for casting, and initiate playback in order to cast local audio and video content to the remote device for uninterrupted viewing.

**Sequence Diagram**

**Figure 10**Casting initiation 
 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/vId_ZyiMTgqkTwhj-oOCMg/en-us_image_0000002823964445.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=B743521DE64D7E40699B6967BE2001FFF07DEF91FF5474DB6AF14D95E6B28A48)

**Development Procedure**

1. After integrating the media controller, notify the system that the application supports casting by using AVSession.setExtras({requireAbilityList: ['url-cast']}) before initiating casting.
  ```
  await this.AVSession.setExtras({
    'requireAbilityList': ['url-cast']
  });
  ```
2. Draw the AVCastPicker component on the audio player page to start a semi-modal pop-up window for selecting a casting device.
  **Figure 11**Casting initiation page 
   ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/R2WLL9JFRpO2QlKNBFtg7w/en-us_image_0000002795404460.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=468A6C3C221555D50A6B54E283E85D47D45917F7DFB4A8C09A94F7C9055A6893)
  ```
  AVCastPicker({
    normalColor: this.color, activeColor: this.color,
  })
  ```
3. Configure the AVSession.on('outputDeviceChange') event listener to monitor playback device changes, allowing the media controller to automatically take over playback control of the remote device after a successful device selection. You only need to implement the logic for controlling local audio playback within the designated callback function.
  ```
  this.avSessionController?.AVSession?.on('outputDeviceChange', async (connectState: avSession.ConnectionState,
    device: avSession.OutputDeviceInfo) => {
    let currentDevice: avSession.DeviceInfo = device?.devices?.[0];
    this.deviceInfo = currentDevice;
    if (currentDevice.castCategory === avSession.AVCastCategory.CATEGORY_REMOTE &&
      connectState === avSession.ConnectionState.STATE_CONNECTED) {
      // ...
      this.isCasting = true;
      this.startCast(this.currentTime, this.selectIndex);
    }
    // ...
  })
  ```
4. Set the media resources to be cast. The following describes how to cast local resources:
  a. Create a playlist item using [avSession.AVQueueItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-i#avqueueitem10). The media metadata to be provided includes **assetId** (application-customized playlist media ID), **title** (media title), **artist** (album author), **subtitle** (media subtitle in the playlist), **mediaType** (type of media), **mediaImage** (pixel data of media image), **fdSrc** (handle to a local media file in the playlist for system file location), **startPosition** (start position of media in the playlist), **duration** (media playback length), and **lyricContent** (lyrics of media in the playlist).
  b. Call [avCastController.prepare()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avcastcontroller#prepare10) to prepare media playback resources, loading and buffering necessary content for playback.
  c. Call [avCastController.start()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avcastcontroller#start10) to start playing the media resources.
  ```
  let playItem: avSession.AVQueueItem;
  if (this.context && songItem.lyric) {
    lyricContent = await getRawStringData(this.context, songItem.lyric);
  }
  try {
    let file = await fileIo.open(this.context?.filesDir + '/' + curSrc);
    let avFileDescriptor: media.AVFileDescriptor = { fd: file.fd };
    playItem = {
      itemId: this.musicIndex,
      description: {
        assetId: 'AUDIO-' + JSON.stringify(this.musicIndex),
        title: songItem.title,
        artist: songItem.singer,
        subtitle: 'audio',
        mediaType: 'AUDIO',
        albumCoverUri: songItem.albumCoverUri,
        fdSrc: avFileDescriptor,
        startPosition: startPosition,
        duration: AppStorage.get('durationTime'),
        lyricContent: lyricContent,
      }
    };
    await this.avCastController?.prepare(playItem);
    await this.avCastController?.start(playItem);
  } catch (err) {
    hilog.error(0x0000, TAG, `open file ${err}`);
  }
  ```

#### Local Control of Remote Audio Playback

**Figure 12**Local control of remote audio playback

You can control the audio playback state on a remote device using the [avCastController.sendControlCommand()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avcastcontroller#sendcontrolcommand10) API. Pass various playback control commands and set the **command** parameter to play, pause, check progress, adjust volume, and enable loop mode. For details about the mapping between commands and functions, refer to [AVCastControlCommandType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-t#avcastcontrolcommandtype10).

**Sequence Diagram**

**Figure 13**Local control of remote audio playback 
 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/60/v3/VOdUAH30Qai-3qVVgYYe_A/en-us_image_0000002823964439.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D2E9462CD4AD6AE2CA9A01E109C70EEE2BDE1D730FE439A312E3C64075DDB78)

**Development Procedure**

The following is an example of locally controlling remote device playback by passing the **play** command:

```
let avCommand: avSession.AVCastControlCommand = { command: 'play' };
await this.avCastController?.sendControlCommand(avCommand);
```

To seek, adjust volume, or set loop mode, pass parameters for time (in milliseconds), volume, and loop mode.

```
public async seek(timeMS: number) {
  let avCommand: avSession.AVCastControlCommand = { command: 'seek', parameter: timeMS };
  try {
    await this.avCastController?.sendControlCommand(avCommand);
  } catch (error) {
    hilog.error(0x0000, TAG, `avCastController sendControlCommand failed, the error is: ${JSON.stringify(error)}`);
  }
}

public async setAVCastVolume(volume: number) {
  let avCommand: avSession.AVCastControlCommand = { command: 'setVolume', parameter: volume };
  try {
    await this.avCastController?.sendControlCommand(avCommand);
  } catch (error) {
    hilog.error(0x0000, TAG, `avCastController sendControlCommand failed, the error is: ${JSON.stringify(error)}`);
  }
}

public async setPlayModel(mode: number) {
  let avCommand: avSession.AVCastControlCommand = { command: 'setLoopMode', parameter: mode };
  try {
    await this.avCastController?.sendControlCommand(avCommand);
  } catch (error) {
    hilog.error(0x0000, TAG, `avCastController sendControlCommand failed, the error is: ${JSON.stringify(error)}`);
  }
}
```

#### Remote Audio Playback State Returning

**Figure 14**Remote audio playback state returning

Listen for the audio playback state change on a remote device using the [avCastController.on('playbackStateChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avcastcontroller#onplaybackstatechange10) API. Specify playback state fields in the **filter** parameter and define a callback function in the **callback** parameter to synchronize audio playback state (playing/paused status), track switching, and progress between the remote and local devices. For details about the playback state properties, see [AVPlaybackState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-i#avplaybackstate10).

**Sequence Diagram**

**Figure 15**Remote audio playback state returning 
 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/ou5yHTmiQ9yTvGI74ASFMg/en-us_image_0000002795564400.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=ED462330E1037F782FAAD3569D4F414D45DAD127F5AD1E1E6CA986C628EBC570)

**Development Procedure**

You can use the [@Track](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-track) decorator to manage state variables that are frequently changed, so that the local audio state can be automatically updated in real time when the remote playback state changes. The following is an example code of obtaining the remote playback duration and synchronizing it to the local device:

```
export class AudioCastController implements Controller {
  // ...
  @Track elapsedTime: number = 0;
  // ...
  setAVCastCallback() {
    this.unregisterCastListener();
    try {
      // ...
      this.avCastController?.on('playbackStateChange', ['position'], (playbackState: avSession.AVPlaybackState) => {
        if (playbackState.position) {
          this.elapsedTime = playbackState.position.elapsedTime;
        }
      });
      // ...
    } catch (error) {
      hilog.error(0x0000, TAG, `avCastController on event failed, the error is: ${JSON.stringify(error)}`);
    }
  }
  // ...
}
```

#### Resource Switching

In the casting mode, if an audio track finishes playing or you manually switch tracks, the audio track can be seamless switched through audio resource reconfiguration to ensure uninterrupted playback.

**Development Procedure**

1. When an audio track is switched, the audio resource is reconfigured. For details about how to configure the resource, see Casting Initiation.
2. Selecting an audio track from the local device playlist or skipping to the previous or next track on either the local device or the media controller triggers the reconfiguration of audio resources.
  Switching audio on the player page:
  ```
  Image($r('app.media.ic_public_previous'))
    // ...
    .onClick(() => {
      this.playNextOrPrevious('previous');
    })
  // ...
  Image($r('app.media.ic_public_next'))
    // ...
    .onClick(() => {
      this.playNextOrPrevious('next');
    })
  ```
  Switching audio on the media controller:
  ```
  this.avSessionController.AVSession?.on('playNext', () => {
    this.playNextOrPrevious('next');
  });
  this.avSessionController.AVSession?.on('playPrevious', () => {
    this.playNextOrPrevious('previous');
  });
  ```
3. Use the avCastController.on('playPrevious') and avCastController.on('playNext') APIs to listen for the previous/next track switching events on the remote device and reconfigure the audio resource in the callback function.
  ```
  this.audioCastController.avCastController?.on('playNext', () => {
    this.playNextOrPrevious('next');
  });
  this.audioCastController.avCastController?.on('playPrevious', () => {
    this.playNextOrPrevious('previous');
  });
  ```

#### Casting Audio Quality Switching

**Sequence Diagram**

**Figure 16**Casting audio quality switching 
 ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/Dvb9illiSU-Zyd9LlMjmrA/en-us_image_0000002824004427.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=7735C98BD4A3DF03D58E80910C364E944B11076AE7D62C500D9ABE39B4B48E36)

In the casting mode, if you change the audio quality, the quality can be seamless switched through audio resource reconfiguration to ensure uninterrupted playback. or details about how to configure the resource, see [Casting Initiation](#section148446619451).

Synchronize the current audio playback progress (**startPosition**) with the new audio resource to maintain consistent audio states during switching.

#### FAQs

#### Created AVCastPicker Not Displayed on the Application Page

**Symptom**

The casting component is not displayed in the upper right corner of the music player page.

**Possible Causes**

1. AVSession is not initialized.
2. AVMetaDate is not configured.
3. The current app does not declare that it supports the casting function.

**Solution**

1. Create and activate an AVSession instance.
2. Configure AVMetaData by calling AVSession.setAVMetadata().
3. Declare that the current application supports casting by calling AVSession.setExtras().

**Reference**

- AVSession Initialization
- AVSession Metadata Setting
- Casting Initiation

#### Black Screen and No Audio Playback on the Remote Device After Casting

**Symptom**

After casting, the local device indicates that the screen is switched to the remote device, but the remote device displays a black screen and no audio is played.

**Possible Causes**

1. The media metadata for casting is not configured.
2. The media resource is not loaded or started.
3. The remote device does not support the type of the audio being casted.

**Solution**

1. Configure the media metadata for casting by calling avSession.AVQueueItem.
2. Call avCastController.prepare() and avCastController.start() in sequence to load and start the media resource.
3. Check whether the remote device supports the type of the audio being casted.

#### Sample Code

- Audio Casting
