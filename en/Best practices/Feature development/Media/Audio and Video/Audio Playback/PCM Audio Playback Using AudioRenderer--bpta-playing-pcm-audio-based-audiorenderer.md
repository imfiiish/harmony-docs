---
title: "PCM Audio Playback Using AudioRenderer"
source: https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-playing-pcm-audio-based-audiorenderer
fileName: bpta-playing-pcm-audio-based-audiorenderer
lang: en
section: "Best practices > Feature development > Media > Audio and Video > Audio Playback"
updated: "2026-11-23 13:49:11"
---
# PCM Audio Playback Using AudioRenderer

#### Overview

**AudioRenderer** provides ArkTS APIs for audio playback and supports only PCM format. This guide demonstrates how to implement PCM playback using **AudioRenderer**, covering scenarios such as basic playback controls, precise seeking, muted playback, speed adjustment, volume control, focus management, background playback with media controller integration, and cold start.

The implementation results are shown below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/PSkaZzhpTIGfP87nuDuNQA/en-us_image_0000002795405396.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=BE78420C3E7CE59E28B943127CDD9A89164E09D4B14C802B91A220246147DD1D)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/k3h0AmB7TdSwvVbEImO_Ag/en-us_image_0000002823965383.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=37F4A672D8C922ADAFB9C1C30AAC98687679F9D8AA583625D7C5A29FFE0AF765)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/5TE7W4kTQqeyBGKjtdqfRw/en-us_image_0000002824005367.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=E5686E0CD69D768361A4A27D8C531583182AC4F8A32CD7465123DC85023A5A34)

#### Scenario Analysis

