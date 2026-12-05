---
title: "Low-Power Rules in Music Playback Scenarios"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-music-playback-scenarios
fileName: bpta-music-playback-scenarios
lang: en
section: "Best practices > Application Quality > Power Consumption  > Optimizing Application Power Consumption > Low Power Consumption of Foreground Tasks > Proper Use of Foreground Resources"
updated: "2026-11-23 13:53:25"
---
# Low-Power Rules in Music Playback Scenarios

#### Rules

- Disable the sound effect processing algorithm when the music application is muted.
- Set a correct application type for the music application during music playback to leverage the system's low-power scheme.
- Disable playback state settings when music is played in the background. You can use AVSession Kit to set the resource duration, playback state (paused or played), playback position, and speed, without the application updating the playback progress in real time.

#### How to Develop

To avoid high power consumption caused by the redundant sound effect processing algorithm for muted playback, you can set the sound effect mode of the current playback instance to disable the application sound effect as follows.

```
import { audio } from '@kit.AudioKit';
import { BusinessError } from '@kit.BasicServicesKit';
audioRenderer!.setAudioEffectMode(audio.AudioEffectMode.EFFECT_NONE, (err: BusinessError) => {
  if (err) {
    hilog.error(0x0000, 'Sample', `Failed to set params, code is ${err.code}, message is ${err.message}`);
    return;
  } else {
    hilog.info(0x0000, 'Sample', 'Callback invoked to indicate a successful audio effect mode setting.');
  }
});
```

Set

usage

to

audio.StreamUsage.STREAM_USAGE_MUSIC

to ensure that music applications can leverage the system's low-power scheme.

```
import { audio } from '@kit.AudioKit';
let audioStreamInfo: audio.AudioStreamInfo = {
  samplingRate: audio.AudioSamplingRate.SAMPLE_RATE_44100,
  channels: audio.AudioChannel.CHANNEL_1,
  sampleFormat: audio.AudioSampleFormat.SAMPLE_FORMAT_S16LE,
  encodingType: audio.AudioEncodingType.ENCODING_TYPE_RAW
};
let audioRendererInfo: audio.AudioRendererInfo = {
  usage: audio.StreamUsage.STREAM_USAGE_MUSIC,
  rendererFlags: 0
};
let audioRendererOptions: audio.AudioRendererOptions = {
  streamInfo: audioStreamInfo,
  rendererInfo: audioRendererInfo
};
audio.createAudioRenderer(audioRendererOptions, (err, data) => {
  if (err) {
    hilog.error(0x0000, 'Sample', `Invoke createAudioRenderer failed, code is ${err.code}, message is ${err.message}`);
    return;
  } else {
    hilog.info(0x0000, 'Sample', 'Invoke createAudioRenderer succeeded.');
    let audioRenderer = data;
  }
});
```

When a music application is set to play in the background, the playback position must be specified for the playback controller to start from. This eliminates the need for frequent updates to the progress bar, thereby preventing increased binder load.

```
import { avSession } from '@kit.AVSessionKit';

const uiContext: UIContext | undefined = AppStorage.get('uiContext');
let context: Context = uiContext?.getHostContext()!;

async function setListener(): Promise<void> {
  // Assuming that a session has been created, see the previous example for how to create a session
  let type: avSession.AVSessionType = 'audio';
  let session: avSession.AVSession = await avSession.createAVSession(context, 'SESSION_NAME', type);

  // Set the duration of the property
  let metadata: avSession.AVMetadata = {
    assetId: '0',
    title: 'TITLE',
    mediaImage: 'IMAGE',
    duration: 23000, // The duration of the resource, measured in milliseconds
  };
  session.setAVMetadata(metadata).then(() => {
    hilog.info(0x0000, 'Sample', `SetAVMetadata successfully`);
  }).catch((err: BusinessError) => {
    hilog.error(0x0000, 'Sample', `Failed to set AVMetadata. Code: ${err.code}, message: ${err.message}`);
  });

  // Set Status: Playback Status, Progress Position, Playback Speed, Cache Time
  let playbackState: avSession.AVPlaybackState = {
    state: avSession.PlaybackState.PLAYBACK_STATE_PLAY, // Playback status
    position: {
      elapsedTime: 1000, // The position that has been played, in ms
      updateTime: new Date().getTime(), // The timestamp of when the app updated the current location, in ms
    },
    speed: 1.0, // Optional, the default is 1.0, the speed of playback, set according to the speed supported in the app, the system does not do verification
    bufferedTime: 14000, // Optional, the time for which the resource is cached, in ms
  };
  session.setAVPlaybackState(playbackState, (err) => {
    if (err) {
      hilog.error(0x0000, 'Sample', `Failed to set AVPlaybackState. Code: ${err.code}, message: ${err.message}`);
    } else {
      hilog.info(0x0000, 'Sample', `SetAVPlaybackState successfully`);
    }
  });
}
```

#### Debugging and Verification

You can check

usage

by running the following commands:

```
hdc shell
hilog | grep usage
```

The following figure shows the execution result.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/j4y1VZBnRiS-m687j8X4Rw/en-us_image_0000002795405310.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=48170BDA6FBDD652E50CB0FBA557FF75D103E7E4F2A70AB457E02BA6550A2A79)
