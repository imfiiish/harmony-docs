---
title: "Formatted Audio Playback Using AVPlayer (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-playing-formatted-audio-based-avplayer-arkts
fileName: bpta-playing-formatted-audio-based-avplayer-arkts
lang: en
section: "Best practices > Feature development > Media > Audio and Video > Audio Playback"
updated: "2026-11-23 13:49:17"
---
# Formatted Audio Playback Using AVPlayer (ArkTS)

#### Overview

**AVPlayer** supports formatted audio such as WAV, MP3, and FLAC, offering both ArkTS and native APIs. This guide demonstrates how to implement formatted audio playback using the ArkTS APIs of **AVPlayer**, covering scenarios such as basic playback controls, precise seeking, muted playback, speed adjustment, volume control, focus management, background playback with media controller integration, and cold start.

The implementation results are shown below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/84dFma3lR9KnYA1-tNFhHA/en-us_image_0000002795564362.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=86D6F35D7A2D11A44126F1E6700BC4FB6EC0FB586B001A04E91B4E0EE7FB9563)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/xn_2hcp9S8GKkhYCDGCleQ/en-us_image_0000002795404434.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=57E347BA02F9585B6BBDEFB1AE507B798CD849145830E7B080C1EA123E0964BE)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c5/v3/2-_hiw5cRBiCk-8jS3ecHQ/en-us_image_0000002795404428.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=31CF49496BF421854039562EB04B169FFBA016009ABE4E7998053C2A7337B30F)

#### Scenario Analysis

