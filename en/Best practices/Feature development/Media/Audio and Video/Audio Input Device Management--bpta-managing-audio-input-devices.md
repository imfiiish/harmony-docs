---
title: "Audio Input Device Management"
source: https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-managing-audio-input-devices
fileName: bpta-managing-audio-input-devices
lang: en
section: "Best practices > Feature development > Media > Audio and Video"
updated: "2026-11-23 13:49:01"
---
# Audio Input Device Management

#### Overview

In scenarios such as recording, voice call, and voice message recording, the input device often needs to be switched, for example, from the microphone of a mobile phone to Bluetooth earphones. Therefore, you need to manage the audio input devices of the system. You can use the following modules to manage audio input devices.

| **Module** | **Application Scenario** |
| --- | --- |
| [Interface (AudioRoutingManager)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-audio-audioroutingmanager) | Manages global audio input devices and provides APIs for querying system input devices and listening for state changes. |
| [Interface (AudioSessionManager)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-audio-audiosessionmanager) | Manages audio input devices of an app and provides APIs for switching input devices. |
| [Interface (AudioCapturer)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-audio-audiocapturer) | Manages audio stream input devices and provides APIs for listening for audio stream input device changes. |
| [AVInputCastPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-multimedia-avinputcastpicker#avinputcastpicker) | System component for switching audio input devices. Currently, only PCs/2-in-1 devices are supported. |

This document describes how to obtain input device information, switch input devices, and respond to device changes based on the capabilities provided by the preceding modules, and provides solutions to common problems during development.

#### Obtaining Input Device Information

#### When to Use

Before audio recording, obtain and display the input device information of the system. When the device changes, update the device list accordingly. For example, Bluetooth earphones are added to the device list upon connection and removed once disconnected. The following figure shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/DDXZ_qevTx6fgcJT3GWxrw/en-us_image_0000002823965489.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=A6F1A920F821C01D4AC9A9EBF469F0ED6269FA38C739B2E5937B238FCA99A391)

#### How to Implement

[Interface (AudioRoutingManager)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audioroutingmanager) provides the capability of managing global audio input devices, including querying device information and listening for device connection state changes.

#### How to Develop

1. Create an AudioRoutingManager instance.
  ```
  private audioManager = audio.getAudioManager();
  // ...
  private audioRoutingManager: audio.AudioRoutingManager = this.audioManager.getRoutingManager();
  ```
2. Obtain all connected input devices using getDevices(). Set the device type using DeviceFlag. INPUT_DEVICES_FLAG indicates input devices to be obtained.
  ```
  // Get all input devices and display them.
  async getDevices(inputDeviceType: string) {
    this.deviceType = inputDeviceType;
    this.audioRoutingManager.getDevices(audio.DeviceFlag.INPUT_DEVICES_FLAG)
      .then((audioDeviceDescriptors: audio.AudioDeviceDescriptors) => {
        hilog.info(DOMAIN, 'testTag', '%{public}s',
          `Succeeded in getting devices, AudioDeviceDescriptors: ${JSON.stringify(audioDeviceDescriptors)}.`);
        this.getAvailableDevices();
        this.watchDeviceChange(); // Get changes in the status of audio devices.
        this.watchCurrentInputDeviceChanged(); // Monitor current input device change events.
        let deviceUsage = this.deviceType === CommonConstants.MEDIA_EQUIPMENT ? audio.DeviceUsage.MEDIA_INPUT_DEVICES :
          audio.DeviceUsage.CALL_INPUT_DEVICES;
        this.watchSessionAvailableDeviceChange(deviceUsage); // Available device connection status change events.
        this.watchRoutingAvailableDeviceChange(deviceUsage); // Available device connection status change events.
      })
      .catch((err: BusinessError) => {
        hilog.error(DOMAIN, 'testTag', '%{public}s', `Failed to get devices. error: ${err.code}, ${err.message}`);
      });
  }
  ```
3. Use on('deviceChange') to listen for the input device connection state changes.
  ```
  // Get changes in the status of audio devices.
  watchDeviceChange() {
    try {
      this.audioRoutingManager.on('deviceChange', audio.DeviceFlag.INPUT_DEVICES_FLAG,
        (deviceChanged: audio.DeviceChangeAction) => {
          // The device connection status changes, with 0 indicating connection and 1 indicating disconnection.
          if (deviceChanged.type === audio.DeviceChangeType.CONNECT) {
            hilog.info(DOMAIN, 'testTag', '%{public}s',
              'device connected : ' + deviceChanged.deviceDescriptors[0].displayName);
          } else if (deviceChanged.type === audio.DeviceChangeType.DISCONNECT) {
            hilog.info(DOMAIN, 'testTag', '%{public}s',
              'device disconnected : ' + deviceChanged.deviceDescriptors[0].displayName);
          }
        });
    } catch (err) {
      let error = err as BusinessError;
      hilog.error(DOMAIN, 'testTag', '%{public}s', `Failed to deviceChange. error: ${error.code}, ${error.message}`);
    }
  }
  ```
