---
title: "Audio Output Device Management"
source: https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-managing-audio-output-devices
fileName: bpta-managing-audio-output-devices
lang: en
section: "Best practices > Feature development > Media > Audio and Video"
updated: "2026-11-23 13:49:03"
---
# Audio Output Device Management

#### Overview

In scenarios such as music playback, voice message playback, and voice call, the output device often needs to be switched. For example, during music playback, if the Bluetooth earphones are disconnected, the output device will be switched from the earphones to the speaker of the mobile phone. If the output device is not managed, the music will continue to be played on the speaker after the Bluetooth earphones are disconnected, resulting in poor user experience. Therefore, you need to manage the audio output devices of the system. You can use the following modules to manage audio output devices.

| **Module** | **Application Scenario** |
| --- | --- |
| [Interface (AudioRoutingManager)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-audio-audioroutingmanager) | Manages global audio output devices and provides APIs for querying system output devices and listening for state changes. |
| [Interface (AudioSessionManager)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-audio-audiosessionmanager) | Manages audio output devices of an app. When an app does not hold an **AudioRenderer** object, this module manages the audio output devices of the app. |
| [Interface (AudioRenderer)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-audio-audiorenderer) | Manages audio stream output devices, and provides APIs for switching audio stream output devices and listening for device changes. |
| [AVCastPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-multimedia-avcastpicker#avcastpicker) | Switches the system components of the audio output device. |

This document describes how to obtain output device information, switch output devices, and respond to device changes based on the capabilities provided by the preceding modules, and provides solutions to common problems during development.

#### Obtaining Output Device Information

#### When to Use

Before audio playback, obtain and display the output device information of the system. When the device changes, the device list is updated synchronously. For example, when Bluetooth earphones go online, they are added to the device list. When Bluetooth earphones go offline, they are removed from the device list. The following figure shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/30/v3/-NZTdFsISaGvbofLP-Hn-w/en-us_image_0000002795403988.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=A36B03AFF198EE671ECD15CF01F911142FE4B2FBA7D16E5265D636674532B023)

#### How to Implement

[Interface (AudioRoutingManager)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audioroutingmanager) provides the capability of managing global audio output devices, including querying device information and listening for device connection state changes.

The following figure shows the overall process.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/VumIr2quQOST7Tsm75eoGw/en-us_image_0000002823963979.png?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=985DC712341A83F465339CFE6D2F2346948D369BE8601C6B238C759E612D30C4)

#### How to Develop

1. Create an AudioRoutingManager instance.
  ```
  private audioManager = audio.getAudioManager();
  // ...
  private audioRoutingManager: audio.AudioRoutingManager = this.audioManager.getRoutingManager();
  ```
2. Obtain all connected output devices using getDevices(). Set the device type using DeviceFlag. OUTPUT_DEVICES_FLAG indicates output devices to be obtained.
  ```
  // Get all output devices and display them.
  async getDevices() {
    this.sceneType = AppStorage.get('outputDeviceType') as string;
    this.audioRoutingManager.getDevices(audio.DeviceFlag.OUTPUT_DEVICES_FLAG)
      .then((audioDeviceDescriptors: audio.AudioDeviceDescriptors) => {
        hilog.info(DOMAIN, 'testTag', '%{public}s',
          `Succeeded in getting devices, AudioDeviceDescriptors: ${JSON.stringify(audioDeviceDescriptors)}.`);
        this.getAvailableDevices();
        this.watchDeviceChange(); // Get changes in the status of audio devices.
        this.watchCurrentOutputDeviceChanged(); // Monitor current output device change events.
        let deviceUsage = this.sceneType === CommonConstants.MEDIA_EQUIPMENT ? audio.DeviceUsage.MEDIA_OUTPUT_DEVICES :
          audio.DeviceUsage.CALL_OUTPUT_DEVICES;
        this.watchSessionAvailableDeviceChange(deviceUsage); // Available device connection status change events.
        this.watchRoutingAvailableDeviceChange(deviceUsage); // Available device connection status change events.
        this.watchAudioSessionDeactivated();
      })
      .catch((err: BusinessError) => {
        hilog.error(DOMAIN, 'testTag', '%{public}s', `Failed to get devices. error: ${err.code}, ${err.message}`);
      });
  }
  ```