| Scenario | Description | Implementation |
| --- | --- | --- |
| [Basic Playback Controls](#section1764813377511) | Load, play, pause, and release audio resources, along with other basic playback controls. | Use the [AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer) APIs. |
| [Seek Playback](#section16920851193717) | Slide the progress bar to jump to a specific playback position. | Use the [Slider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-slider) component to implement the progress bar. In the [onChange()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-slider#onchange) callback, capture the target timestamp triggered by the progress adjustment and use the [seek()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#seek9) API of **AVPlayer** to jump to the target position. |
| [Muted Playback](#section125715278533) | Toggle mute for media playback. | Use [setMediaMuted()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#setmediamuted12) of **AVPlayer**. |
| [Track Switching](#section590418431566) | Switch between tracks by tapping the previous or next button, or selecting a track from the playlist. | Call [reset()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#reset9-1) to reset the player status and assign a new track resource to the **fd** or **fdSrc** property of **AVPlayer**. |
| [Speed Adjustment](#section189460361122) | Adjust the playback speed using a speed control panel. | Use [setSpeed()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#setspeed9) to set the playback speed. |
| [Volume Control](#section88718617116) | Adjust the playback volume using a volume control panel. | Use [setVolume()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#setvolume9) to set the playback volume. |
| [Integration with the Media Controller](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-playing-pcm-audio-based-audiorenderer#section06660114245) | Manage playback, pausing, track switching, progress adjustment, and loop mode toggling via the media controller. | For details on the principle, solution, and development procedure, see [Integration with the Media Controller](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-playing-pcm-audio-based-audiorenderer#section06660114245). |
| [Background Playback](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-playing-pcm-audio-based-audiorenderer#section1749719114143) | Sustain audio playback when the app moves to the background. | For details on the principle, solution, and development procedure, see [Background Playback](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-playing-pcm-audio-based-audiorenderer#section1749719114143). |
| [Cold Start and Historical Playlist](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-playing-pcm-audio-based-audiorenderer#section476545143517) | Resume playback via the media controller's play button or historical playlist after the app process is terminated. | For details on the principle, solution, and development procedure, see [Cold Start and Historical Playlist](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-playing-pcm-audio-based-audiorenderer#section476545143517). |

#### Basic Playback Controls

#### When to Use

Use [AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer) to implement core audio playback capabilities, including audio resource loading, playing, pausing, stopping, and releasing.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/YI_lb0uvQXu5DKXKNUo-GQ/en-us_image_0000002823964423.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=689F8DB8B40B208AA840A3813F9771A244EABDCE657C38A8858A1C7E0ACCCED9)

#### How to Implement

Use the [AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer) APIs to implement features such as play and pause. Note that the player must be in the correct state before any operation is performed. For example, the play operation can only be successfully executed when the current state is prepared, paused, or completed. Otherwise, the system may throw exceptions or produce undefined behavior. For a detailed mapping of states to APIs, see the playback state transition figure in [Using AVPlayer to Play Videos (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-playback).

The specific development steps are as follows:

1. Call createAVPlayer() to create an AVPlayer instance. Upon successful creation, the player enters the idle state.
2. Register the on('stateChange') callback to obtain the current state change.
  Because the proper execution of **AVPlayer** APIs is strictly dependent on the current player state, it is highly recommended that you register the [on('stateChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#onstatechange9) listener or use the **state** property of **AVPlayer** to verify the state before performing operations. This prevents exceptions and improves development efficiency.
3. Register the on('error') callback to listen for error events and quickly locate the fault based on error messages.
4. Configure the playback resources via properties such as url or fdSrc. Once they are set, the player enters the initialized state.
5. Call the prepare() API to prepare for audio playback. This API can be called only when the player is in the initialized state. The state changes can be detected by the on('stateChange') event. After prepare() is called, the player enters the prepared state.
6. Call the play() API to play the audio resource.
  The player does not immediately enter the initialized state after the properties such as **url** and **fdSrc** are set in step 4, nor does it immediately enter the prepared state after [prepare()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#prepare9) is executed in step 5. You must wait for the [on('stateChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#onstatechange9) event to confirm the state transition to initialized before proceeding to the next step; otherwise, the execution will fail.
  7. Call the [pause()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#pause9) API to pause the audio resource.
  8. Call the [stop()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#stop9) API to stop playback.
  9. Call the [release()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#release9) API to release the playback resource.

#### How to Develop

1. Call the [createAVPlayer()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-f#mediacreateavplayer9) API to create an **AVPlayer** instance.

```
// Initialize the player
public async initAVPlayer() {
  if (this.avPlayer) {
    Logger.info(TAG, 'avPlayer already created');
    return;
  }
  this.avPlayer = await media.createAVPlayer();
  this.genSpeedMap();
  Logger.info(TAG, `createAVPlayer success, curState is ${this.avPlayer?.state}`);
  this.setAVPlayerCallbacks();
  Logger.info(TAG, `setAVPlayerCallbacks success, curState is ${this.avPlayer?.state}`);
}
```

2. Register the [on('stateChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#onstatechange9) callback to obtain the current state change.

```
// Watch state
private stateChangeCallback() {
  if (!this.avPlayer) {
    Logger.error(TAG, `stateChangeCallback , avPlayer is undefined`);
    return;
  }
  this.avPlayer.on('stateChange', async (state: media.AVPlayerState, reason: media.StateChangeReason) => {
    this.currentState = state;
    switch (state) {
      case 'idle':
        Logger.info(TAG, `state idle called , resson is ${reason}`);
        break;
      case 'initialized':
        Logger.info(TAG, `state initialized called , resson is ${reason}`);
        this.setAudioRendererInfo();
        this.prepare();
        break;
      case 'prepared':
        Logger.info(TAG, `state prepared called , resson is ${reason}`);
        if (this.waitPlay) {
          this.play();
        }
        break;
      // ...
    }
  });
  Logger.info(TAG, `set stateChangeCallback success`);
}
```

3. Register the [on('error')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#onerror9) callback to listen for error events.

```
private errorCallback() {
  if (!this.avPlayer) {
    return;
  }
  this.avPlayer.on('error', (error: BusinessError) => {
    Logger.error(TAG, `errorCallback , code is ${error.code} message is ${error.message}`);
  });
}
```

4. Set the playback resource via properties like [url](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#properties) and [fdSrc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#properties).

```
async loadSongAssent(songRawFileDescriptor: resourceManager.RawFileDescriptor) {
  if (!songRawFileDescriptor) {
    Logger.error(TAG, `loadSongAssent faile : songRawFileDescriptor get failed`);
    return;
  }
  if (!this.avPlayer) {
    return;
  }
  this.avPlayer.fdSrc = songRawFileDescriptor;
  Logger.info(TAG, `set avPlayer url is ${this.avPlayer.fdSrc}, curState is ${this.avPlayer?.state}`);
}
```

5. Call the [prepare()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#prepare9) API to prepare for audio playback.

```
// Prepare the player
public async prepare() {
  if (!this.avPlayer) {
    Logger.info(TAG, 'avPlayer is undefined')
    return;
  }
  await this.avPlayer.prepare().then(() => {
    Logger.info(TAG, `prepare success , curState is ${this.avPlayer?.state}`);
    AppStorage.setOrCreate('totalTime', MediaTools.msToCountdownTime(this.avPlayer?.duration!));
    AppStorage.setOrCreate('totalMsTime', this.avPlayer?.duration!);
    AppStorage.setOrCreate('progressMax', this.avPlayer?.duration!);
  });
}
```

6. Call the [play()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#play9) API to play the audio resource.

```
public async play() {
  if (!this.avPlayer) {
    Logger.info(TAG, 'avPlayer is undefined')
    return;
  }
  if (this.currentState !== 'prepared' && this.currentState !== 'paused' && this.currentState !== 'stopped' &&
    this.currentState !== 'completed') {
    this.waitPlay = true;
    Logger.info(TAG, 'avPlayer current playState is not prepared')
    return;
  }
  await this.avPlayer.play();
  this.waitPlay = false;
  Logger.info(TAG, 'play success');
  this.updateIsPlay(true);
  Logger.info(TAG, `curState is ${this.avPlayer?.state}`);
}
```

7. Call the [pause()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#pause9) API to pause playback.

```
public pause() {
  if (!this.avPlayer) {
    Logger.info(TAG, 'avPlayer is undefined')
    return;
  }
  this.avPlayer.pause();
  this.updateIsPlay(false);
}
```

8. Call the [stop()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#stop9) API to stop playback.

```
public async stop() {
  if (!this.avPlayer) {
    Logger.error(TAG, 'avPlayer is undefined')
    return;
  }
  await this.avPlayer.stop();
  await this.avPlayer.reset();
  Logger.info(TAG, 'avPlayer stop success')
}
```

9. Call the [release()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#release9) API to release the playback resource.

```
public release() {
  if (!this.avPlayer) {
    Logger.error(TAG, 'avPlayer is undefined')
    return;
  }
  this.avPlayer.release();
  Logger.error(TAG, 'avPlayer release success');
}
```

#### Seek Playback

#### When to Use

Tap or drag the progress bar to seek to a specific timestamp.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9b/v3/zZNRUNUAQjiShGtZc_qk3g/en-us_image_0000002824004399.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A0D6EB0BCED9B2426DB1D004023F3FD0822940009794B5DA48DF71881B34BBC)

#### How to Implement

Use the [Slider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-slider) component to implement the progress bar. In the [onChange()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-slider#onchange) callback, capture the target timestamp triggered by the progress adjustment and use the [seek()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#seek9) API of **AVPlayer** to jump to the target position.

#### How to Develop

Call the [seek()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#seek9) API of **AVPlayer** to jump to the target timestamp.

```
public seek(ms: number) {
  if (!this.avPlayer) {
    Logger.info(TAG, 'avPlayer is undefined')
    return;
  }
  this.avPlayer.seek(ms);
}
```

#### Muted Playback

#### When to Use

Enable or disable muted playback via a toggle on the screen button.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/Me4Q7vuRRriK3oAknFtibQ/en-us_image_0000002795564368.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=49BEB21167E398CEAB8EE04E82F905329E1B28C2D27B255AEB9FFECE50B1580B)

#### How to Implement

Call the [setMediaMuted()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#setmediamuted12) API of **AVPlayer**. Setting the second parameter to **true** enables muted playback, while setting it to **false** disables muted playback.

#### How to Develop

Call the [setMediaMuted()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#setmediamuted12) API of **AVPlayer** to set muted playback.

```
public setSilentMode(isSilentMode: boolean) {
  if (!this.avPlayer) {
    Logger.error(TAG, 'avPlayer is undefined')
    return;
  }
  this.avPlayer.setMediaMuted(media.MediaType.MEDIA_TYPE_AUD, isSilentMode);
  Logger.info(TAG, `avPlayer setMediaMuted is ${isSilentMode} success`)
}
```

#### Track Switching

#### When to Use

Switch between tracks by tapping the previous or next button, or selecting a track from the playlist.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/2gMIiNVKQIW9-iQ7NJyjFA/en-us_image_0000002824004397.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=BD05CEA00D3CD1B8ADB4B002219A005E1EDF1CF4370567ED55F9271D0ED92DD6)

#### How to Implement

Call [reset()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#reset9-1) to reset the player status and assign a new track resource to the **fd** or **fdSrc** property of **AVPlayer**.

#### How to Develop

1. Stop the current track and call [reset()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#reset9-1) to reset the player status.

```
public async stop() {
  if (!this.avPlayer) {
    Logger.error(TAG, 'avPlayer is undefined')
    return;
  }
  await this.avPlayer.stop();
  await this.avPlayer.reset();
  Logger.info(TAG, 'avPlayer stop success')
}
```

2. Assign a new track resource to the **fd** or **fdSrc** property of **AVPlayer**.

```
async loadSongAssent(songRawFileDescriptor: resourceManager.RawFileDescriptor) {
  if (!songRawFileDescriptor) {
    Logger.error(TAG, `loadSongAssent faile : songRawFileDescriptor get failed`);
    return;
  }
  if (!this.avPlayer) {
    return;
  }
  this.avPlayer.fdSrc = songRawFileDescriptor;
  Logger.info(TAG, `set avPlayer url is ${this.avPlayer.fdSrc}, curState is ${this.avPlayer?.state}`);
}
```

#### Speed Adjustment

#### When to Use

Adjust the playback speed using a speed control panel.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/b7ltYdI1SmmVBotFYje7YA/en-us_image_0000002823964419.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=87578B2CD0231B62FFA9B1073FAAC008E7D2F11409B7DD705D64CEADFF8A4059)

#### How to Implement

Obtain the target speed value from the speed control panel and pass the value to the [setSpeed()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#setspeed9) API.

#### How to Develop

1. Obtain the speed value from the speed control panel and pass it to the [setSpeed()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#setspeed9) API.

```
Slider({
  value: this.speed,
  min: 0.25,
  max: 2,
  step: 0.25,
  style: SliderStyle.OutSet
})
  .layoutWeight(1)
  .showTips(true, this.speed.toString())
  .showSteps(true)
  .onChange((value: number, mode: SliderChangeMode) => {
    this.speed = value;
    MediaControlCenter.getInstance().setSpeed(this.speed);
    console.info('value:' + value + 'mode:' + mode.toString());
  })
```

2. Use [setSpeed()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#setspeed9) to set the playback speed.

```
// Set Speed
public setSpeed(speed: number) {
  if (!this.avPlayer) {
    Logger.info(TAG, 'avPlayer is undefined')
    return;
  }
  Logger.info(TAG, `set speed is ${speed}`)
  this.avPlayer.setSpeed(this.switchSpeed(speed));
}
```

#### Volume Control

#### When to Use

Adjust the playback volume using a volume control panel.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/cB3zUIY8ShKmD3wg8SULCw/en-us_image_0000002824004405.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=9B83E94C94FD1D7BC7ACD4C60EE1CFAA90B9B253BDC61D3636BC6D1BD51D1999)

#### How to Implement

Obtain the target volume value from the volume control panel and pass the value to the [setVolume()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#setvolume9) API.

#### How to Develop

1. Obtain the volume value from the volume control panel and pass it to the [setVolume()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#setvolume9) API.

```
Slider({
  value: this.volume,
  min: 0,
  max: 100,
  step: 1,
  style: SliderStyle.OutSet
})
  .showTips(false)
  .layoutWeight(1)
  .onChange((value: number, mode: SliderChangeMode) => {
    this.volume = value;
    if (this.volume === 0) {
      this.isSilentMode = true
    } else {
      this.isSilentMode = false;
    }
  })
```

2. Use [setVolume()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#setvolume9) to set the playback volume.

```
// Set Volume
public setVolume(volume: number) {
  if (!this.avPlayer) {
    Logger.info(TAG, 'avPlayer is undefined')
    return;
  }
  Logger.info(TAG, `set volume is ${volume}`)
  this.avPlayer.setVolume(volume / 100);
}
```

#### FAQs

#### What should I do if an AVPlayer method returns the error "Operation not allowed."?

**Symptom**

Calls to **AVPlayer** methods such as **prepare()**, **play()**, or **stop()** fail, returning the error message "Operation not allowed." Common scenarios include:

- Calling prepare() immediately after setting properties like url and fdSrc.
- Calling play() immediately after invoking the prepare() API.

**Possible causes**

The current state of **AVPlayer** does not support the requested operation. Before calling an API, you must verify **AVPlayer**'s current playback state. Before performing an operation, ensure that **AVPlayer** is in the correct state. For example, the **play()** API can only be executed when **AVPlayer** is in the prepared, paused, or completed state. Regarding the scenarios mentioned above, the causes are as follows:

- After properties like url and fdSrc are set, AVPlayer does not transition to the initialized state instantly. If prepare() is called immediately on the next line of code after the url property is set, AVPlayer may still be in the idle state. In this case, the error message "Operation not allowed." may be displayed.
- Similarly, AVPlayer does not immediately transition to the prepared state after prepare() is called. Calling play() before the transition is complete will likely cause the execution to fail.

**Solution**

1. Familiarize yourself with which APIs can be called in specific playback states. For a detailed mapping of states to APIs, see the playback state transition figure in [Using AVPlayer to Play Videos (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-playback).

2. Execute the corresponding API after ensuring the player is in the appropriate playback state. It is highly recommended to register the [on('stateChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#onstatechange9) listener to monitor state transitions. Only execute the corresponding API once **AVPlayer** has reached the required state: Call [prepare()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#prepare9) only after the [on('stateChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#onstatechange9) callback confirms **AVPlayer** is in the initialized state, and call [play()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#play9) only after the [on('stateChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#onstatechange9) callback confirms **AVPlayer** is in the prepared state.

```
// Watch state
private stateChangeCallback() {
  if (!this.avPlayer) {
    Logger.error(TAG, `stateChangeCallback , avPlayer is undefined`);
    return;
  }
  this.avPlayer.on('stateChange', async (state: media.AVPlayerState, reason: media.StateChangeReason) => {
    this.currentState = state;
    switch (state) {
      case 'idle':
        Logger.info(TAG, `state idle called , resson is ${reason}`);
        break;
      case 'initialized':
        Logger.info(TAG, `state initialized called , resson is ${reason}`);
        this.setAudioRendererInfo();
        this.prepare();
        break;
      case 'prepared':
        Logger.info(TAG, `state prepared called , resson is ${reason}`);
        if (this.waitPlay) {
          this.play();
        }
        break;
      // ...
    }
  });
  Logger.info(TAG, `set stateChangeCallback success`);
}
```

#### Sample Code

- Formatted Audio Playback Using AVPlayer (ArkTS)