4. Obtain available input devices using getAvailableDevices(). Use the DeviceUsage parameter to distinguish different application scenarios. MEDIA_INPUT_DEVICES indicates the media input device, and CALL_INPUT_DEVICES indicates the call input device.
  ```
  // Get the current list of available audio input devices.
  getAvailableDevices() {
    let data: audio.AudioDeviceDescriptors = [];
    // Distinguish between media and calling devices.
    let deviceUsage = this.deviceType === CommonConstants.MEDIA_EQUIPMENT ? audio.DeviceUsage.MEDIA_INPUT_DEVICES :
      audio.DeviceUsage.CALL_INPUT_DEVICES;
    try {
      data = this.audioRoutingManager.getAvailableDevices(deviceUsage);
      hilog.info(DOMAIN, 'testTag', '%{public}s',
        `Succeeded in getting availableDevices: ${JSON.stringify(data)}.`);
      AppStorage.setOrCreate(CommonConstants.AVAILABLE_DEVICES, data);
    } catch (err) {
      let error = err as BusinessError;
      hilog.error(DOMAIN, 'testTag', '%{public}s',
        `Failed to getAvailableDevices. error: ${error.code}, ${error.message}`);
    }
  }
  ```
5. Use on('availableDeviceChange') to listen for the available input device changes and update the device list when the device changes.
  ```
  // Available device connection status change events.
  watchRoutingAvailableDeviceChange(deviceUsage: audio.DeviceUsage) {
    let availableDeviceChangeCallback = (deviceChanged: audio.DeviceChangeAction) => {
      let data: audio.AudioDeviceDescriptors = deviceChanged.deviceDescriptors;
      hilog.info(DOMAIN, 'testTag', '%{public}s',
        `Get available device audioRoutingManager ChangeCallback, AudioDeviceDescriptors: ${data}.` +
        JSON.stringify(data));
      this.getAvailableDevices(); // Update available devices.
    };
    try {
      this.audioRoutingManager.on('availableDeviceChange', deviceUsage, availableDeviceChangeCallback);
    } catch (err) {
      let error = err as BusinessError;
      hilog.error(DOMAIN, 'testTag', '%{public}s',
        `Failed to availableDeviceChange. error: ${error.code}, ${error.message}`);
    }
  }
  ```
6. Obtain the device used for recording by calling getPreferredInputDeviceForCapturerInfo(). Use the AudioCapturerInfo.source parameter to distinguish different application scenarios. For example, SOURCE_TYPE_MIC indicates normal recording, and SOURCE_TYPE_VOICE_COMMUNICATION indicates voice call.
  ```
  // Get default or preferred input device.
  getPreferredInputDevice() {
    this.audioRoutingManager.getPreferredInputDeviceForCapturerInfo(this.audioCapturerInfo,
      (err: BusinessError, audioDeviceDescriptors: audio.AudioDeviceDescriptors) => {
        if (err) {
          hilog.error(DOMAIN, 'testTag', '%{public}s',
            `Failed to get preferred input device for capturer info. Code: ${err.code}, message: ${err.message}`);
        } else {
          hilog.info(DOMAIN, 'testTag', '%{public}s',
            `Succeeded in getting preferred input device for capturer info, AudioDeviceDescriptors: ${JSON.stringify(audioDeviceDescriptors)}.`);
          if (audioDeviceDescriptors.length > 0) {
            AppStorage.setOrCreate(CommonConstants.SELECTED_DEVICE_ID, audioDeviceDescriptors[0].id);
          }
        }
      });
  }
  ```