3. Use on('deviceChange') to listen for the output device connection state changes.
  ```
  // Get changes in the status of audio devices.
  watchDeviceChange() {
    try {
      this.audioRoutingManager.on('deviceChange', audio.DeviceFlag.OUTPUT_DEVICES_FLAG,
        (deviceChanged: audio.DeviceChangeAction) => {
          if (deviceChanged.deviceDescriptors.length > 0) {
            // The device connection status changes, with 0 indicating connection and 1 indicating disconnection.
            if (deviceChanged.type === audio.DeviceChangeType.CONNECT) {
              hilog.info(DOMAIN, 'testTag', '%{public}s',
                'device connected : ' + deviceChanged.deviceDescriptors[0].name);
            } else if (deviceChanged.type === audio.DeviceChangeType.DISCONNECT) {
              hilog.info(DOMAIN, 'testTag', '%{public}s',
                'device disconnected : ' + deviceChanged.deviceDescriptors[0].name);
            }
          }
        });
    } catch (err) {
      hilog.error(DOMAIN, 'testTag', '%{public}s', `Failed to deviceChange. error: ${err.code}, ${err.message}`);
    }
  }
  ```
4. Obtain available output devices using getAvailableDevices(). The DeviceUsage parameter is used to distinguish different application scenarios. MEDIA_OUTPUT_DEVICES indicates the media output device, and CALL_OUTPUT_DEVICES indicates the call output device.
  ```
  // Get the current list of available audio output devices.
  getAvailableDevices() {
    let data: audio.AudioDeviceDescriptors = [];
    // Distinguish between media and calling devices.
    let deviceUsage = this.sceneType === CommonConstants.MEDIA_EQUIPMENT ? audio.DeviceUsage.MEDIA_OUTPUT_DEVICES :
      audio.DeviceUsage.CALL_OUTPUT_DEVICES;
    try {
      data = this.audioRoutingManager.getAvailableDevices(deviceUsage);
      hilog.info(DOMAIN, 'testTag', '%{public}s',
        `Succeeded in getting availableDevices: ${JSON.stringify(data)}.`);
      AppStorage.setOrCreate('availableDevices', data);
      // ...
    } catch (err) {
      let error = err as BusinessError;
      hilog.error(DOMAIN, 'testTag', '%{public}s',
        `Failed to getAvailableDevices. error: ${error.code}, ${error.message}`);
    }
  }
  ```
5. Use on('availableDeviceChange') to listen for the available output device changes and update the device list when the device changes.
  ```
  // Available device connection status change events.
  watchRoutingAvailableDeviceChange(deviceUsage: audio.DeviceUsage) {
    let availableDeviceChangeCallback = (deviceChanged: audio.DeviceChangeAction) => {
      let data: audio.AudioDeviceDescriptors = deviceChanged.deviceDescriptors;
      hilog.info(DOMAIN, 'testTag', '%{public}s',
        `Get available device audioRoutingManager ChangeCallback, AudioDeviceDescriptors: ${data}.` +
        JSON.stringify(data));
      this.getAvailableDevices();
    };
    try {
      this.audioRoutingManager.on('availableDeviceChange', deviceUsage, availableDeviceChangeCallback);
    } catch (err) {
      hilog.error(DOMAIN, 'testTag', '%{public}s',
        `Failed to availableDeviceChange. error: ${err.code}, ${err.message}`);
    }
  }
  ```
6. Obtain the device used for playback by calling getPreferOutputDeviceForRendererInfoSync(). The AudioRendererInfo.usage parameter is used to distinguish different application scenarios. For example, STREAM_USAGE_MUSIC indicates music playback, and STREAM_USAGE_VOICE_COMMUNICATION indicates voice calls.
  ```
  // Get default or preferred output device.
  getPreferredOutputDevice() {
    try {
      this.deviceDesc = this.audioRoutingManager.getPreferredOutputDeviceForRendererInfoSync(this.audioRendererInfo);
      hilog.info(DOMAIN, 'testTag', '%{public}s',
        `Succeeded in getting prefer output device: ${JSON.stringify(this.deviceDesc)}.`);
    } catch (err) {
      let error = err as BusinessError;
      hilog.error(DOMAIN, 'testTag', '%{public}s',
        `Failed to get prefer output device. Code: ${error.code}, message: ${error.message}`);
    }
    if (this.deviceDesc?.length) {
      AppStorage.setOrCreate('selectedDeviceType', this.deviceDesc[0].deviceType);
    }
    // ...
  }
  ```
