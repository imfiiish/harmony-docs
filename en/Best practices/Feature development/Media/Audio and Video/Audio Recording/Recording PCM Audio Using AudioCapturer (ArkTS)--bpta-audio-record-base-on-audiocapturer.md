---
title: "Recording PCM Audio Using AudioCapturer (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-audio-record-base-on-audiocapturer
fileName: bpta-audio-record-base-on-audiocapturer
lang: en
section: "Best practices > Feature development > Media > Audio and Video > Audio Recording"
updated: "2026-11-23 13:49:11"
---
# Recording PCM Audio Using AudioCapturer (ArkTS)

#### Overview

**AudioCapturer** is an ArkTS API used for audio recording. It supports only the pulse code modulation (PCM) format and can be used to record audio masters. This topic describes how to use **AudioCapturer** to record PCM audio in common scenarios of mainstream audio recording apps, and guides you to implement audio recording with **AudioCapturer** for different service scenarios.

The following figure shows the effect of recording PCM audio using **AudioCapturer** (ArkTS).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/Q92qUu7tQIy444uWofOX0g/en-us_image_0000002823964605.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB57B2133E6587902A46452208B7D3E9516E19C13B5953EC89B6E570D74229DC)

This topic covers the following content:

[Basic recording](#section20569101215108): describes how to start and stop PCM audio recording using **AudioCapturer**.

#### Basic Recording

#### How to Implement

**AudioCapturer** can record PCM audio data, quickly implement basic PCM recording, and support mute interruption and echo cancellation. After creating an **AudioCapturer** instance, you need to set the corresponding callbacks and audio recording parameters, and use the **readData** callback to write the collected data to the corresponding file.

**Figure 1**AudioCapturer-based audio recording status change

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/yFm6wPtwRDCMVJhdkE4FaQ/en-us_image_0000002795404614.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=D6B46481ABF14EDC1E71A34D295CB78EC3F9FD701A7D207B602F845A19BDBEA6)

#### How to Develop

1. Configure audio capture parameters.

- Audio capture parameters fall into two categories: AudioStreamInfo (including the sampling rate, number of channels, sampling format, and encoding format) and AudioCapturerInfo (audio stream type, that is, the recording service scenario and capturer flag).
- Pass the configured audioCapturerOptions to the createAudioCapturer API to create an audio capturer instance.
- Set the readData callback to write the captured audio data to the PCM file. Options specifies the offset and size of the data written to the file each time.

```
async initCapturer(): Promise<void> {
  try {
    // Config AudioStreamInfo
    const audioStreamInfo: audio.AudioStreamInfo = {
      channels: audio.AudioChannel.CHANNEL_1, // Set channel
      samplingRate: audio.AudioSamplingRate.SAMPLE_RATE_48000,  // Set samplingRate
      sampleFormat: audio.AudioSampleFormat.SAMPLE_FORMAT_S16LE,  // Set sampleFormat
      encodingType: audio.AudioEncodingType.ENCODING_TYPE_RAW,  // Set encodingType
    };
    // Config AudioCapturerInfo
    const audioCapturerInfo: audio.AudioCapturerInfo = {
      capturerFlags: 0,
      source: audio.SourceType.SOURCE_TYPE_VOICE_COMMUNICATION,
    };
    // Config AudioCapturerOptions
    const audioCapturerOptions: audio.AudioCapturerOptions = {
      streamInfo: audioStreamInfo,
      capturerInfo: audioCapturerInfo,
    };

    this.capturer = await audio.createAudioCapturer(audioCapturerOptions);
    // Set if capturer want to be muted
    this.capturer.setWillMuteWhenInterrupted(true).catch((error: BusinessError) => {
      Logger.error(TAG, `setWillMuteWhenInterrupted error. message:${error.message}`);
    });
    // Set stateChange callback
    this.capturer.on('stateChange', (state: audio.AudioState) => {
      Logger.info(TAG, `Audio capturer state changed: ${state}`);
    });
    // Set readData callback
    this.capturer.on('readData', (buffer: ArrayBuffer) => {
      if (!this.recordFile) {
        return;
      }
      let options: WriteOptions = { offset: this.writeOffset, length: buffer.byteLength };
      fileIo.writeSync(this.recordFile.fd, buffer, options);
      this.writeOffset += buffer.byteLength;
    });
  } catch (error) {
    Logger.error(TAG, `initCapturer error. message:${(error as BusinessError).message}`);
  }
}
```

