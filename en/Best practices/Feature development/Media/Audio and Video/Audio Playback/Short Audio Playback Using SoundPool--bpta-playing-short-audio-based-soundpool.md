---
title: "Short Audio Playback Using SoundPool"
source: https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-playing-short-audio-based-soundpool
fileName: bpta-playing-short-audio-based-soundpool
lang: en
section: "Best practices > Feature development > Media > Audio and Video > Audio Playback"
updated: "2026-11-23 13:49:20"
---
# Short Audio Playback Using SoundPool

#### Overview

**SoundPool** is designed for short audio effects, such as app startup sounds or notification tones. With **SoundPool** called, the app only needs to provide the audio source without handling data parsing or decoding. This guide helps you implement short audio playback using **SoundPool**, covering scenarios such as basic playback, speed adjustment, loop playback, and volume adjustment.

The implementation results are shown below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/S_six7-oQD21h8v2fUvFeA/en-us_image_0000002823965669.png?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=06102F19BD75702A2BEE7B4445D1DFE56F9A33896F1008138F0FCFF4EA500457)

#### Specifications and Constraints

- File size limit:
  **SoundPool** currently supports the playback of audio resources with a decoded size of 1 MB or less. For long audio files that exceed 1 MB after decoding, only the first 1 MB of data is captured and played.

- Supported protocols

| Type | Description |
| --- | --- |
| Local playback | Supports file descriptor only; file paths are prohibited. |

- Supported audio formats

| Audio Container | Encoding Specification |
| --- | --- |
| m4a | AAC |
| aac | AAC |
| mp3 | MP3 |
| ogg | Vorbis |
| wav | PCM |

- SoundPool instance limits:
  - Before API version 18, the implementation of the SoundPool object uses a singleton pattern. Only one SoundPool instance can be created per app process.
  - Since API version 18, the implementation of the SoundPool object uses a multi-instance pattern. A maximum of 128 SoundPool instances can be created per app process.

#### How to Implement

Load and play audio resources by creating a **SoundPool** instance. You can set playback parameters such as the playback rate, volume, and loop mode for an audio stream.

When **SoundPool** is used to play short audio and [StreamUsage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#streamusage) is set to music, movie, or audiobook, the concurrent mode is used by default for audio focus requests. This means playback will not interrupt other audio streams. For issues regarding focus management during development, see the [audio focus management solution](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-audio-focus-management#section8811136185118).

#### How to Develop

1. Create a **SoundPool** instance.

```
// The parameter 'usage' in audioRenderInfo takes the values of STREAM_USAGE_UNKNOWN, STREAM_USAGE_MUSIC, and STREAM_USAGE_MOVIE.
// When STREAM_USAGE_AUDIOBOOK is used, the SoundPool plays short sounds in the mixing mode and will not interrupt the playback of other audio.
let audioRendererInfo: audio.AudioRendererInfo = {
  usage: audio.StreamUsage.STREAM_USAGE_MUSIC, // The type of audio stream used: Music. Configure according to the business scenario and refer to StreamUsage.
  rendererFlags: 1 // Set rendererFlags to 1 for low-latency path playback
};
// Create an instance of soundPool.
this.soundPool = await media.createSoundPool(14, audioRendererInfo);
```

2. Set the [on('loadComplete')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-multimedia-soundpool#onloadcomplete) callback to listen for the resource loading completion state. Ensure that subsequent playback operations are performed after the resource is fully loaded. Otherwise, an exception will be thrown.

```
// Loading completion callback.
async loadCallback() {
  if (!this.soundPool) {
    hilog.error(0xFF00, 'SoundPool', `soundPool is undefined`);
    return;
  }
  this.soundPool.on('loadComplete', (soundId: number) => {
    this.soundId = soundId;
    hilog.info(0xFF00, 'SoundPool', `load soundPool soundId: ${this.soundId}`);
  })
}
```

3. Set the [on('playFinished')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-multimedia-soundpool#onplayfinished) or [on('playFinishedWithStreamId')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-multimedia-soundpool#onplayfinishedwithstreamid18) callback to listen for the playback completion event.

```
setPlayFinishedCallback() {
  if (!this.soundPool) {
    hilog.error(0xFF00, 'SoundPool', `soundPool is undefined`);
    return;
  }
  this.soundPool.on('playFinished', () => {
    hilog.info(0xFF00, 'SoundPool', `Succeeded in playFinished`);
  })
}
```

4. Set the [on('error')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-multimedia-soundpool#onerror) callback to listen for error events, enabling rapid troubleshooting and debugging.

```
// Set error type listening.
setErrorCallback() {
  if (!this.soundPool) {
    hilog.error(0xFF00, 'SoundPool', `soundPool is undefined`);
    return;
  }
  this.soundPool.on('error', (error: BusinessError) => {
    hilog.error(0xFF00, 'SoundPool',
      `error happened, error code is :' ${error.code}, error message is ${error.message}`);
  })
}
```

5. Call the [load()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-multimedia-soundpool#load) method to load audio resources.

```
// Load audio resources.
let context = this.getUIContext().getHostContext();
let fileDescriptor = await context!.resourceManager.getRawFd('test.ogg');
this.soundId = await this.soundPool.load(fileDescriptor.fd, fileDescriptor.offset, fileDescriptor.length);
```

6. Call the [play()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-multimedia-soundpool#play) method to play audio resources.

```
async playSoundPool() {
  if (!this.soundPool) {
    hilog.error(0xFF00, 'SoundPool', `soundPool is undefined`);
    return;
  }
  this.soundPool.setPriority(this.soundId, 999);
  // Please perform the 'play' operation only after the audio resource is fully loaded, that is, after receiving the 'loadComplete' callback.
  this.streamId = await this.soundPool.play(this.soundId);
}
```

7. Customize the playback effect by configuring **PlayParameters** or calling individual methods such as [setLoop](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-multimedia-soundpool#setloop), [setPriority](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-multimedia-soundpool#setpriority), [setvolume](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-multimedia-soundpool#setvolume), and [setRate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-multimedia-soundpool#setrate-1). The following example demonstrates how to set the loop mode for short audio. The same logic is applicable to the calling of other methods.

```
if (!this.soundPool) {
  hilog.error(0xFF00, 'SoundPool', `soundPool is undefined`);
  return;
}
// ...
await this.soundPool.setLoop(this.streamId, 2);
```

8. Stop playback, cancel the listener, and release the **SoundPool** instance.

```
async setOffCallback() {
  if (!this.soundPool) {
    hilog.error(0xFF00, 'SoundPool', `soundPool is undefined`);
    return;
  }
  this.soundPool.off('loadComplete');
  this.soundPool.off('playFinished');
  this.soundPool.off('error');
}
```

```
async release() {
  if (!this.soundPool) {
    hilog.error(0xFF00, 'SoundPool', `soundPool is undefined`);
    return;
  }
  // Terminate the playback of the specified stream.
  await this.soundPool.stop(this.streamId);
  // Uninstall audio resources.
  await this.soundPool.unload(this.soundId);
  // Turn off the monitoring.
  this.setOffCallback();
  // Release SoundPool.
  await this.soundPool.release();
  this.streamId = 0;
}
```

#### Sample Code

- Short Audio Playback Using SoundPool