7. Use on('preferredInputDeviceChangeForCapturerInfo') to listen for the recording device changes and display a dialog box to notify the user when the device changes.
  ```
  // Monitor the status changes of preferred input device.
  watchPreferredInputDeviceChange() {
    try {
      this.audioRoutingManager.on('preferredInputDeviceChangeForCapturerInfo', this.audioCapturerInfo,
        (audioDeviceDescriptors: audio.AudioDeviceDescriptors) => {
          hilog.info(DOMAIN, 'testTag', '%{public}s',
            `Succeeded in using on function, AudioDeviceDescriptors: ${JSON.stringify(audioDeviceDescriptors)}.`);
          if (audioDeviceDescriptors.length > 0) {
            AppStorage.setOrCreate(CommonConstants.SELECTED_DEVICE_ID, audioDeviceDescriptors[0].id);
          }
        });
    } catch (err) {
      let error = err as BusinessError;
      hilog.error(DOMAIN, 'testTag', '%{public}s',
        `Failed to preferredInputDeviceChangeForCapturerInfo. error: ${error.code}, ${error.message}`);
    }
  }
  ```

#### Switching Input Device Through APIs

#### When to Use

The audio stream type determines the input device. The system automatically selects an input device based on the audio stream type. For example, if the audio stream type is **SOURCE_TYPE_MIC**, the system uses the built-in microphone as the audio input device. If the default input device does not meet the requirements, your app can call related APIs to change the input device.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/lzMIUW_OSFmPTywWcmJbkw/en-us_image_0000002824005473.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=62493658DB831AF2F9F1E56ABDB191C481F46F42553FAED4C0C193C9975F1DF5)

#### How to Implement

Use [Interface (AudioSessionManager)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiosessionmanager) to manage audio input devices. With this component, Bluetooth devices can be set as the audio input source by default, and it also supports dynamic switching between different media input devices.

The following figure shows the overall process.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e7/v3/lMi7916GRqWVaedqTf5fdA/en-us_image_0000002795565436.png?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=D3F7E1F5CF92A7713AB12E91581BB3776AFE96E9181AD66AB361030A694332BB)

In voice call scenarios, the input device follows the current output device. Therefore, the input device cannot be switched using the APIs of **AudioSessionManager**.

#### How to Develop

1. Create an AudioSessionManager instance.
  ```
  private audioManager = audio.getAudioManager();
  private audioSessionManager: audio.AudioSessionManager = this.audioManager.getSessionManager();
  ```
2. Use setBluetoothAndNearlinkPreferredRecordCategory() to set the Bluetooth device as the preferred input device. After the Bluetooth device goes online, the recording is automatically switched to the Bluetooth device. Set the Bluetooth device usage mode through BluetoothAndNearlinkPreferredRecordCategory. When PREFERRED_NONE is set, the Bluetooth device is not preferred.
  ```
  // Set priority to select Bluetooth devices as input devices.
  async setBluetooth(category: number) {
    await this.audioSessionManager.setBluetoothAndNearlinkPreferredRecordCategory(category)
      .then(() => {
        hilog.info(DOMAIN, 'testTag', '%{public}s',
          'Succeeded in doing setBluetoothAndNearlinkPreferredRecordCategory.' + category);
        AppStorage.setOrCreate(CommonConstants.BLUETOOTH_AND_NEARLINK_PREFERRED, category);
      })
      .catch((err: BusinessError) => {
        hilog.error(DOMAIN, 'testTag', '%{public}s',
          `Failed to setBluetoothAndNearlinkPreferredRecordCategory. error: ${err.code}, ${err.message}`);
      });
  }
  ```
3. Use selectMediaInputDevice() to set the selected device as the input device.
  ```
  // Set input device.
  async setInputDevice(data: audio.AudioDeviceDescriptor) {
    this.audioSessionManager.selectMediaInputDevice(data).then(() => {
      hilog.info(DOMAIN, 'testTag', '%{public}s', 'Succeeded in doing selectMediaInputDevice.');
      this.getSelectedMediaInputDevice();
    }).catch((err: BusinessError) => {
      hilog.error(DOMAIN, 'testTag', '%{public}s',
        `Failed to selectMediaInputDevice. error: ${err.code}, ${err.message}`);
    });
  }
  ```
4. Use on('currentInputDeviceChanged') to listen for changes in the input device. The callback is triggered when the input device is switched.
  ```
  // Monitor current input device change events.
  watchCurrentInputDeviceChanged() {
    hilog.info(DOMAIN, 'testTag', '%{public}s', 'currentInputDeviceChangedCallback');
    let currentInputDeviceChangedCallback = (currentInputDeviceChangedEvent: audio.CurrentInputDeviceChangedEvent) => {
      hilog.info(DOMAIN, 'testTag', '%{public}s',
        `reason of currentInputDeviceChanged: ${currentInputDeviceChangedEvent.changeReason} `);
    };
    try {
      this.audioSessionManager.on('currentInputDeviceChanged', currentInputDeviceChangedCallback);
      hilog.info(DOMAIN, 'testTag', '%{public}s', 'currentInputDeviceChanged');
    } catch (err) {
      let error = err as BusinessError;
      hilog.error(DOMAIN, 'testTag', '%{public}s',
        `Failed to currentInputDeviceChangedCallback. error: ${error.code}, ${error.message}`);
    }
  }
  ```