2. Start audio recording.

```
async startCapturer(): Promise<void> {
  try {
    if (this.capturer === undefined) {
      throw new Error(`Release AudioCapturer at undefined state`);
    }
    let state = this.capturer.state;
    if (state === audio.AudioState.STATE_INVALID) {
      this.capturer = undefined;
      throw new Error(`AudioCapturer at invalid state.`);
    }
    if (state !== audio.AudioState.STATE_PREPARED && state !== audio.AudioState.STATE_STOPPED) {
      throw new Error(`Release AudioCapturer at wrong state, ${state}`);
    }
    if (!this.context) {
      throw new Error(`Context is undefined.`);
    }
    this.tmpPath = this.context?.filesDir + '/example.pcm';
    let openMode = fileIo.OpenMode.WRITE_ONLY | fileIo.OpenMode.CREATE | fileIo.OpenMode.TRUNC;
    this.recordFile = fileIo.openSync(this.tmpPath, openMode);
    this.writeOffset = 0;
    await this.capturer.start();
  } catch (error) {
    Logger.error(TAG, `startCapturer error. message:${(error as BusinessError).message}`);
  }
}
```

3. Stop audio recording.

```
async stopCapturer(): Promise<void> {
  try {
    if (this.capturer === undefined) {
      throw new Error(`Release AudioCapturer at undefined state`);
    }
    let state = this.capturer.state;
    if (state === audio.AudioState.STATE_INVALID) {
      this.capturer = undefined;
      throw new Error(`AudioCapturer at invalid state.`);
    }
    if (state !== audio.AudioState.STATE_RUNNING) {
      return;
    }
    await this.capturer.stop();
    fileIo.closeSync(this.recordFile?.fd);
  } catch (error) {
    Logger.error(TAG, `stopCapturer error. message:${(error as BusinessError).message}`);
  }
}
```

4. Cancel the listening events and release resources.

```
async releaseCapturer(): Promise<void> {
  try {
    if (this.capturer === undefined) {
      throw new Error(`Release AudioCapturer at undefined state`);
    }
    let state = this.capturer.state;
    if (state === audio.AudioState.STATE_INVALID) {
      this.capturer = undefined;
      throw new Error(`AudioCapturer at invalid state.`);
    }
    if (state !== audio.AudioState.STATE_PREPARED && state !== audio.AudioState.STATE_STOPPED) {
      throw new Error(`Release AudioCapturer at wrong state, ${state}`);
    }
    this.capturer.off('readData');
    await this.capturer.release();
    this.capturer = undefined;
  } catch (error) {
    Logger.error(TAG, `releaseCapturer error. message:${(error as BusinessError).message}`);
  }
}
```

#### FAQs

#### How to set the mute interruption mode?

When creating an **AudioCapturer** instance, call [setWillMuteWhenInterrupted()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiocapturer#setwillmutewheninterrupted20) to set whether to enable the mute interruption mode for the current audio recording stream.

```
// Set if capturer want to be muted
this.capturer.setWillMuteWhenInterrupted(true).catch((error: BusinessError) => {
  Logger.error(TAG, `setWillMuteWhenInterrupted error. message:${error.message}`);
});
```

#### How to set echo cancellation?

When setting **audio.AudioCapturerInfo**, set [SourceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#sourcetype8) to **SOURCE_TYPE_VOICE_COMMUNICATION** or **SOURCE_TYPE_LIVE**.

#### How to obtain the audio amplitude?

When developing communication apps, you need to implement an audio recording waveform to reflect the current recording volume in scenarios such as voice recording and sending, as well as music recording. For details about the audio recording waveform, see [Audio Waveform Animation Based on AudioRenderer and AudioCapturer](https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-audio-ripple-animation).

#### Sample Code

- Recording Audio Using AudioCapturer (ArkTS)