7. Use on('preferOutputDeviceChangeForRendererInfo') to listen for the playback device changes and display a dialog box to notify the user when the device changes.
  ```
  // Monitor the status changes of preferred output device.
  watchPreferredOutputDeviceChange() {
    try {
      this.audioRoutingManager.on('preferOutputDeviceChangeForRendererInfo', this.audioRendererInfo,
        (audioDeviceDescriptors: audio.AudioDeviceDescriptors) => {
          hilog.info(DOMAIN, 'testTag', '%{public}s',
            `AudioDeviceDescriptors watchPreferredOutputDeviceChange: ${JSON.stringify(audioDeviceDescriptors)}.`);
          AppStorage.setOrCreate('selectedDeviceType', audioDeviceDescriptors[0].deviceType);
          // ...
        });
    } catch (err) {
      let error = err as BusinessError;
      hilog.error(DOMAIN, 'testTag', '%{public}s',
        `Failed to preferOutputDeviceChangeForRendererInfo. error: ${error.code}, ${error.message}`);
    }
  }
  ```

#### Switching Output Device Through System Components

#### When to Use

The audio stream type determines the output device. The system automatically selects an output device based on the audio stream type. For example, if the audio stream type is **STREAM_USAGE_VOICE_COMMUNICATION**, the system uses the receiver as the audio output device. To make interaction more flexible, the app may provide an interaction entry for actively switching the playback device. The button on the lower right corner of the following figure is used to display the usage of system components.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/1r9mSJYFTmqYCbBEac1B7A/en-us_image_0000002795403990.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=C067ED1E709155724D85A67EE7ED2F7BC21268F616652376317AED4359166462)

#### How to Implement

The system provides the [AVCastPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-multimedia-avcastpicker#avcastpicker) component as a unified entry for discovering and connecting audio output devices. When the component icon is touched, if the output device has only the receiver and speaker, you can directly switch the device. Otherwise, the list of available devices is displayed. You can select a device from the list to switch to the corresponding device.

#### How to Develop

1. Use avSession.createAVSession to create an AVSession object. AVSessionType is used to distinguish different application scenarios. audio indicates music playback, and voice_call indicates voice call.
  ```
  // Create AVSession.
  try {
    this.AVSession = await avSession.createAVSession(this.context, 'PLAY_AUDIO', this.sessionType);
    hilog.info(DOMAIN, 'testTag', '%{public}s', `session create succeeded, sessionId : ${this.AVSession.sessionId}`);
  } catch (error) {
    hilog.error(DOMAIN, 'testTag',
      `avSession.createAVSession failed, code: ${error.code}, message: ${error.message}`);
  }
  ```
2. Create the AVCastPicker component on the page where you want to switch the output device.
  ```
  AVCastPicker({
    normalColor: this.avCastPickerColor,
    activeColor: this.avCastPickerColor,
    onStateChange: (state: AVCastPickerState) => {
      hilog.info(DOMAIN, 'testTag', '%{public}s', `change avcastpicker: ${state}`);
    }
  })
  ```
3. Touch the AVCastPicker component manually. If there are only earphones and a speaker as output devices, you can switch directly. Otherwise, you need to select the target device in the dialog box to switch the output device.

#### Switching Output Device Through APIs

#### When to Use

If you do not want users to manually switch the output device through the system component, you can use the **AudioRenderer** API to switch the output device. For example, when an app needs to automatically switch output devices or set different default devices according to usage scenarios. The button on the right of the bottom in the following figure is used to display the usage of the **AudioRenderer** API when the **AVCastPicker** system component is not selected.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/Wo8x-JHCT1m0UYTfezqKPQ/en-us_image_0000002824003961.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F42582DA8A6EF84FB787B09686CFA904DD92AE0B29EBB9C4798DC91BDA6E245)

#### How to Implement

When the audio stream type is voice message, VoIP voice call, or VoIP video call, you can use the [Interface (AudioRenderer)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer) API to switch the playback device. Supported devices include the receiver, speaker, and system default device.

#### How to Develop

