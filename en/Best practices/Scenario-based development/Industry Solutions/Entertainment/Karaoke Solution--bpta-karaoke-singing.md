---
title: "Karaoke Solution"
source: https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-karaoke-singing
fileName: bpta-karaoke-singing
lang: en
section: "Best practices > Scenario-based development > Industry Solutions > Entertainment"
updated: "2026-11-23 13:52:38"
---
# Karaoke Solution

#### Overview

This document is intended for developers of karaoke apps. It describes how to develop a karaoke app based on [Interface (AudioCapturer)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiocapturer), [Interface (AudioRenderer)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer), [Interface (AudioLoopback)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audioloopback), [Interface (AudioRoutingManager)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audioroutingmanager), and [Interface (AVPlayer)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer) in common scenarios of mainstream karaoke apps in the market. This document guides you to implement common karaoke features, such as [synchronous playback of the original singer and accompaniment](#section1431816338165), [karaoke recording and collection](#section5737811161413), [audio mixing of human voice and accompaniment](#section16271239854), [karaoke audio monitoring](#section728015301074), [karaoke reverb sound effect](#section4522123111718), and [karaoke device check management](#section123557411719).

#### Scenario Analysis

The following table describes the implementation of each karaoke feature.

| Feature | Implementation |
| --- | --- |
| Synchronous playback of the original singer and accompaniment | [OH_AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-oh-avplayer) |
| Karaoke recording and collection | AudioCapturer |
| audio mixing of human voice and accompaniment | Native PCM audio mixing algorithm. For details, see [Audio Mixing of Human Voice and Accompaniment](#section16271239854). |
| Karaoke audio monitoring | Hardware audio monitoring: AudioLoopback Software audio monitoring: AudioCapturer + AudioRenderer |
| Karaoke reverb sound effect | [AudioLoopbackReverbPreset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audioloopbackreverbpreset21) |
| Karaoke device check management | AudioRoutingManager |

#### Synchronous playback of the Original Singer and Accompaniment

#### When to Use

When playing karaoke, tap the original singer or accompaniment button on the home page to play the original music with human voice or the accompaniment music in real time. Tap the volume button at the bottom of the home page. The volume setting panel is displayed. You can adjust the player volume by setting the accompaniment volume. The following figure shows the volume setting for the accompaniment.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/NFJzMiLFQ5WYZNnhZfe3oA/en-us_image_0000002795565202.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0CFC9566099C622FBBA9383362AE4DA58DADEECC651AF56369F03B889E2D2FA)

#### How to Implement

Two independent [OH_AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-oh-avplayer) components are used as the original singer player and accompaniment player. In original singer mode, the volume of the accompaniment player is set to 0. In accompaniment mode, the volume of the original singer player is set to 0. The two players play the content synchronously and share the playback position of the original singer player.

| Mode | Playback Mode Value | Original Singer Volume | Accompaniment Volume |
| --- | --- | --- | --- |
| Original signer | ORIGINAL | Accompaniment volume set by volume adjustment | 0 |
| Accompaniment | ACCOMPANIMENT | 0 | Accompaniment volume set by volume adjustment |

#### How to Develop

1. Create an original singer player and an accompaniment player using [OH_AVPlayer_Create()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-h#oh_avplayer_create).

```
// Create players
g_originalPlayer = OH_AVPlayer_Create();
g_accompanimentPlayer = OH_AVPlayer_Create();
```

2. Set the volume of the original singer player and accompaniment player using [OH_AVPlayer_SetVolume()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-h#oh_avplayer_setvolume) based on the playback mode.

```
if (g_playMode == PlayMode::ORIGINAL) {
    originalVolume = g_musicVolume;
    accompanimentVolume = 0.0f;
} else if (g_playMode == PlayMode::ACCOMPANIMENT) {
    originalVolume = 0.0f;
    accompanimentVolume = g_musicVolume;
}

if (g_originalPlayer) {
    OH_AVPlayer_SetVolume(g_originalPlayer, originalVolume, originalVolume);
}
if (g_accompanimentPlayer) {
    OH_AVPlayer_SetVolume(g_accompanimentPlayer, accompanimentVolume, accompanimentVolume);
}
```

3. Set the message callback listener function of the original singer player through [OH_AVPlayer_SetOnInfoCallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-h#oh_avplayer_setoninfocallback), and obtain the current playback position of the original singer player in the callback function.

```
// Set original player callback
OH_AVPlayer_SetOnInfoCallback(g_originalPlayer, OnOriginalInfo, nullptr);
```

```
static void OnOriginalInfo([[maybe_unused]] OH_AVPlayer *player, AVPlayerOnInfoType type, OH_AVFormat *infoBody,
                           [[maybe_unused]] void *userData) {
    // ...
    switch (type) {
    case AV_INFO_TYPE_POSITION_UPDATE:
        OH_AVFormat_GetIntValue(infoBody, OH_PLAYER_CURRENT_POSITION, &value);
        g_position = value;
        break;
    // ...
    }
}
```

4. Use [OH_AVPlayer_Seek()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-h#oh_avplayer_seek) to set the same playback position for the two players.

```
if (g_originalPlayer) {
    OH_AVPlayer_Seek(g_originalPlayer, position, AV_SEEK_PREVIOUS_SYNC);
}
if (g_accompanimentPlayer) {
    OH_AVPlayer_Seek(g_accompanimentPlayer, position, AV_SEEK_PREVIOUS_SYNC);
}
g_position = position;
```

#### Karaoke Recording and Collection

#### When to Use

During karaoke playing, the audio data collected by the microphone needs to be recorded for subsequent audio mixing of the human voice and accompaniment, audio monitoring, and karaoke file saving. Tap the recording button at the bottom of the home screen to start recording.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/lna0y8l4Timjv5hQUgsBEg/en-us_image_0000002795405264.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=3A0AA71344A9306FDD462655A58228A8510A44F280C8DE103E7F5B13681770A2)

#### How to Implement

You can use [Interface (AudioCapturer)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiocapturer) to record audio data in pulse code modulation (PCM) mode. The recording parameters are as follows.

| Parameter | Value | Description |
| --- | --- | --- |
| Sampling rate | 44100 Hz | CD sound quality criterion |
| Number of audio channels | 2 | Stereo |
| Bit depth | 16-bit | S16LE format |
| Encoding type | RAW | PCM raw data |

#### How to Develop

1. Create an audio collector using [audio.createAudioCapturer()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-f#audiocreateaudiocapturer8).

```
try {
  this.audioCapturer = await audio.createAudioCapturer({
    streamInfo: {
      samplingRate: audio.AudioSamplingRate.SAMPLE_RATE_44100,
      channels: audio.AudioChannel.CHANNEL_2,
      sampleFormat: audio.AudioSampleFormat.SAMPLE_FORMAT_S16LE,
      encodingType: audio.AudioEncodingType.ENCODING_TYPE_RAW
    },
    capturerInfo: {
      source: audio.SourceType.SOURCE_TYPE_MIC,
      capturerFlags: 0
    }
  });
  // ...
  Logger.info(TAG, 'AudioCapturer created & started');
} catch (error) {
  Logger.error(TAG, `startCapturer failed, code is ${error.code}, message is ${error.message}`);
}
```

2. Set the recording callback through [on('readData')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiocapturer#onreaddata11) to save the received PCM audio data to a file.

```
this.audioCapturer.on('readData', (buffer: ArrayBuffer): void => {
  if (!this.isCapturing || !buffer) {
    return;
  }
  // Write to file for recording
  if (this.recordingFile) {
    try {
      fs.writeSync(this.recordingFile.fd, buffer);
      this.recordedBytes += buffer.byteLength;
    } catch (error) {
      Logger.error(TAG, 'File write failed');
      fs.closeSync(this.recordingFile.fd);
      this.recordingFile = null;
    }
  }
});
```

3. Start recording through [start()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiocapturer#start8).

```
// Start AudioCapturer
await this.audioCapturer.start();
```

#### Audio Mixing of Human Voice and Accompaniment

#### When to Use

After recording, mix the human voice and accompaniment into one file. The file can be directly previewed, exported, or released. Tap the volume button at the bottom of the home page. The volume setting panel is displayed. Enable the mixing mode to enable the audio mixing and synthesis feature. The following figure shows the settings of the mixing mode.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/4gQBtiUnSoeGlquzYYDc8g/en-us_image_0000002823965251.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=225E302800DAFDE0B458F24C194D965A86A3D8FE7C86FBC7E4FF0F12BBB6D9FC)

#### How to Implement

Extract the human voice PCM data saved by [Karaoke Recording and Collection](#section5737811161413) and mix it with the accompaniment PCM data. During mixing, keep the human voice unchanged and adjust the accompaniment PCM data based on the accompaniment volume.

The mixing formula is as follows: PCM audio mixing data = Human voice PCM data + Accompaniment PCM data x Accompaniment volume.

#### How to Develop

1. Read the human voice PCM data.

```
// Load voice pcm data
bool LoadVoicePcm(char *voicePath, std::vector<uint8_t> &voicePcmData) {
    std::ifstream voiceFile(voicePath, std::ios::binary);
    if (!voiceFile.is_open()) {
        OH_LOG_ERROR(LOG_APP, "Failed to open voice file: %{public}s", voicePath);
        return false;
    }

    voiceFile.seekg(0, std::ios::end);
    size_t voiceFileSize = voiceFile.tellg();
    voiceFile.seekg(0, std::ios::beg);

    if (voiceFileSize <= WAV_HEADER_SIZE) {
        OH_LOG_ERROR(LOG_APP, "Voice file too small: %{public}zu", voiceFileSize);
        voiceFile.close();
        return false;
    }

    size_t voicePcmSize = voiceFileSize - WAV_HEADER_SIZE;
    voicePcmData.resize(voicePcmSize);
    voiceFile.read(reinterpret_cast<char *>(voicePcmData.data()), voicePcmSize);
    if (voiceFile.gcount() != voicePcmSize) {
        OH_LOG_ERROR(LOG_APP, "Failed to read voice file");
        voiceFile.close();
        return false;
    }
    voiceFile.close();
    return true;
}
```

2. Read the accompaniment PCM data.

```
RawFile *rawFile = OH_ResourceManager_OpenRawFile(g_resourceManager, wavFileName.c_str());
if (!rawFile) {
    OH_LOG_ERROR(LOG_APP, "%s not found in rawfile", wavFileName.c_str());
    napi_value result;
    napi_get_boolean(env, false, &result);
    return result;
}

int64_t wavFileSize = OH_ResourceManager_GetRawFileSize(rawFile);
if (wavFileSize <= WAV_HEADER_SIZE) {
    OH_LOG_ERROR(LOG_APP, "WAV file too small: %{public}ld", wavFileSize);
    OH_ResourceManager_CloseRawFile(rawFile);
    napi_value result;
    napi_get_boolean(env, false, &result);
    return result;
}

std::vector<uint8_t> wavData(wavFileSize);
OH_ResourceManager_ReadRawFile(rawFile, wavData.data(), wavFileSize);
OH_ResourceManager_CloseRawFile(rawFile);

size_t pcmSize = wavFileSize - WAV_HEADER_SIZE;
g_accompanimentPcmData.assign(wavData.begin() + WAV_HEADER_SIZE, wavData.end());
g_accompanimentLoaded = true;
```

3. Mix the human voice PCM data and accompaniment PCM data.

```
// Simple mixing: voice + accompaniment * musicVolume
// Assumes both are 16-bit PCM
for (size_t i = 0; i < mixSize; i += DEFAULT_BITS_PER_SAMPLE / SIZE_8BITS) {
    if (i + 1 < mixSize) {
        // Read voice sample (16-bit little-endian)
        int16_t voiceSample = static_cast<int16_t>(voicePcmData[i] | (voicePcmData[i + 1] << SHIFT_8BITS));
        // Read accompaniment sample
        int16_t musicSample = 0;
        if (i + 1 < accompanimentPcmData.size()) {
            musicSample =
                static_cast<int16_t>(accompanimentPcmData[i] | (accompanimentPcmData[i + 1] << SHIFT_8BITS));
        }
        // Mix (voice + accompaniment * volume)
        int32_t mixedSample = voiceSample + static_cast<int32_t>(musicSample * musicVolume);
        // Prevent overflow: clamp to 16-bit PCM range
        if (mixedSample > PCM_16BIT_MAX) {
            mixedSample = PCM_16BIT_MAX;
        } else if (mixedSample < PCM_16BIT_MIN) {
            mixedSample = PCM_16BIT_MIN;
        }
        // Write mixed sample
        int16_t finalSample = static_cast<int16_t>(mixedSample);
        mixedPcmData[i] = static_cast<uint8_t>(finalSample & 0xFF);
        mixedPcmData[i + 1] = static_cast<uint8_t>((finalSample >> SHIFT_8BITS) & 0xFF);
    }
}
```

#### Karaoke Audio Monitoring

#### When to Use

Audio monitoring refers to the real-time transmission of audio to the earphones through the earphone system so that users can hear their voices, accompaniments, or other required information. In karaoke apps, the recorded human voice and background music are sent to the earphone in real time, allowing users to adjust instantly based on the feedback and achieve a better experience. Tap the volume button at the bottom of the home page. The volume setting panel is displayed. You can set hardware audio monitoring and software audio monitoring in audio monitoring mode and adjust the audio monitoring volume. The following figure shows the audio monitoring settings.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/XU94YsjtS26YB9-d9IJZOw/en-us_image_0000002823965245.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=42DD6C41269962893F42314A12ABB0122804B01F8A191A2C4CD9263C5F6895F8)

#### How to Implement

Currently, the system supports both hardware and software audio monitoring solutions. For details about the principles, see [Audio Monitoring Based on Audio Capabilities](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-audio-in-ear-monitor). The following table describes the implementation methods.

| Audio Monitoring Mode | Implementation |
| --- | --- |
| Hardware audio monitoring | AudioLoopback |
| Software audio monitoring | AudioCapturer + AudioRenderer |

#### How to Develop

1. For hardware audio monitoring

- Call isAudioLoopbackSupported() to check whether the current system supports the audio monitoring mode. If yes, call audio.createAudioLoopback() to create an audio monitor.
  ```
  const mode: audio.AudioLoopbackMode = audio.AudioLoopbackMode.HARDWARE;
  const streamManager = this.audioManager.getStreamManager();
  if (!streamManager.isAudioLoopbackSupported(mode)) {
    return { success: false, error: 'AudioLoopback not supported' };
  }
  
  this.audioLoopback = await audio.createAudioLoopback(mode);
  Logger.info(TAG, 'AudioLoopback created');
  ```
- Obtain the audio monitoring state via the getStatus() method. When the monitoring state is AudioLoopbackStatus.AVAILABLE_IDLE, it indicates that audio monitoring is available. At this point, you can call the enable() method with the parameter true passed in to enable audio monitoring.
  ```
  const status = await this.audioLoopback.getStatus();
  if (status === audio.AudioLoopbackStatus.AVAILABLE_RUNNING) {
    return { success: true };
  }
  if (status !== audio.AudioLoopbackStatus.AVAILABLE_IDLE) {
    return { success: false, error: 'AudioLoopback invalid state: ' + status };
  }
  const success = await this.audioLoopback.enable(true);
  if (!success) {
    return { success: false, error: 'AudioLoopback enable failed' };
  }
  ```
- Adjust the audio monitoring volume using setVolume().
  ```
  try {
    await this.audioLoopback.setVolume(volume);
  } catch (error) {
    Logger.error(TAG, 'AudioLoopback setVolume failed');
  }
  ```

2. For software audio monitoring

- Save the recorded audio data based on Karaoke Recording and Collection for playback in audio monitoring.
- Create an audio player using audio.createAudioRenderer(). The playback parameters are the same as the recording parameters of Karaoke Recording and Collection.
  ```
  this.audioRenderer = await audio.createAudioRenderer({
    streamInfo: {
      samplingRate: audio.AudioSamplingRate.SAMPLE_RATE_44100,
      channels: audio.AudioChannel.CHANNEL_2,
      sampleFormat: audio.AudioSampleFormat.SAMPLE_FORMAT_S16LE,
      encodingType: audio.AudioEncodingType.ENCODING_TYPE_RAW
    },
    rendererInfo: {
      usage: audio.StreamUsage.STREAM_USAGE_VOICE_COMMUNICATION,
      rendererFlags: 0
    }
  });
  ```
- Set the playback callback through on('writeData') and write the PCM audio data recorded by Karaoke Recording and Collection to the callback event.
  ```
  let bufferSize: number = this.recordedBytes;
  this.writeDataCallback = (buffer: ArrayBuffer): audio.AudioDataCallbackResult | void => {
    if (!this.rendererFile) {
      Logger.error(TAG, 'rendererFile is undefined');
      return audio.AudioDataCallbackResult.INVALID;
    }
    let options: Options = {
      offset: bufferSize,
      length: buffer.byteLength
    };
    let bufferLength = 0;
    try {
      bufferLength = fs.readSync(this.rendererFile.fd, buffer, options);
    } catch (error) {
      Logger.error(TAG, `Error reading file, code is ${error.code}, message is ${error.message}`);
      return audio.AudioDataCallbackResult.INVALID;
    }
  
    bufferSize += bufferLength;
    if (bufferLength < buffer.byteLength) {
      let view = new DataView(buffer);
      for (let i = bufferLength; i < buffer.byteLength; i++) {
        view.setUint8(i, 0);
      }
    }
    return audio.AudioDataCallbackResult.VALID;
  };
  ```
- Start playback through start().
  ```
  // Start audioRenderer
  await this.audioRenderer.start();
  ```
- Adjust the audio monitoring volume using setVolume().
  ```
  try {
    await this.audioRenderer.setVolume(volume);
  } catch (error) {
    Logger.error(TAG, 'AudioRenderer setVolume failed');
  }
  ```

#### Karaoke Reverb Sound Effect

#### When to Use

Reverb is a core audio beautification feature of karaoke. It simulates different environmental effects to make the sound more full and clear. Tap the sound effect button at the bottom of the home page. The sound effect setting panel is displayed, where you can select different reverb sound effects. The following figure shows the sound effect setting panel.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/ZOlB6VTqToSNydIuSLlJZA/en-us_image_0000002824005235.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=CABBCD34F1569F764D93B86862C656B9DF75B93F64EA176BCCDEA08715510BF4)

#### How to Implement

After using **AudioLoopback** to enable the hardware audio monitoring, you can set the reverb mode of the audio monitoring through [setReverbPreset()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audioloopback#setreverbpreset21). The preset reverb types of [AudioLoopbackReverbPreset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audioloopbackreverbpreset21) are as follows.

| Name | Enumerated Value | Number | Description |
| --- | --- | --- | --- |
| ORIGINAL | AudioLoopbackReverbPreset.ORIGINAL | 1 | Maintains the original reverb without enhancement. |
| KTV | AudioLoopbackReverbPreset.KTV | 2 | KTV-style reverb. |
| THEATER | AudioLoopbackReverbPreset.THEATER | 3 | Theater-style reverb. |
| CONCERT | AudioLoopbackReverbPreset.CONCERT | 4 | Concert-style reverb. |

The reverb sound effect takes effect only when the hardware audio monitoring is enabled. The software audio monitoring is not supported.

#### How to Develop

Set the reverb mode of the audio monitoring through [setReverbPreset()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audioloopback#setreverbpreset21).

```
setReverbEffect(preset: audio.AudioLoopbackReverbPreset): void {
  if (!this.audioLoopback) {
    return;
  }
  try {
    this.audioLoopback.setReverbPreset(preset);
  } catch (error) {
    Logger.error(TAG, 'AudioLoopback setReverbPreset failed');
  }
}
```

#### Karaoke Device Check Management

#### When to Use

During karaoke playing, the earphones connection status is detected in real time, and the corresponding processing is performed based on the status change. The following table describes the processing methods.

| Scenario | Solution |
| --- | --- |
| Wired earphones connected | Update the device status and allow the audio monitoring feature to be enabled. |
| Wired earphones disconnected | Automatically disable the audio monitoring feature and notify the user. |
| Bluetooth earphones connected/disconnected | Update the device name. |

Tap the device button at the bottom of the home page. The device panel is displayed, showing the device connection status. The following figure shows the device panel.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/63/v3/pt2xLvqJQGGfPVzj2047GQ/en-us_image_0000002795565196.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=81D63A45E0A9F94462FA768AC7791C44AAC3CFB28CD61ED8AD9DD506828AAA6D)

#### How to Implement

**AudioRoutingManager** provides the capability of managing global audio devices, including querying device information and listening for device connection status changes.

#### How to Develop

1. Create an **AudioRoutingManager** instance.

```
// Get AudioRoutingManager
this.audioManager = audio.getAudioManager();
this.audioRoutingManager = this.audioManager.getRoutingManager();
```

2. Use [on('deviceChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audioroutingmanager#ondevicechange9) to listen for the audio device connection status changes.

```
const listener = async (deviceChangeInfo: audio.DeviceChangeAction): Promise<void> => {
  Logger.info(TAG, '========== DEVICE CHANGE EVENT ==========');
  Logger.info(TAG, `Change type=${deviceChangeInfo.type}`);

  if (!deviceChangeInfo.deviceDescriptors || deviceChangeInfo.deviceDescriptors.length === 0) {
    return;
  }
  for (let i = 0; i < deviceChangeInfo.deviceDescriptors.length; i++) {
    const dev = deviceChangeInfo.deviceDescriptors[i];
    Logger.info(TAG, `Changed device type=${dev.deviceType} role=${dev.deviceRole}`);
  }

  // Record previous headset status
  const previousWiredHeadset = this.deviceState.hasWiredHeadset;

  // Query latest device status
  await this.queryAudioDevices();

  // Notify all registered callbacks
  for (const callback of this.callbacks) {
    callback(this.deviceState, previousWiredHeadset);
  }
};

this.deviceChangeListener = listener;
this.audioRoutingManager?.on('deviceChange', audio.DeviceFlag.ALL_DEVICES_FLAG, listener);
```

3. Obtain the audio device list through [getDevices()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audioroutingmanager#getdevices9), obtain the status of wired earphones and Bluetooth earphones through the device's [DeviceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#devicetype), and obtain the name of Bluetooth earphones through the device name.

```
const allDevices: audio.AudioDeviceDescriptors =
  await this.audioRoutingManager.getDevices(audio.DeviceFlag.ALL_DEVICES_FLAG);
Logger.info(TAG, `getDevices returned, count=${allDevices.length}`);

// Reset device status
this.deviceState.hasWiredHeadset = false;
this.deviceState.hasBluetoothHeadset = false;
this.deviceState.bluetoothDeviceName = '';

// Iterate all devices to detect wired and bluetooth headset
for (let i = 0; i < allDevices.length; i++) {
  const device: audio.AudioDeviceDescriptor = allDevices[i];
  Logger.info(TAG, `=== Device[${i}] ===`);
  Logger.info(TAG, `  type=${device.deviceType}`);
  Logger.info(TAG, `  role=${device.deviceRole}`);

  if (this.isWiredHeadsetType(device.deviceType)) {
    this.deviceState.hasWiredHeadset = true;
    Logger.info(TAG, '  >>> WIRED/USB HEADSET DETECTED!');
  } else if (this.isBluetoothHeadsetType(device.deviceType)) {
    this.deviceState.hasBluetoothHeadset = true;
    this.deviceState.bluetoothDeviceName = device.name;
    Logger.info(TAG, '  >>> BLUETOOTH HEADSET DETECTED!');
  }
}
```

```
isWiredHeadsetType(deviceType: number): boolean {
  return deviceType === audio.DeviceType.WIRED_HEADSET ||
    deviceType === audio.DeviceType.WIRED_HEADPHONES ||
    deviceType === audio.DeviceType.USB_HEADSET;
}
```

```
isBluetoothHeadsetType(deviceType: number): boolean {
  return deviceType === audio.DeviceType.BLUETOOTH_SCO || deviceType === audio.DeviceType.BLUETOOTH_A2DP;
}
```

4. After detecting that the wired earphones are disconnected, disable the audio monitoring feature and notify the user.

```
// Handle wired headset disconnect
if (previousWiredHeadset && !state.hasWiredHeadset && this.earMonitorEnabled) {
  this.setEarMonitorEnabled(false);
  AppStorage.setOrCreate(KeyConstants.KEY_EAR_ENABLED, this.earMonitorEnabled);
  this.showToast($r('app.string.wired_headset_offline'));
}
```

#### Sample Code

- Developing a Karaoke App
