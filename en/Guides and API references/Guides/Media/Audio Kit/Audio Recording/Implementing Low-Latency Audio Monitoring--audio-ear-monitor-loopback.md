---
title: "Implementing Low-Latency Audio Monitoring"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-ear-monitor-loopback
fileName: audio-ear-monitor-loopback
lang: en
section: "Guides and API references > Guides > Media > Audio Kit > Audio Recording"
updated: "2026-12-02 11:47:46"
---
# Implementing Low-Latency Audio Monitoring

Low-latency audio monitoring is supported since API version 20.

AudioLoopback is an audio monitoring tool that delivers audio to headphones with reduced latency in real time, enabling users to hear their own voice or other relevant sounds immediately.

It is commonly used in karaoke applications, where the recorded vocals and background music are sent to the headphones in real time. This allows users to adjust their performance based on the feedback, enhancing their experience.

When audio loopback is enabled, the system creates a low-latency renderer and capturer to implement low-latency in-ear monitoring. The audio captured is routed back to the renderer through an internal path. The renderer follows the audio focus strategy for [STREAM_USAGE_MUSIC](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#streamusage), whereas the capturer follows the strategy for [SOURCE_TYPE_MIC](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#sourcetype8).

The input/output device is automatically selected by the system. If the current input/output device does not support low latency, audio monitoring cannot be enabled. During operation, if the audio focus is preempted by another audio stream, or the input/output device switches to one that does not support low latency, the system automatically disables audio monitoring.

#### Prerequisites

- Currently, low-latency audio monitoring is supported through certain wired earphones and certain NearLink earphones. After connecting the earphones to the device, call [getSupportedDevicePairs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audioloopback#getsupporteddevicepairs) to check whether they support this feature (call [getStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audioloopback#getstatus20) in API versions earlier than 26.0.0). When a wired earphone is connected, audio is captured and played back by the earphone. When a NearLink earphone is connected, audio is captured by the phone and played back by the earphone.
- Low-power renderers and low-latency renderers cannot be used concurrently in API version 20. To enable a renderer, you are advised to use [STREAM_USAGE_UNKNOWN](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#streamusage). If [STREAM_USAGE_MUSIC](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#streamusage) is used, the system creates a normal renderer.

#### When to Use

Audio monitoring is implemented through the system-provided AudioLoopback API. The system internally sets up a low-latency audio loopback data link, which is suitable for scenarios with stricter latency requirements. If your app needs to process loopback data in real time and is not sensitive to latency, refer to [Implementing Custom Audio Monitoring](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-ear-monitor).

#### Development Guidelines

Using AudioLoopback for audio monitoring involves querying the monitoring capability with [isAudioLoopbackSupported](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiostreammanager#isaudioloopbacksupported20), creating an AudioLoopback instance, setting the volume, listening for status changes, and enabling/disabling audio loopback. This guide walks you through the process of enabling audio monitoring using AudioLoopback, with a focus on how to use AudioLoopback for audio monitoring. You are advised to read this in conjunction with the [AudioLoopback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audioloopback) API documentation.

The following figure shows the status changes of **AudioLoopback**. After an instance is created, you can call the corresponding method to enter the specified state to implement the corresponding behavior.

If an API is called when the AudioLoopback is not in the given state, the system may throw an exception or generate other undefined behavior. Therefore, you are advised to check the AudioLoopback state before triggering state transition.

**AudioLoopback status changes**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/3emAY5f9T7CevGIEEPLXaA/en-us_image_0000002828669809.png?HW-CC-KV=V1&HW-CC-Date=20261205T130446Z&HW-CC-Expire=31536000000&HW-CC-Sign=140155B6BCE0B4A63A47AFF13779F87EC917C4345BCC73A71D0B31CE9741E374)

The [on('statusChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audioloopback#onstatuschange20) API can be used to listen for **AudioLoopback** status changes. For details about the value and description of each status, see [AudioLoopbackStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audioloopbackstatus20).

#### How to Develop

The following examples are code snippets. You can obtain the [complete sample](https://gitcode.com/openharmony/applications_app_samples/tree/master/code/DocsSample/Media/Audio/AudioCaptureSampleJS) via the link at the bottom right of each code snippet.

1. Query the monitoring capability and create an **AudioLoopback** instance. For details about the audio loopback mode, see [AudioLoopbackMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audioloopbackmode20).
  You must request the ohos.permission.MICROPHONE permission for audio monitoring. For details, see [Requesting User Authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/request-user-authorization).
  ```
  import { audio } from '@kit.AudioKit'; // Import the audio module.
  import { BusinessError } from '@kit.BasicServicesKit'; // Import BusinessError.
  // ...
  let mode: audio.AudioLoopbackMode = audio.AudioLoopbackMode.HARDWARE;
  let audioLoopback: audio.AudioLoopback | undefined = undefined;
  // ...
    let isSupported = audio.getAudioManager().getStreamManager().isAudioLoopbackSupported(mode);
    if (isSupported) {
      audio.createAudioLoopback(mode).then((loopback) => {
        console.info('Succeeded in creating audio loopback.');
        // ...
        audioLoopback = loopback;
      }).catch((err: BusinessError) => {
        console.error(`Failed to create audio loopback. Code: ${err.code}, message: ${err.message}`);
        // ...
      });
    } else {
      console.error('Audio loopback is unsupported.');
      // ...
    }
  ```
2. Starting from API version 26.0.0, you can call [getSupportedDevicePairs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audioloopback#getsupporteddevicepairs) to query the input/output device combinations that support loopback.

- If no loopback input/output device combination is currently available, an empty array is returned.
- You are advised to check whether the returned array is empty before processing the input/output device combination information.

```
import { BusinessError } from '@kit.BasicServicesKit'; // Import BusinessError.
// ...
    let devicePairs = audioLoopback.getSupportedDevicePairs();
    // ...
```

1. Starting from API version 26.0.0, you can call getPreferredDevicePair to query the input/output device combination recommended by the system for loopback.

If no loopback input/output device combination is currently available, null is returned.

```
import { BusinessError } from '@kit.BasicServicesKit'; // Import BusinessError.
// ...
    let devicePair = audioLoopback.getPreferredDevicePair();
    // ...
```

1. Call [getStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audioloopback#getstatus20) to query the current loopback status.
  The audio loopback status is affected by factors such as audio focus, low-latency control, and capturer and renderer devices.
  ```
  import { BusinessError } from '@kit.BasicServicesKit'; // Import BusinessError.
  // ...
      audioLoopback.getStatus().then((status: audio.AudioLoopbackStatus) => {
        console.info(`Succeeded in getting status, status is ${status}.`);
        // ...
      }).catch((err: BusinessError) => {
        console.error(`Failed to get status. Code: ${err.code}, message: ${err.message}`);
        // ...
      })
  ```
2. Call [setVolume](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audioloopback#setvolume20) to set the audio loopback volume.
  - Setting the volume before enabling audio loopback will take effect after successful activation of audio loopback.
  - Setting the volume after enabling audio loopback will take effect immediately.
  - If the volume is not set before enabling audio loopback, the default volume of 0.5 is used upon activation of audio loopback.
  ```
  import { BusinessError } from '@kit.BasicServicesKit'; // Import BusinessError.
  // ...
      try {
        await audioLoopback.setVolume(volume);
        console.info('Succeeded in setting volume.');
        // ...
      } catch (err) {
        console.error(`Failed to set volume. Code: ${err.code}, message: ${err.message}`);
        // ...
      }
  ```
3. Starting from API version 26.0.0, you can call [getVolume](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audioloopback#getvolume) to query the current monitor volume.

The returned volume range is [0.0, 1.0].

```
import { BusinessError } from '@kit.BasicServicesKit'; // Import BusinessError.
// ...
    let volume = audioLoopback.getVolume();
    // ...
```

1. Starting from API version 21, you can call [setReverbPreset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audioloopback#setreverbpreset21) to set the reverb mode for audio loopback.
  - If you set the reverb mode before enabling loopback, the setting takes effect after audio loopback is successfully enabled.
  - If you set the reverb mode after enabling loopback, the setting takes effect immediately.
  - If you do not set the reverb mode before enabling loopback, the default mode THEATER is used upon activation of audio loopback.
  ```
  import { BusinessError } from '@kit.BasicServicesKit'; // Import BusinessError.
  // ...
      try {
        if (audioLoopback.setReverbPreset(preset)) {
          console.info('Succeeded in setting reverb preset.');
          // ...
          // Obtain the current reverb mode to prevent setting failure.
          currentReverbPreset = preset;
        } else {
          console.error('Failed to set reverb preset.');
          // ...
        }
      } catch (err) {
        console.error(`Failed to set reverb preset. Code: ${err.code}, message: ${err.message}`);
        // ...
      }
  ```
2. Starting from API version 21, you can call [getReverbPreset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audioloopback#getreverbpreset21) to query the current reverb mode of audio loopback.
  If no reverb mode has been set, the default mode [THEATER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audioloopbackreverbpreset21) is returned.
  ```
  import { BusinessError } from '@kit.BasicServicesKit'; // Import BusinessError.
  // ...
      let reverbPreset = audioLoopback.getReverbPreset();
  ```
3. Starting from API version 21, you can call [setEqualizerPreset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audioloopback#setequalizerpreset21) to set the equalizer type for audio loopback.
  - If you set the equalizer type before enabling loopback, the setting takes effect after audio loopback is successfully enabled.
  - If you set the equalizer type after enabling loopback, the setting takes effect immediately.
  - If you do not set the equalizer type before enabling loopback, the default mode FULL is used upon activation of audio loopback.
  ```
  import { BusinessError } from '@kit.BasicServicesKit'; // Import BusinessError.
  // ...
      try {
        if (audioLoopback.setEqualizerPreset(preset)) {
          console.info('Succeeded in setting equalizer preset.');
          // ...
          // Obtain the current equalizer type to prevent setting failures.
          currentEqualizerPreset = preset;
        } else {
          console.error('Failed to set equalizer preset.');
          // ...
        }
      } catch (err) {
        console.error(`Failed to set equalizer preset. Code: ${err.code}, message: ${err.message}`);
        // ...
      }
  ```
4. Starting from API version 21, you can call [getEqualizerPreset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audioloopback#getequalizerpreset21) to query the current equalizer type of audio loopback.
  If no equalizer type has been set, the default equalizer type [FULL](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audioloopbackequalizerpreset21) is returned.
  ```
  import { BusinessError } from '@kit.BasicServicesKit'; // Import BusinessError.
  // ...
      let equalizerPreset = audioLoopback.getEqualizerPreset();
  ```
5. Call [enable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audioloopback#enable20) to enable or disable audio loopback.
  ```
  import { BusinessError } from '@kit.BasicServicesKit'; // Import BusinessError.
  // ...
  // Set the listener event and enable audio loopback.
  async function enable(updateCallback?: (msg: string, isError: boolean) => void): Promise<void> {
    if (audioLoopback !== undefined) {
      try {
        let status = await audioLoopback.getStatus();
        if (status == audio.AudioLoopbackStatus.AVAILABLE_IDLE) {
          // Register the listener.
          audioLoopback.on('statusChange', statusChangeCallback);
          // Start loopback.
          let isSuccess = await audioLoopback.enable(true);
          if (isSuccess) {
            console.info('Succeeded in using enable function.');
            // ...
          } else {
            status = await audioLoopback.getStatus();
            statusChangeCallback(status);
          }
        } else {
          statusChangeCallback(status);
        }
      } catch (err) {
        console.error(`Failed to use enable function. code: ${err.code}, message: ${err.message}`);
        // ...
      }
    } else {
      console.error('Audio loopback not created.');
      // ...
    }
  }
  
  // Disable audio loopback and close the listener event.
  async function disable(updateCallback?: (msg: string, isError: boolean) => void): Promise<void> {
    if (audioLoopback !== undefined) {
      try {
        let status = await audioLoopback.getStatus();
        if (status == audio.AudioLoopbackStatus.AVAILABLE_RUNNING) {
          // Disable loopback.
          let isSuccess = await audioLoopback.enable(false);
          if (isSuccess) {
            console.info('Succeeded in using enable function.');
            // ...
            // Close the listener.
            audioLoopback.off('statusChange', statusChangeCallback);
          } else {
            status = await audioLoopback.getStatus();
            statusChangeCallback(status);
          }
        } else {
          statusChangeCallback(status);
        }
      } catch (err) {
        console.error(`Failed to use enable function. code: ${err.code}, message: ${err.message}`);
        // ...
      }
    } else {
      console.error('Audio loopback not created.');
      // ...
    }
  }
  ```

#### Complete Sample Code

The following example demonstrates how to use AudioLoopback to enable low-latency audio monitoring:

```
import { audio } from '@kit.AudioKit'; // Import the audio module.
import { BusinessError } from '@kit.BasicServicesKit'; // Import BusinessError.
import { common, abilityAccessCtrl, PermissionRequestResult } from '@kit.AbilityKit'; // Import UIAbilityContext.

let mode: audio.AudioLoopbackMode = audio.AudioLoopbackMode.HARDWARE;
let audioLoopback: audio.AudioLoopback | undefined = undefined;
let currentReverbPreset: audio.AudioLoopbackReverbPreset = audio.AudioLoopbackReverbPreset.THEATER;
let currentEqualizerPreset: audio.AudioLoopbackEqualizerPreset = audio.AudioLoopbackEqualizerPreset.FULL;
let statusChangeCallback = (status: audio.AudioLoopbackStatus) => {
  if (status == audio.AudioLoopbackStatus.UNAVAILABLE_DEVICE) {
    console.info('Audio loopback status is: UNAVAILABLE_DEVICE');
  } else if (status == audio.AudioLoopbackStatus.UNAVAILABLE_SCENE) {
    console.info('Audio loopback status is: UNAVAILABLE_SCENE');
  } else if (status == audio.AudioLoopbackStatus.AVAILABLE_IDLE) {
    console.info('Audio loopback status is: AVAILABLE_IDLE');
  } else if (status == audio.AudioLoopbackStatus.AVAILABLE_RUNNING) {
    console.info('Audio loopback status is: AVAILABLE_RUNNING');
  }
};

async function requestMicrophonePermission(context: common.UIAbilityContext): Promise<boolean> {
  let atManager = abilityAccessCtrl.createAtManager();
  let result: PermissionRequestResult = await atManager
    .requestPermissionsFromUser(context, ['ohos.permission.MICROPHONE']);
  return result.authResults[0] === 0;
}

// Query the capability and create an instance.
function init(updateCallback?: (msg: string, isError: boolean) => void): void {
  let isSupported = audio.getAudioManager().getStreamManager().isAudioLoopbackSupported(mode);
  if (isSupported) {
    audio.createAudioLoopback(mode).then((loopback) => {
      console.info('Succeeded in creating audio loopback.');
      // ...
      audioLoopback = loopback;
    }).catch((err: BusinessError) => {
      console.error(`Failed to create audio loopback. Code: ${err.code}, message: ${err.message}`);
      // ...
    });
  } else {
    console.error('Audio loopback is unsupported.');
    // ...
  }
}

// Set the volume for audio loopback.
async function setVolume(volume: number, updateCallback?: (msg: string, isError: boolean) => void): Promise<void> {
  if (audioLoopback !== undefined) {
    try {
      await audioLoopback.setVolume(volume);
      console.info('Succeeded in setting volume.');
      // ...
    } catch (err) {
      console.error(`Failed to set volume. Code: ${err.code}, message: ${err.message}`);
      // ...
    }
  } else {
    console.error('Audio loopback not created.');
    // ...
  }
}

// Set the reverb mode for audio loopback.
async function setReverbPreset(preset: audio.AudioLoopbackReverbPreset, updateCallback?: (msg: string,
  isError: boolean) => void): Promise<void> {
  if (audioLoopback !== undefined) {
    try {
      if (audioLoopback.setReverbPreset(preset)) {
        console.info('Succeeded in setting reverb preset.');
        // ...
        // Obtain the current reverb mode to prevent setting failure.
        currentReverbPreset = preset;
      } else {
        console.error('Failed to set reverb preset.');
        // ...
      }
    } catch (err) {
      console.error(`Failed to set reverb preset. Code: ${err.code}, message: ${err.message}`);
      // ...
    }
  } else {
    console.error('Audio loopback not created.');
    // ...
  }
}

// Set the equalizer type for audio loopback.
async function setEqualizerPreset(preset: audio.AudioLoopbackEqualizerPreset, updateCallback?:
  (msg: string, isError: boolean) => void): Promise<void> {
  if (audioLoopback !== undefined) {
    try {
      if (audioLoopback.setEqualizerPreset(preset)) {
        console.info('Succeeded in setting equalizer preset.');
        // ...
        // Obtain the current equalizer class to prevent setting failure.
        currentEqualizerPreset = preset;
      } else {
        console.error('Failed to set equalizer preset.');
        // ...
      }
    } catch (err) {
      console.error(`Failed to set equalizer preset. Code: ${err.code}, message: ${err.message}`);
      // ...
    }
  } else {
    console.error('Audio loopback not created.');
    // ...
  }
}

// Set a listener and enable audio loopback.
async function enable(updateCallback?: (msg: string, isError: boolean) => void): Promise<void> {
  if (audioLoopback !== undefined) {
    try {
      let status = await audioLoopback.getStatus();
      if (status == audio.AudioLoopbackStatus.AVAILABLE_IDLE) {
        // Register a listener.
        audioLoopback.on('statusChange', statusChangeCallback);
        // Enable audio loopback.
        let isSuccess = await audioLoopback.enable(true);
        if (isSuccess) {
          console.info('Succeeded in using enable function.');
          // ...
        } else {
          status = await audioLoopback.getStatus();
          statusChangeCallback(status);
        }
      } else {
        statusChangeCallback(status);
      }
    } catch (err) {
      console.error(`Failed to use enable function. code: ${err.code}, message: ${err.message}`);
      // ...
    }
  } else {
    console.error('Audio loopback not created.');
    // ...
  }
}

// Disable audio loopback and unregister the listener.
async function disable(updateCallback?: (msg: string, isError: boolean) => void): Promise<void> {
  if (audioLoopback !== undefined) {
    try {
      let status = await audioLoopback.getStatus();
      if (status == audio.AudioLoopbackStatus.AVAILABLE_RUNNING) {
        // Disable audio loopback.
        let isSuccess = await audioLoopback.enable(false);
        if (isSuccess) {
          console.info('Succeeded in using enable function.');
          // ...
          // Unregister the listener.
          audioLoopback.off('statusChange', statusChangeCallback);
        } else {
          status = await audioLoopback.getStatus();
          statusChangeCallback(status);
        }
      } else {
        statusChangeCallback(status);
      }
    } catch (err) {
      console.error(`Failed to use enable function. code: ${err.code}, message: ${err.message}`);
      // ...
    }
  } else {
    console.error('Audio loopback not created.');
    // ...
  }
}
```