| Scenario | Description | Implementation |
| --- | --- | --- |
| [Basic Playback Controls](#section1764813377511) | Load, play, pause, and release audio resources, along with other basic playback controls. | Use the [Interface (AudioRenderer)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer) interface. |
| [Seek Playback](#section16920851193717) | Slide the progress bar to jump to a specific playback position. | Use the [Slider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-slider) component to implement the progress bar and trigger progress adjustment in the [on('writeData')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer#onwritedata11) callback of **AudioRenderer**. |
| [Muted Playback](#section125715278533) | Toggle mute for media playback. | Use the [setSilentModeAndMixWithOthers()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer#setsilentmodeandmixwithothers12) method of [Interface (AudioRenderer)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer). |
| [Track Switching](#section590418431566) | Switch between tracks by tapping the previous or next button, or selecting a track from the playlist. | Write different audio resource data into the buffer within the [on('writeData')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer#onwritedata11) callback of **AudioRenderer**. |
| [Speed Adjustment](#section189460361122) | Select different playback speeds. | Use the [setSpeed()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer#setspeed11) method of [Interface (AudioRenderer)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer) to set the playback speed. |
| [Volume Control](#section88718617116) | Adjust the playback volume using a volume control panel. | Use the [setVolume()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer#setvolume9) method of [Interface (AudioRenderer)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer) to set the playback volume. |
| [Integration with the Media Controller](#section06660114245) | Manage playback, pausing, track switching, progress adjustment, and loop mode toggling via the media controller. | Use [AVSession Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avsession-kit) to implement integration with the media controller. |
| [Background Playback](#section1749719114143) | Sustain audio playback when the app moves to the background. | Integrate with the media controller, request background execution permissions, and create a persistent background task to ensure uninterrupted audio playback. |
| [Cold Start and Historical Playlist](#section476545143517) | Resume playback via the media controller's play button or historical playlist after the app process is terminated. | Register and adapt to the [integration solution](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/intents-habit-rec-access-programme) to support the background startup mode. |
| [Low-Power Audio Playback](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/power-saving-for-playback) | Low-power audio playback is an audio rendering solution implemented through hardware-software-chip synergy. It expands the internal buffer of the audio renderer, enabling the system to fill high-capacity audio data in a single operation. This allows the primary processor to extend sleep cycles, reducing the overhead of frequent data handling and the system-level power consumption. | For details, see [Low-Power Audio Playback](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/power-saving-for-playback). |

#### Basic Playback Controls

#### When to Use

Use [Interface (AudioRenderer)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer) to implement basic audio playback capabilities, including audio resource loading, playing, pausing, stopping, and releasing.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3a/v3/zFB1Xc16SZu1EqxWhdGDYA/en-us_image_0000002795565326.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=A4B11D0ADFEF1E4439711EF078AE49766EE1EF710F5BDF2548C2029EC39F2796)

#### How to Implement

You can use the [Interface (AudioRenderer)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer) API to create an **AudioRenderer** instance. To implement resource loading, write the acquired audio data into the callback event via the [on('writeData')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer#onwritedata11) callback of **AudioRenderer**. Basic playback operations—including starting, pausing, stopping, and releasing resources—are handled through the [start()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer#start8), [pause()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer#pause8), [stop()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer#stop8), and [release()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer#release8) methods of **AudioRenderer**.

For details about the relationship between the calling of different APIs in [Interface (AudioRenderer)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer) and the status changes, see [Using AudioRenderer for Audio Playback (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-audiorenderer-for-playback).

#### How to Develop

1. Create an **AudioRenderer** instance.

```
public async initAudioRenderer() {
  if (this.audioRenderer) {
    await this.audioRenderer.release();
    Logger.info(TAG, 'audioRenderer release ')
  }
  let audioStreamInfo: audio.AudioStreamInfo = {
    samplingRate: audio.AudioSamplingRate.SAMPLE_RATE_48000,
    channels: audio.AudioChannel.CHANNEL_2,
    sampleFormat: audio.AudioSampleFormat.SAMPLE_FORMAT_S16LE,
    encodingType: audio.AudioEncodingType.ENCODING_TYPE_RAW
  };

  let audioRendererInfo: audio.AudioRendererInfo = {
    usage: audio.StreamUsage.STREAM_USAGE_MUSIC,
    rendererFlags: 0,
    volumeMode: audio.AudioVolumeMode.SYSTEM_GLOBAL
  };

  let audioRendererOptions: audio.AudioRendererOptions = {
    streamInfo: audioStreamInfo,
    rendererInfo: audioRendererInfo
  };
  try {
    let audioRenderer = await audio.createAudioRenderer(audioRendererOptions);
    Logger.info(TAG, 'Invoke createAudioRenderer succeeded.');
    this.audioRenderer = audioRenderer;
    this.setAudioRendererCallbacks();
  } catch (err) {
    Logger.error(TAG, `Invoke createAudioRenderer failed, message is ${err}`);
  }
}
```

2. Load audio resources.

```
public loadSongAsset(songRawFileDescriptor: resourceManager.RawFileDescriptor) {
  if (!songRawFileDescriptor) {
    Logger.error(TAG, `loadSongAsset failed: songRawFileDescriptor get failed`);
    return;
  }
  this.initOffset = songRawFileDescriptor.offset;
  this.currentOffset = this.initOffset;
  Logger.info(TAG, `current currentOffset is ${this.currentOffset}`)
  this.bufferNeedRead = songRawFileDescriptor.length;
  this.bufferRead = 0;
  this.songRawFileDescriptor = songRawFileDescriptor;
}
```

3. Set the [on('writeData')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer#onwritedata11) callback and write the acquired audio data into the callback event to implement resource loading.

```
// Set the data read retrieval call function
private setWriteDataCallback() {
  if (!this.audioRenderer) {
    Logger.error(TAG, 'writeData fail, audioRenderer is undefined');
    return;
  }
  let secondBufferWalk = SECOND_BUFFER_WALK;
  let bufferWalk = 0;
  let lastFd: number | undefined = undefined;
  let options: Options;
  try {
    this.audioRenderer.on('writeData', (buffer) => {
      if (this.isStopped || !this.songRawFileDescriptor || !this.songRawFileDescriptor.fd) {
        return;
      }
      if (lastFd !== this.songRawFileDescriptor.fd) {
        lastFd = this.songRawFileDescriptor.fd;
        bufferWalk = 0;
      }
      options = {
        offset: this.currentOffset,
        length: buffer.byteLength
      };
      try {
        fileIo.readSync(this.songRawFileDescriptor.fd, buffer, options);
      } catch (err) {
        Logger.error(TAG, `readSync failed,code is ${(err as BusinessError).code},message is ${(err as BusinessError).message}`);
        return;
      }
      this.currentOffset += buffer.byteLength;
      this.bufferRead = this.currentOffset - this.initOffset;
      bufferWalk += buffer.byteLength;
      if (this.bufferRead <= this.bufferNeedRead) {
        if (bufferWalk >= secondBufferWalk) { // 1s seek
          let curMs = MediaTools.getMsFromByteLength(this.bufferRead);
          this.seek(curMs);
          bufferWalk = 0;
        }
      } else {
        bufferWalk = 0;
        let curMs = MediaTools.getMsFromByteLength(this.songRawFileDescriptor.length);
        Logger.info(TAG, 'setWriteDataCallback CurMs is ' + curMs);
        this.seek(curMs);
        if (!this.isStopped) {
          this.isStopped = true;
          MediaControlCenterCallbackAction.getInstance().doPlayNextAction();
        }
      }
    })
  } catch (error) {
    Logger.error(`writeData Failed. ${error.code} message ${error.message}`);
  }
}
```

4. Start playback.

```
// play music.
public async play() {
  if (!this.audioRenderer) {
    Logger.error(TAG, `audioRenderer is undefined.`);
    return;
  }
  try {
    this.isStopped = false;
    this.isPlaying = true;
    await this.audioRenderer.start().catch((err: BusinessError) => {
      Logger.error(TAG, `start failed,code is ${err.code},message is ${err.message}`);
      this.isStopped = true;
      this.isPlaying = false;
      MediaControlCenterCallbackAction.getInstance().doPauseAction();
    })
  } catch (e) {
    this.isStopped = true;
    this.isPlaying = false;
    MediaControlCenterCallbackAction.getInstance().doPauseAction();
    Logger.error(TAG, `start failed,audioRenderer is undefined`);
  }
}
```

5. Pause playback.

```
// Pause music.
public async pause() {
  if (this.audioRenderer) {
    try {
      await this.audioRenderer.pause().catch((err: BusinessError) => {
        Logger.error(TAG, `pause failed,code is ${err.code},message is ${err.message}`);
      })
      Logger.info(TAG, 'pause success');
    } catch (e) {
      Logger.error(TAG, `pause failed,audioRenderer is undefined`);
    }
  }
}
```

6. Stop playback.

```
// Stop music
public async stop() {
  if (this.audioRenderer) {
    try {
      this.isStopped = true;
      this.isPlaying = false;
      await this.audioRenderer.stop().catch((err: BusinessError) => {
        Logger.error(TAG, `stop failed,code is ${err.code},message is ${err.message}`);
      })
      this.curMs = 0;
      await new Promise<void>((resolve) => setTimeout(resolve, 50));
      Logger.info(TAG, 'stop success');
    } catch (e) {
      Logger.error(TAG, `stop failed,audioRenderer is undefined`);
    }
  }
}
```

7. Release the instance to terminate playback.

```
// Release audioRenderer
public async release() {
  this.isStopped = true;
  this.isPlaying = false;
  if (this.audioRenderer) {
    try {
      await AudioRendererController.getInstance().stop();
      await this.audioRenderer.release().catch((err: BusinessError) => {
        Logger.error(TAG, `release failed,code is ${err.code},message is ${err.message}`);
      })
      Logger.info(TAG, 'release success');
    } catch (err) {
      Logger.error(TAG,
        `release failed,audioRenderer is undefined, code is ${JSON.stringify(err.code)},
        message is ${JSON.stringify(err.message)}`);
    } finally {
      this.songRawFileDescriptor = undefined;
    }
  } else {
    this.songRawFileDescriptor = undefined;
  }
}
```

#### Seek Playback

#### When to Use

Tap or drag the progress bar to seek to a specific timestamp.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/KAa-wZYEQISZ04m1Qkroww/en-us_image_0000002824005363.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=2715028C073C9FA30DA8B7481F3EBE77EE5913039D2F9ABF352F12DBE0E26878)

#### How to Implement

In a PCM file, the number of audio frames per second and the number of bytes per frame are constant, allowing the data offset for any given timestamp to be precisely calculated. When a user drags the progress bar to a specific time, the corresponding start position within the audio resource is calculated. In the **on('writeData')** callback of **AudioRenderer**, the app fetches the audio data starting from this calculated offset and writes it into the callback to implement seek playback. For an alternative solution, refer to [How to Implement](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-playing-pcm-audio-based-ohaudio#section5752111843915) in the [Seek Playback](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-playing-pcm-audio-based-ohaudio#section16920851193717) section of [PCM Audio Playback Using OHAudio](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-playing-pcm-audio-based-ohaudio).

Audio frame size = Number of channels × (Sampling bit depth/8), in bytes.

Bytes per second (PCM) = Number of audio frames per second × Audio frame size, in bytes.

- Sampling rate: equals the number of frames per second (e.g., a sampling rate of 48,000 means 48,000 audio frames per second). This is configured via the AudioSamplingRate property of AudioStreamInfo in the AudioRendererOptions API when you create an AudioRenderer instance using audio.createAudioRenderer().
- Channels: determines the audio frame size. One frame consists of one sample from each channel. This is configured via the AudioChannel property of AudioStreamInfo in the AudioRendererOptions API when you create an AudioRenderer instance using audio.createAudioRenderer().
- Sampling bit depth: determines the audio frame size, in bits (1 byte = 8 bits). This is configured via the AudioSampleFormat property of AudioStreamInfo in the AudioRendererOptions API when you create an AudioRenderer instance using audio.createAudioRenderer(). See the table below for the mapping between formats and bit depths.

As configured in [How to Develop](#section167679401369) step 1 of the [Basic Playback Controls](#section1764813377511) section, the setup uses a 48,000 Hz sampling rate, dual channels, and 16-bit depth. The calculation is as follows:

Audio frame size = 2 × (16/8) = 4 bytes

Bytes per second (PCM) = 48,000 × 2 × (16/8) = 192,000 bytes

| **Enumerated Value of AudioSampleFormat** | Sampling Bit Depth |
| --- | --- |
| SAMPLE_FORMAT_U8 | 8-bit |
| SAMPLE_FORMAT_S16LE | 16-bit |
| SAMPLE_FORMAT_S24LE | 24-bit |
| SAMPLE_FORMAT_S32LE | 32-bit |
| SAMPLE_FORMAT_F32LE | 32-bit |

#### How to Develop

1. Calculate the bytes per second for the PCM data.

```
export const SECOND_BUFFER_WALK = 48000 * 2 * (16 / 8);
```

2. Calculate the byte offset for the target seek time.

```
static getOffsetFromTime(curMs: number) {
  return (curMs / 1000) * SECOND_BUFFER_WALK;
}
```

3. Execute the seek operation. Combine the target time's byte count with the file's initial offset to locate the precise data position.

```
// Seek play music.
public seek(ms: number) {
  if (ms < 0) {
    Logger.error(TAG, 'Invalid seek position')
  }
  this.curMs = ms;
  this.currentOffset = this.initOffset + MediaTools.getOffsetFromTime(this.curMs);
  MediaControlCenterCallbackAction.getInstance().doUpdateProgressAction(ms);
}
```

4. In the [on('writeData')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer#onwritedata11) callback of **AudioRenderer**, fetch the audio resource starting from the calculated offset and write it into the callback.

```
// Set the data read retrieval call function
private setWriteDataCallback() {
  if (!this.audioRenderer) {
    Logger.error(TAG, 'writeData fail, audioRenderer is undefined');
    return;
  }
  let secondBufferWalk = SECOND_BUFFER_WALK;
  let bufferWalk = 0;
  let lastFd: number | undefined = undefined;
  let options: Options;
  try {
    this.audioRenderer.on('writeData', (buffer) => {
      if (this.isStopped || !this.songRawFileDescriptor || !this.songRawFileDescriptor.fd) {
        return;
      }
      if (lastFd !== this.songRawFileDescriptor.fd) {
        lastFd = this.songRawFileDescriptor.fd;
        bufferWalk = 0;
      }
      options = {
        offset: this.currentOffset,
        length: buffer.byteLength
      };
      try {
        fileIo.readSync(this.songRawFileDescriptor.fd, buffer, options);
      } catch (err) {
        Logger.error(TAG, `readSync failed,code is ${(err as BusinessError).code},message is ${(err as BusinessError).message}`);
        return;
      }
      this.currentOffset += buffer.byteLength;
      this.bufferRead = this.currentOffset - this.initOffset;
      bufferWalk += buffer.byteLength;
      if (this.bufferRead <= this.bufferNeedRead) {
        if (bufferWalk >= secondBufferWalk) { // 1s seek
          let curMs = MediaTools.getMsFromByteLength(this.bufferRead);
          this.seek(curMs);
          bufferWalk = 0;
        }
      } else {
        bufferWalk = 0;
        let curMs = MediaTools.getMsFromByteLength(this.songRawFileDescriptor.length);
        Logger.info(TAG, 'setWriteDataCallback CurMs is ' + curMs);
        this.seek(curMs);
        if (!this.isStopped) {
          this.isStopped = true;
          MediaControlCenterCallbackAction.getInstance().doPlayNextAction();
        }
      }
    })
  } catch (error) {
    Logger.error(`writeData Failed. ${error.code} message ${error.message}`);
  }
}
```

#### Muted Playback

#### When to Use

Enable or disable muted playback via a toggle on the screen button.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/s-KL5c79TqWt6Bqtlj8eEA/en-us_image_0000002795405402.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=B3866E33C6D6DFADA56F4F66A9A96D18DAF80007F441382265858D73C5DE4564)

#### How to Implement

Use the [setSilentModeAndMixWithOthers()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer#setsilentmodeandmixwithothers12) method of [Interface (AudioRenderer)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer) to enable or disable muted playback. If the parameter is set to **true**, muted playback is enabled.

#### How to Develop

Call the [setSilentModeAndMixWithOthers()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer#setsilentmodeandmixwithothers12) API to enable or disable muted playback.

```
// Set the silent mode
public setSilentMode(isSupportSilent: boolean = false) {
  if (!this.audioRenderer || !this.context) {
    return;
  }
  this.audioRenderer.setSilentModeAndMixWithOthers(isSupportSilent);
  AppStorage.setOrCreate(AppStorageKeyConstants.KEY_IS_SILENT_MODE, isSupportSilent);
}
```

#### Track Switching

#### When to Use

Switch between tracks by tapping the previous or next button, or selecting a track from the playlist.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/ikoE-0FYTMGVXc5PNSF9rw/en-us_image_0000002824005373.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=B62C79B5F2627F59FEC0D50E7CD52D2165D67B9EB8BB1DA3CBEFAC1FFE26CFA1)

#### How to Implement

Track switching is achieved through the loading of different resource files and the reading of resource data within the [on('writeData')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer#onwritedata11) callback of **AudioRenderer**.

#### How to Develop

1. Stop the current track and flush the buffer to prevent noise.

```
// Stop music
public async stop() {
  if (this.audioRenderer) {
    try {
      this.isStopped = true;
      this.isPlaying = false;
      await this.audioRenderer.stop().catch((err: BusinessError) => {
        Logger.error(TAG, `stop failed,code is ${err.code},message is ${err.message}`);
      })
      this.curMs = 0;
      await new Promise<void>((resolve) => setTimeout(resolve, 50));
      Logger.info(TAG, 'stop success');
    } catch (e) {
      Logger.error(TAG, `stop failed,audioRenderer is undefined`);
    }
  }
}
```

2. Fetch the next track resource based on the switching mode and execute playback.

```
public async playNext() {
  if (this.isSwitching) {
    Logger.info(TAG, 'playNext skipped, already switching');
    return;
  }
  this.isSwitching = true;
  try {
    await this.stop();
    let nextIndex = this.musicIndex;
    switch (this.playMode) {
      case MusicPlayMode.SINGLE_CYCLE:
        break;
      case MusicPlayMode.ORDER:
        if (this.musicIndex === this.songList.length - 1) {
          nextIndex = 0;
        } else {
          nextIndex += 1;
        }
        break;
      case MusicPlayMode.RANDOM:
        nextIndex = this.setRandom();
        break;
      default:
        break;
    }
    this.updateMusicIndex(nextIndex);
    await this.loadSongAsset();
    Logger.info(TAG, `nextIndex is ${nextIndex}`);
    await this.play();
  } finally {
    this.isSwitching = false;
  }
}
```

#### Speed Adjustment

#### When to Use

Select different playback speeds.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/CgzSgm68RyG6FPcrwpbKvA/en-us_image_0000002795565332.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B128503C585E39AB2551BDB68A46247F543283779E9B8D3CE48900A4766E6A7)

#### How to Implement

Obtain the target speed value by selecting different playback speeds and pass the value to the [setSpeed()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer#setspeed11) API of [Interface (AudioRenderer)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer).

#### How to Develop

1. Obtain the speed value by selecting different playback speeds and pass the value to the [setSpeed()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer#setspeed11) API.

```
@Builder
speedBuilder() {
  Menu() {
    MenuItemGroup({ header: this.speedTitle() }) {
      ForEach(this.speedArr, (speed: number, index: number) => {
        MenuItem({
          content: `${speed}x`,
          symbolEndIcon: this.speed === speed ? new SymbolGlyphModifier($r('sys.symbol.checkmark')).fontSize('24vp') :
            undefined
        })
          .width('100%')
          .onClick(() => {
            this.speed = speed;
            MediaControlCenter.getInstance().setSpeed(this.speed);
          })
      })
    }
  }
  .menuItemDivider({
    strokeWidth: LengthMetrics.vp(0.5),
    mode: DividerMode.EMBEDDED_IN_MENU,
    color: 'rgba(0,0,0,0.2)'
  })
  .width(224)
}
```

2. Set the playback speed using the [setSpeed()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer#setspeed11) API within the supported range.

```
// Set the playback speed
public setSpeed(speed: number) {
  if (this.audioRenderer) {
    try {
      this.audioRenderer.setSpeed(speed);
    } catch (err) {
      Logger.error(TAG, `setSpeed fail, err:${JSON.stringify(err)}`)
    }
  }
}
```

#### Volume Control

#### When to Use

Adjust the playback volume using a volume control panel.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/2dLeLiCkSq6iG3zvKMozog/en-us_image_0000002795405390.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=24FC4987E4390096115D31C618F1F151E402A8D93993C3FF21142001708D0819)

#### How to Implement

Obtain the target volume value from the volume control panel and pass the value to the [setVolume()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer#setvolume9) API of [Interface (AudioRenderer)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer).

#### How to Develop

1. Obtain the volume value from the volume control panel and pass it to the [setVolume()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer#setvolume9) API.

```
Slider({
  value: this.volume * 100,
  min: 0,
  max: 100,
  step: 20,
  style: SliderStyle.OutSet
})
  .showSteps(true)
  .showTips(false)
  .layoutWeight(1)
  .onChange((value: number, mode: SliderChangeMode) => {
    this.volume = value / 100;
    // ...
  })
```

```
@StorageLink(AppStorageKeyConstants.KEY_CURRENT_VOLUME) @Watch('currentVolumeChange') volume: number = 0;
// ...
currentVolumeChange() {
  MediaControlCenter.getInstance().setVolume(this.volume)
}
```

2. Set the playback volume using the [setVolume()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer#setvolume9) method.

```
public setVolume(volume: number) {
  if (!this.audioRenderer) {
    Logger.error(TAG, `audioRenderer is undefined`)
    return;
  }
  this.audioRenderer.setVolume(volume);
}
```

#### Integration with the Media Controller

#### When to Use

Manage playback (play, pause, previous, next) directly through the media controller.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/59/v3/PnkBV0rlTlSIIWQv0YP3dg/en-us_image_0000002823965387.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=16B4AE1204AE3FACAE6EC60626338D24B2FEA6B59B3D874975E80AFD6B401723)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/hTyJH331TUyd6fOfLvDlTA/en-us_image_0000002823965389.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0E3B392F3D110DA2FEEB33ECC0CED7339F6B0CEF903C65976F3223E4E541817)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/OCGmg4LaTsWOmq53sbXaHA/en-us_image_0000002824005379.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC67E14EF5245D2B9EEDE9D90DDA6F220C704C192837324DAD604E91A1EC47EF)

#### How to Implement

Use [AVSession Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avsession-kit) to implement integration with the media controller.

#### How to Develop

1. Call [avSession.createAVSession()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-f#avsessioncreateavsession10) (with [AVSessionType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-t#avsessiontype10) set to **audio**) to create an **AVSession** instance, and then activate it.

```
public async initAVSession() {
  this.context = AppStorage.get(AppStorageKeyConstants.KEY_UI_ABILITY_CONTEXT);
  if (!this.context) {
    Logger.info(TAG, `session create failed, conext is undefined`);
    return;
  }
  this.mediaControlCenter = MediaControlCenter.getInstance();
  try {
    this.aVSession = await avSession.createAVSession(this.context, 'PLAY_AUDIO', 'audio');
    await this.aVSession.activate();
  } catch (error) {
    Logger.error(`createAVSession Failed. ${error.code} message ${error.message}`);
  }
  await this.setAVMetadata();
  this.setLaunchAbility();
  this.setListenerForMesFromController();
  if (this.musicIndex !== undefined) {
    this.getAndUpdateFavoriteState(this.musicIndex.toString());
  }
}
```

2. Call [setAVMetadata()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avsession#setavmetadata10) to provide metadata information for display in the media controller. The metadata includes the media ID (**assetId**), title (**title**), image displayed (**mediaImage**), and media duration (**duration**).

```
// Set metadata
public async setAVMetadata() {
  this.musicIndex = AppStorage.get(AppStorageKeyConstants.KEY_SELECT_INDEX) ?
    AppStorage.get(AppStorageKeyConstants.KEY_SELECT_INDEX) : 0;
  if (!this.musicIndex || this.musicIndex < 0 || this.musicIndex >= this.songList.length) {
    this.musicIndex = 0;
  }
  try {
    if (this.context) {
      let mediaImage = await MediaTools.getPixelMapFromResource(this.context,
        this.songList[this.musicIndex].label as resourceManager.Resource);
      Logger.info(TAG, 'getPixelMapFromResource success' + JSON.stringify(mediaImage));
      let title = '';
      let artist = '';
      if (this.context) {
        if (this.songList[this.musicIndex].title !== undefined) {
          title = this.context.resourceManager.getStringSync(this.songList[this.musicIndex].title?.id);
        }
        if (this.songList[this.musicIndex].singer !== undefined) {
          artist = this.context.resourceManager.getStringSync(this.songList[this.musicIndex].singer?.id);
        }
      } else {
        title = firstSongTitle;
        artist = firstSongSinger;
      }
      let metadata: avSession.AVMetadata = {
        assetId: `${this.musicIndex}`,
        title: title,
        artist: artist,
        mediaImage: mediaImage,
        duration: this.getDuration(),
        avQueueName: 'AudioRendererQueue',
        avQueueId: 'AudioRendererQueueId',
        avQueueImage: mediaImage
      };
      let lrc = await MediaTools.getLrcFromRawFile(this.context, this.songList[this.musicIndex].lyric);
      if (lrc) {
        metadata.lyric = lrc;
      }
      if (this.aVSession) {
        this.aVSession.setAVMetadata(metadata).then(() => {
          Logger.info(TAG, 'SetAVMetadata successfully');
        }).catch((err: BusinessError) => {
          Logger.error(TAG, `SetAVMetadata BusinessError: code: ${err.code}, message: ${err.message}`);
        });
      }
      mediaImage?.release();
    }
  } catch (error) {
    Logger.error(TAG, `SetAVMetadata failed, code: ${(error as BusinessError).code}`);
  }
}
```

3. Set the **UIAbility** to be launched by the Media Controller.

```
// Set LaunchAbility.
private setLaunchAbility() {
  if (!this.context) {
    return;
  }
  let wantAgentInfo: wantAgent.WantAgentInfo = {
    wants: [
      {
        bundleName: this.context.abilityInfo.bundleName,
        abilityName: this.context.abilityInfo.name
      }
    ],
    operationType: wantAgent.OperationType.START_ABILITIES,
    requestCode: 0,
    wantAgentFlags: [wantAgent.WantAgentFlags.UPDATE_PRESENT_FLAG]
  };
  wantAgent.getWantAgent(wantAgentInfo).then((agent) => {
    if (this.aVSession) {
      this.aVSession.setLaunchAbility(agent);
    }
  })
    .catch((err: BusinessError) => {
      Logger.error(TAG, `getWantAgent failed: code: ${err.code}, message: ${err.message}`);
    });
}
```

4. Register event listeners to respond to playback control commands sent by the user from the media controller. The listeners include [on('play')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avsession#onplay10), [on('pause')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avsession#onpause10), [on('playPrevious')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avsession#onplayprevious10), and [on('playNext')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avsession#onplaynext10).

```
// Set listening events
setListenerForMesFromController() {
  if (!this.aVSession) {
    return;
  }
  try {
    this.aVSession.on('play', this.onPlay);
    this.aVSession.on('pause', this.onPause);
    this.aVSession.on('playNext', this.onPlayNext);
    this.aVSession.on('playPrevious', this.onPlayPrevious);
    this.aVSession.on('seek', this.onSeek);
    this.aVSession.on('setLoopMode', this.onSetLoopMode);
    this.aVSession.on('toggleFavorite', this.onToggleFavorite);
  } catch (error) {
    Logger.error(`setListenerForMesFromController Failed. ${error.code} message ${error.message}`);
  }
}
```

5. Call [setAVPlaybackState()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avsession#setavplaybackstate10) to report the audio state information to the media controller for synchronization between the controller and app. The information includes the playback state, position, and duration.

```
// Set favorite state.
private setFavoriteState(isFavorite: boolean) {
  if (this.aVSession) {
    this.aVSession.setAVPlaybackState({ isFavorite }, (err: BusinessError) => {
      if (err) {
        Logger.error(TAG, `setFavoriteState BusinessError: code: ${err.code}, message: ${err.message}`);
      } else {
        Logger.info(TAG, 'setFavoriteState successfully');
      }
    });
  }
}

// Set progress state.
public setProgressState(ms: number) {
  if (this.aVSession) {
    this.aVSession.setAVPlaybackState({
      position: {
        elapsedTime: ms,
        updateTime: new Date().getTime()
      }
    }, (err: BusinessError) => {
      if (err) {
        Logger.error(TAG, `setProgressState BusinessError: code: ${err.code}, message: ${err.message}`);
      } else {
        Logger.info(TAG, 'setProgressState successfully');
      }
    });
  }
}

// Set play state.
public setPlayState(isPlay: boolean) {
  if (!this.aVSession) {
    Logger.error(TAG, 'AVSession is undefined');
    return;
  }
  this.aVSession.setAVPlaybackState({
    state: isPlay ? avSession.PlaybackState.PLAYBACK_STATE_PLAY : avSession.PlaybackState.PLAYBACK_STATE_PAUSE,
  }, (err: BusinessError) => {
    if (err) {
      Logger.error(TAG, `setPlayState BusinessError: code: ${err.code}, message: ${err.message}`);
    } else {
      Logger.info(TAG, 'setPlayState successfully');
    }
  });
}
```

#### Background Playback

#### When to Use

Sustain audio playback when the app moves to the background.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/gg1VTmT7QT-ygyICPQCgHQ/en-us_image_0000002823965377.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=242C8F61E57C1E25470BA2F1422F3127486AC3E927721A80B15AF9F5ABF4F2EB)

#### How to Implement

The implementation builds upon the media controller integration. It also requires requesting background running permissions, configuring the background mode, and creating a continuous background task.

#### How to Develop

1. In the **module.json5** file, configure the [ohos.permission.KEEP_BACKGROUND_RUNNING](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-all#ohospermissionkeep_background_running) permission and the background mode **audioPlayback**.

```
{
  "module": {
    // ...
    "requestPermissions": [
      {
        "name": "ohos.permission.KEEP_BACKGROUND_RUNNING",
        "reason": "$string:reason_background",
        "usedScene": {
          "abilities": [
            "EntryAbility"
          ],
          "when": "always"
        }
      },
    ],
    // ...
  }
}
```

2. Create a background task manager class, call **startContinuousTask** to apply for a continuous background task (set the task type [BackgroundMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resourceschedule-backgroundtaskmanager#backgroundmode) to **AUDIO_PLAYBACK** to implement audio playback in the background), and call **stopContinuousTask** to cancel the continuous task.

```
export class BackgroundUtil {
  // Start background task.
  // @param context
  public static startContinuousTask(context?: common.UIAbilityContext): void {
    if (!context) {
      Logger.error(TAG, 'startContinuousTask failed', `context undefined`);
      return;
    }
    let wantAgentInfo: wantAgent.WantAgentInfo = {
      wants: [
        {
          bundleName: context.abilityInfo.bundleName,
          abilityName: context.abilityInfo.name
        }
      ],
      operationType: wantAgent.OperationType.START_ABILITY,
      requestCode: 0,
      wantAgentFlags: [wantAgent.WantAgentFlags.UPDATE_PRESENT_FLAG]
    };

    wantAgent.getWantAgent(wantAgentInfo).then((wantAgentObj: Object) => {
      try {
        backgroundTaskManager.startBackgroundRunning(context,
          backgroundTaskManager.BackgroundMode.AUDIO_PLAYBACK, wantAgentObj).then(() => {
          Logger.info(TAG, 'startBackgroundRunning succeeded');
        }).catch((error: BusinessError) => {
          Logger.error(TAG, `startBackgroundRunning failed Cause: code ${error.code}`);
        });
      } catch (error) {
        Logger.error(TAG, `startBackgroundRunning failed.message ${(error as BusinessError).message}`);
      }
    })
      .catch((error: BusinessError) => {
        Logger.error('this audioRenderer: ', `getWantAgent failed Cause: code ${error.code}`);
      });
  }

  // Stop background task.
  // @param context
  public static stopContinuousTask(context: common.UIAbilityContext): void {
    try {
      backgroundTaskManager.stopBackgroundRunning(context).then(() => {
        Logger.info('this audioRenderer: ', 'stopBackgroundRunning succeeded');
      }).catch((error: BusinessError) => {
        Logger.error('this audioRenderer: ', `stopBackgroundRunning failed Cause: code ${error.code}`);
      });
    } catch (error) {
      Logger.error(TAG, `stopBackgroundRunning failed. message ${error}`);
    }
  }
}
```

3. Start and stop the continuous background task during playback and pause operations respectively.

```
public async play(index: number = this.musicIndex) {
  Logger.info(TAG, `index is ${index},musicIndex is ${this.musicIndex}`)
  if (!this.mediaControlCenterHandle) {
    Logger.error(TAG, 'mediaControlCenterHandle is undefined');
    return;
  }
  if (index !== this.musicIndex) {
    this.updateMusicIndex(index);
    await this.stop();
    await this.loadSongAsset();
  }
  this.updateIsPlay(true);
  await this.mediaControlCenterHandle.play();
  BackgroundUtil.startContinuousTask(this.context);
}

public pause() {
  if (!this.mediaControlCenterHandle) {
    Logger.error(TAG, 'mediaControlCenterHandle is undefined');
    return;
  }
  this.mediaControlCenterHandle.pause();
  this.updateIsPlay(false);
  if(this.context){
    BackgroundUtil.stopContinuousTask(this.context);
  }
}
```

#### Cold Start and Historical Playlist

#### When to Use

After the user initiates playback and then terminates the app process from the task switcher, they can resume playback by tapping the play button or selecting a historical playlist in the media controller. The media controller will automatically synchronize the current track information and playback state.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/AWaMbF4xRNCbRSaY8ArUgA/en-us_image_0000002795565338.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A67499551C8C0AD58F0A8D9DA007AF566C7708814F2EC5AEE9A6016D01A9CDB)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/_sESQsCwTp-8MA3oyCrQxw/en-us_image_0000002823965381.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE43558C30477131C29CAB850FBA2400C4B3004E4B798CD4A8B8EA7486E7D7A7)

#### How to Implement

Register and adapt to the [device-side intent calling](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/intents-habit-rec-access-programme#calling-a-device-side-intent) to implement one-tap cold start playback and playlist resumption.

#### How to Develop

1. Register a playback intent. Select the **PlayMusicList** intent based on your service logic. Configure the intent in the **insight_intent.json** file of the **PROJECT_HOME/entry/src/main/resources/base/profile** directory. For detailed registration procedure, see [Registering an Intent](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/intents-habit-rec-access-programme#registering-an-intent).

2. Once the intent is registered, set the playback method in the configuration file to implement one-tap cold start playback. When a cold start is triggered via the media controller, the system sends an empty **entityId** in **intentParam**. In this case, the app determines the track to play. When playlist playback is initiated, the system returns a unique **entityId** to the app. The app parses this ID in **intentParam** to resume the corresponding playlist.

```
export default class InsightIntentExecutorImpl extends InsightIntentExecutor {
  onExecuteInUIAbilityBackgroundMode(intentName: string, intentParam: Record<string, Object>):
    Promise<insightIntent.ExecuteResult> {
    switch (intentName) {
      case 'PlayMusicList':
        let entityId: string = (intentParam.items as EntityIdObj[])?.[0]?.entityId;
        return this.playFunc(entityId);
      case 'PlayAudio':
        let data = intentParam as Record<string, string>;
        if (data && data.entityId && typeof data.entityId === 'string' && data.entityId.length > 0) {
          return this.playFunc(data.entityId);
        }
      default:
        break;
    }
    return Promise.resolve({
      code: -1,
      result: {
        message: 'unknown intent'
      }
    } as insightIntent.ExecuteResult)
  }

  // ...
}
```

3. Set the playlist information. Use the [setAVMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avsession#setavmetadata10) API to set the information about the playlist that is being played. The system media information is updated in real time based on the information reported by the app. If the app supports the playlist feature, ensure that [AVMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-i#avmetadata10) always contains the relevant playlist data.

```
// Set metadata
public async setAVMetadata() {
  this.musicIndex = AppStorage.get(AppStorageKeyConstants.KEY_SELECT_INDEX) ?
    AppStorage.get(AppStorageKeyConstants.KEY_SELECT_INDEX) : 0;
  if (!this.musicIndex || this.musicIndex < 0 || this.musicIndex >= this.songList.length) {
    this.musicIndex = 0;
  }
  try {
    if (this.context) {
      let mediaImage = await MediaTools.getPixelMapFromResource(this.context,
        this.songList[this.musicIndex].label as resourceManager.Resource);
      Logger.info(TAG, 'getPixelMapFromResource success' + JSON.stringify(mediaImage));
      let title = '';
      let artist = '';
      if (this.context) {
        if (this.songList[this.musicIndex].title !== undefined) {
          title = this.context.resourceManager.getStringSync(this.songList[this.musicIndex].title?.id);
        }
        if (this.songList[this.musicIndex].singer !== undefined) {
          artist = this.context.resourceManager.getStringSync(this.songList[this.musicIndex].singer?.id);
        }
      } else {
        title = firstSongTitle;
        artist = firstSongSinger;
      }
      let metadata: avSession.AVMetadata = {
        assetId: `${this.musicIndex}`,
        title: title,
        artist: artist,
        mediaImage: mediaImage,
        duration: this.getDuration(),
        avQueueName: 'AudioRendererQueue',
        avQueueId: 'AudioRendererQueueId',
        avQueueImage: mediaImage
      };
      let lrc = await MediaTools.getLrcFromRawFile(this.context, this.songList[this.musicIndex].lyric);
      if (lrc) {
        metadata.lyric = lrc;
      }
      if (this.aVSession) {
        this.aVSession.setAVMetadata(metadata).then(() => {
          Logger.info(TAG, 'SetAVMetadata successfully');
        }).catch((err: BusinessError) => {
          Logger.error(TAG, `SetAVMetadata BusinessError: code: ${err.code}, message: ${err.message}`);
        });
      }
      mediaImage?.release();
    }
  } catch (error) {
    Logger.error(TAG, `SetAVMetadata failed, code: ${(error as BusinessError).code}`);
  }
}
```

#### Sample Code

- PCM Audio Playback Using AudioRenderer