5. Use getSelectedMediaInputDevice() to obtain the current input device.
  ```
  // Get the currently selected input device.
  getSelectedMediaInputDevice() {
    try {
      let device: audio.AudioDeviceDescriptor = this.audioSessionManager.getSelectedMediaInputDevice();
      hilog.info(DOMAIN, 'testTag', '%{public}s',
        'Succeeded in doing getSelectedMediaInputDevice.' + JSON.stringify(device) + ',' + device?.id);
      AppStorage.setOrCreate(CommonConstants.SELECTED_DEVICE_ID, device.id);
    } catch (err) {
      let error = err as BusinessError;
      hilog.error(DOMAIN, 'testTag', '%{public}s',
        `Failed to getSelectedMediaInputDevice. error: ${error.code}, ${error.message}`);
    }
  }
  ```

#### Switching Input Device Through System Components

#### When to Use

On a PC, use the [AVInputCastPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-multimedia-avinputcastpicker#avinputcastpicker) component to switch the audio input device.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/ju57l3tqSyqWGN08qOnyFg/en-us_image_0000002795565438.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=7634127796F1E7907E5F9BCD0398D87E7EBE245DFE7456882BAD935E176D0B4A)

#### How to Implement

The system provides the **AVInputCastPicker** component as a unified entry for discovering and connecting audio input devices. After the component icon is clicked, the list of available devices is displayed. You can select a device from the list to switch to the corresponding device.

#### How to Develop

1. Create the AVInputCastPicker component on the page where the device needs to be switched.
  ```
  @Builder
  customPickerBuilder() {
    Image($r('app.media.devices'))
      .width('100%')
      .height('100%')
  }
  ```
  ```
  AVInputCastPicker({
    customPicker: () => this.customPickerBuilder(),
    onStateChange: this.onStateChange
  })
  ```
2. Manually click the AVInputCastPicker component and select the target device in the displayed dialog box to switch the input device.

#### Responding to Audio Input Device Changes

#### When to Use

When the audio input device changes due to device going online or offline, device switching, device preemption, or device selection policy change, the app can perform corresponding processing as required.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/5aOoJpcqS52IIQGuG9eAqg/en-us_image_0000002795565440.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=3A0FE14E92D82D593F5AF996E86B6A8EA42B19F0E6B49A7AB216BA81D48443CD)

#### How to Implement

[on('inputDeviceChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiocapturer#oninputdevicechange11) of **AudioCapturer** can be used to listen for audio input device changes and return the information about the new device. The app can perform corresponding processing based on the new device.

#### How to Develop

Use

on('inputDeviceChange')

to listen for audio input device changes and display the information about the new device.

```
// Monitor the status changes of input device.
watchInputDeviceChange() {
  try {
    // Use the inputDeviceChange method of audioCapturer to listen for changes in input devices.
    this.audioCapturer?.on('inputDeviceChange', (deviceChangeInfo: audio.AudioDeviceDescriptors) => {
      hilog.info(DOMAIN, 'testTag', '%{public}s', `inputDevice id: ${deviceChangeInfo[0].id}`);
      if (deviceChangeInfo.length > 0) {
        AppStorage.setOrCreate(CommonConstants.SELECTED_DEVICE_ID, deviceChangeInfo[0].id);
      }
    });
  } catch (err) {
    // ...
  }
}
```

#### FAQs

#### How do I determine whether a microphone is capable of recording and whether the microphone is occupied?

**Solution**

API version 20 provides the [isRecordingAvailable()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiostreammanager#isrecordingavailable20) API. You can set the input parameter **AudioCapturerInfo.source** to **Audio.SourceType.SOURCE_TYPE_MIC** and determine the microphone status based on the return value. If **true** is returned, the microphone can be used for recording. If **false** is returned, the microphone may be occupied.

In versions earlier than API version 20, you can initialize an **AudioCapturer** object and start recording. If successful, it indicates that the microphone is available for recording. If failed, it indicates that the microphone may be occupied.

#### Sample Code

- Audio Input Device Management
