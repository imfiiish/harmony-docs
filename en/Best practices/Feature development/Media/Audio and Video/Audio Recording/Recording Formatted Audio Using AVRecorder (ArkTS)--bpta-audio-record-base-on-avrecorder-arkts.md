---
title: "Recording Formatted Audio Using AVRecorder (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-audio-record-base-on-avrecorder-arkts
fileName: bpta-audio-record-base-on-avrecorder-arkts
lang: en
section: "Best practices > Feature development > Media > Audio and Video > Audio Recording"
updated: "2026-11-23 13:49:18"
---
# Recording Formatted Audio Using AVRecorder (ArkTS)

#### Overview

**AVRecorder** integrates audio input recording, audio encoding, and media encapsulation. It can be used to record audio and output files in formats such as M4A and MP3. This topic describes how to use **AVRecorder** to record formatted audio in ArkTS in common scenarios of mainstream audio recording apps, and guides you to implement basic recording.

The following figure shows the effect of recording formatted audio using **AVRecorder** (ArkTS).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/_SBs14b1QwGomhBHjA2HdA/en-us_image_0000002823963991.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=4948940D2D84807A89390FFFB9D721B603B3CB0B5CCCC0D8FAD893117A3FC595)

This topic covers the following content:

[Basic recording](#section20569101215108): describes how to start, pause, resume, and stop formatted audio recording using **AVRecorder** in ArkTS.

#### Basic Recording

#### How to Implement

To help you record and output formatted audio files, HarmonyOS provides **AVRecorder** for end-to-end audio recording, including audio data capture, audio encoding, and audio file encapsulation. **AVRecorder** can output audio files in formats such as M4A and MP3. It supports mute interruption and echo cancellation to facilitate audio recording. For example, you can directly access device hardware such as a microphone to record audio and generate an M4A file.

**AVRecorder** provides features such as starting, pausing, resuming, and stopping recording, as well as releasing resources. You can create an **AVRecorder** instance, register capture callbacks to listen for various events, configure audio capture parameters, start/stop capture, and release resources. Event listening mainly includes audio focus interruption events and audio recording stream status events. After creating the instance, you can call relevant methods to switch the audio recording stream to the corresponding state. Calling an inappropriate method in a specific state may cause unexpected errors. Therefore, you must strictly follow the state machine requirements during development. For example, the **resume()** API can be called only when **AVRecorder** is in the paused state.

**Figure 1**AVRecorder-based audio recording status change

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9/v3/DlJBDv6IRjubiBOKroihcQ/en-us_image_0000002795563942.png?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=708C570A7CDEE39F5EBF9C64375DE5CB755DB7E64240BB3A883CFB274C292194)

#### How to Develop

1. Create an **AVRecorder** object.

```
private avRecorder: media.AVRecorder | undefined = undefined;

// Create an avRecorder instance
public async initAVRecorder() {
  try {
    this.avRecorder = await media.createAVRecorder();
    // Set if recorder want to be muted
    this.avRecorder.setWillMuteWhenInterrupted(true).catch((error: BusinessError) => {
      Logger.error(`Failed to setWillMuteWhenInterrupted, error code: ${error.code}, message: ${error.message}`);
    });
  } catch (err) {
    let error: BusinessError = err as BusinessError;
    Logger.error(`Failed to create avRecorder, error code: ${error.code}, message: ${error.message}`);
  }
}
```

2. Set the **AVRecorder** parameters and start audio recording after entering the **prepare** state.

- Set the AVRecorderProfile parameters for audio recording, including the sampling rate, sampling channel, and audio format.
- Set the AVRecorderConfig parameters for audio recording, including the audio source type and recording output URL.
- Call the prepare() API to enter the prepare state. After that, call the startRecorder() API.

```
// Configure audio recording parameters
public prepareAVRecorder(uiContext: Context | undefined) {
  if (!uiContext) {
    return;
  }
  // Audio recording configuration file
  let avProfile: media.AVRecorderProfile = {
    audioBitrate: 112000, // Audio Bit Rate
    audioChannels: 2, // Number of audio channels
    audioCodec: media.CodecMimeType.AUDIO_MP3, // Audio encoding format
    audioSampleRate: 48000, // Audio sampling rate
    fileFormat: media.ContainerFormatType.CFT_MP3, // Container format
  };

  let filePath: string = uiContext.filesDir + '/example.mp3';
  try {
    let audioFile: fileIo.File = fileIo.openSync(filePath, fileIo.OpenMode.READ_WRITE | fileIo.OpenMode.CREATE | fileIo.OpenMode.TRUNC);
    let fileFd: number = audioFile?.fd as number;
    // Parameter settings for audio recording
    let avConfig: media.AVRecorderConfig = {
      audioSourceType: media.AudioSourceType.AUDIO_SOURCE_TYPE_VOICE_COMMUNICATION, // Audio input source, set as microphone here
      profile: avProfile,
      url: 'fd://' + fileFd.toString(),
    };
    if (this.avRecorder?.state === 'idle' || this.avRecorder?.state === 'stopped') {
      this.avRecorder?.prepare(avConfig, (err: BusinessError) => {
        if (!err) {
          this.startRecorder();
        }
      });
    }
  } catch (error) {
    let err: BusinessError = error as BusinessError;
    Logger.error(`Failed to open file, error code: ${err.code}, message: ${err.message}`);
  }
}
```

3. Call the **start()** API to start audio recording.

```
// Start recording
public startRecorder() {
  this.avRecorder?.start((err: BusinessError) => {
    if (!err) {
      Logger.info('Succeeded in start avRecorder');
    }
  });
}
```

4. Pause audio recording.

```
// Pause recording
public pauseRecorder() {
  this.avRecorder?.pause((err: BusinessError) => {
    if (!err) {
      Logger.info('Succeeded in pause avRecorder');
    }
  });
}
```

5. Resume audio recording.

```
// Resume recording
public resumeRecorder() {
  this.avRecorder?.resume((err: BusinessError) => {
    if (!err) {
      Logger.info('Succeeded in resume avRecorder');
    }
  });
}
```

6. Stop audio recording.

```
// Stop recording
public stopRecorder() {
  this.avRecorder?.stop((err: BusinessError) => {
    if (!err) {
      Logger.info('Succeeded in stop avRecorder');
    }
  });
}
```

7. Release audio recording resources.

```
// Release audio recording resources
public releaseRecorder() {
  this.avRecorder?.release((err: BusinessError) => {
    if (!err) {
      Logger.info('Succeeded in release avRecorder');
    }
  });
}
```

#### FAQs

#### How to set the mute interruption mode?

Call the [setWillMuteWhenInterrupted()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avrecorder#setwillmutewheninterrupted20) API to set whether to enable the mute interruption mode.

#### How to set echo cancellation?

Set **AudioSourceType** to **AUDIO_SOURCE_TYPE_VOICE_COMMUNICATION**.

#### Sample Code

- Recording Audio Using AVRecorder (ArkTS)