1. Create an AudioRenderer instance by calling createAudioRenderer().
2. Switch the output device by calling setDefaultOutputDevice(). Specify the output device by setting the DeviceType parameter.
  ```
  // Set default output device.
  async setOutputDevice(deviceType: audio.DeviceType) {
    this.audioRenderer?.setDefaultOutputDevice(deviceType).then(() => {
      hilog.info(DOMAIN, 'testTag', '%{public}s', 'audioRenderer setDefaultOutputDevice Success.');
    }).catch((err: BusinessError) => {
      hilog.error(DOMAIN, 'testTag', '%{public}s', `audioRenderer setDefaultOutputDevice Fail: ${err}`);
    });
  }
  ```

#### Responding to Audio Output Device Changes

#### When to Use

When the audio output device changes due to device going online or offline, device switchover, device preemption, or device selection policy change, your app can respond to the change as required. For example, if you remove the earphones during music playback, the output device will switch from the Bluetooth earphones to the phone's speaker. Playback should be paused at this point to prevent the music from playing out loud. The following figure shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/j7XSyTPrTiOCUYRoO0LGqw/en-us_image_0000002795563928.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C6652BE0ED523A953BB8A82F5656739030441A69EE05C08544A0148BF6C8C22)

#### How to Implement

[on('outputDeviceChangeWithInfo')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer#onoutputdevicechangewithinfo11) of **AudioRenderer** can be used to listen for changes in the audio stream output device and return the device information after the change. The app can perform corresponding processing based on the new device.

#### How to Develop

1. Use on('outputDeviceChangeWithInfo') to listen for changes in the audio stream output device and the cause.
  ```
  // Monitor changes in audio stream output devices.
  async watchOutputDeviceChangeWithInfo() {
    try {
      this.audioRenderer?.on('outputDeviceChangeWithInfo', (deviceChangeInfo: audio.AudioStreamDeviceChangeInfo) => {
        hilog.info(DOMAIN, 'testTag', '%{public}s', `outputDeviceChangeWithInfo: ${JSON.stringify(deviceChangeInfo)}.`);
        AppStorage.setOrCreate('selectedDeviceType', deviceChangeInfo.devices[0].deviceType);
        // ...
      });
    } catch (err) {
      let error = err as BusinessError;
      hilog.error(DOMAIN, 'testTag', '%{public}s',
        `Failed to watch outputDeviceChangeWithInfo. error: ${error.code}, ${error.message}`);
    }
  }
  ```
2. When AudioStreamDeviceChangeReason.REASON_OLD_DEVICE_UNAVAILABLE is detected, if the new device is a speaker in the media playback scenario, consider pausing the audio playback.
  ```
  switch (deviceChangeInfo.changeReason) {
    case audio.AudioStreamDeviceChangeReason.REASON_OLD_DEVICE_UNAVAILABLE:
      // unavailability event, if the application is in a playback state, it should pause playback.
      if (deviceChangeInfo.devices[0].deviceType === audio.DeviceType.SPEAKER &&
        this.sceneType === CommonConstants.MEDIA_EQUIPMENT) {
        // If the new device is a speaker, pause playback.
        this.pauseAudioRenderer();
      }
      break;
    case audio.AudioStreamDeviceChangeReason.REASON_NEW_DEVICE_AVAILABLE:
      // The application responds to device availability events based on business conditions.
      break;
    case audio.AudioStreamDeviceChangeReason.REASON_OVERRODE:
      // The application responds to device forced selection events based on business conditions.
      break;
    case audio.AudioStreamDeviceChangeReason.REASON_UNKNOWN:
      // The application responds to events of unknown causes based on business conditions.
      break;
  }
  ```

#### Audio Output Device Management Using AudioSession

#### When to Use

If your app directly holds an **AudioRenderer** object, you can [Switching Output Device Through APIs](#section914181801319). When the app does not directly hold an **AudioRenderer** object but needs to switch the output device through the API, you can use [Interface (AudioSessionManager)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiosessionmanager) to manage the audio output device. For example, when the SDK of the player is used to play the audio stream or the [Interface (AVPlayer)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer)/[SoundPool](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-multimedia-soundpool) is used to play the audio stream. The **Settings** button in the device list in the following figure is used to switch the output device based on the **AudioSessionManager** capability.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/iuTdkY3sRrONUpOZ37Vz1w/en-us_image_0000002795403986.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=C370A00B681C1614E27E5A3C2BB1D40763356976F0F4D5AD130C1E3F434E11E4)

#### How to Implement

Use [Interface (AudioSessionManager)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiosessionmanager) to manage audio output devices, including switching output devices and listening for output device changes, to implement switching between output devices in specific scenarios. Similar to **AudioRenderer**, the receiver, speaker, and default system device can be switched only when the audio stream type is voice message, VoIP voice call, or VoIP video call.

#### How to Develop

1. Create an AudioSessionManager instance.
  ```
  private audioManager = audio.getAudioManager();
  private audioSessionManager: audio.AudioSessionManager = this.audioManager.getSessionManager();
  ```
2. Activate the audio session by calling activateAudioSession().
  ```
  async activeAudioSession() {
    let isAudioSessionDeactivated: Boolean | undefined = AppStorage.get('isAudioSessionDeactivated');
    if (isAudioSessionDeactivated) {
      let strategy: audio.AudioSessionStrategy = {
        concurrencyMode: audio.AudioConcurrencyMode.CONCURRENCY_DEFAULT
      }
      this.audioSessionManager.activateAudioSession(strategy).then(() => {
        hilog.info(DOMAIN, 'testTag', '%{public}s', 'Succeeded in doing activateAudioSession');
        AppStorage.setOrCreate('isAudioSessionDeactivated', false);
      }).catch((err: BusinessError) => {
        hilog.error(DOMAIN, 'testTag', '%{public}s',
          `Failed to activateAudioSession. error: ${err.code}, ${err.message}`);
      });
    }
  }
  ```
3. Use setDefaultOutputDevice() to set the selected device as the output device.
  ```
  // Set output device.
  async setOutputDevice(deviceType: audio.DeviceType) {
    // Only the following devices are supported: EARPIECE, SPEAKER, and DEFAULT (system default device).
    hilog.info(DOMAIN, 'testTag', '%{public}s', 'setOutputDevice.');
    this.audioSessionManager.setDefaultOutputDevice(deviceType).then(() => {
      hilog.info(DOMAIN, 'testTag', '%{public}s', 'Succeeded in doing setDefaultOutputDevice.');
      this.activeAudioSession();
      this.getDefaultOutputDevice();
    }).catch((err: BusinessError) => {
      hilog.error(DOMAIN, 'testTag', '%{public}s',
        `Failed to setDefaultOutputDevice. error: ${err.code}, ${err.message}`);
    });
  }
  ```
4. Use on('currentOutputDeviceChanged') to listen for changes in the output device. The callback is triggered when the output device is switched.
  ```
  // Monitor current output device change events.
  watchCurrentOutputDeviceChanged() {
    hilog.info(DOMAIN, 'testTag', '%{public}s', 'currentOutputDeviceChangedCallback');
    let currentOutputDeviceChangedCallback =
      (currentOutputDeviceChangedEvent: audio.CurrentOutputDeviceChangedEvent) => {
        hilog.info(DOMAIN, 'testTag', '%{public}s',
          `reason of currentOutputDeviceChanged: ${currentOutputDeviceChangedEvent.changeReason} `);
      };
    try {
      this.audioSessionManager.on('currentOutputDeviceChanged', currentOutputDeviceChangedCallback);
      hilog.info(DOMAIN, 'testTag', '%{public}s', 'currentOutputDeviceChanged');
    } catch (err) {
      let error = err as BusinessError;
      hilog.error(DOMAIN, 'testTag', '%{public}s',
        `Failed to currentOutputDeviceChangedCallback. error: ${error.code}, ${error.message}`);
    }
  }
  ```

#### FAQs

#### What should I do if video playback suddenly pauses?

**Symptom**

The video pauses unexpectedly during playback without any pause operation or device switching.

**Possible Causes**

An incorrect API is used to listen for audio output device changes. **AudioRoutingManager.on('deviceChange')** can listen for connection state changes of all devices. You are not advised to use it as the basis for automatic suspension of app processing.

**Solution**

Use [on('outputDeviceChangeWithInfo')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer#onoutputdevicechangewithinfo11) of **AudioRenderer** to listen for changes of the audio stream output device, respond to the changes, and properly pause the playback. For details, see [Handling Output Device Changes Gracefully](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-output-device-change).

#### Sample Code

- Audio Output Device Management
