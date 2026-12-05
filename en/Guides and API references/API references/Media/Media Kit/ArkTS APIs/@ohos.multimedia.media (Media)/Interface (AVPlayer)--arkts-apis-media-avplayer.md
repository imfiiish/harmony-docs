---
title: "Interface (AVPlayer)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer
fileName: arkts-apis-media-avplayer
lang: en
section: "Guides and API references > API references > Media > Media Kit > ArkTS APIs > @ohos.multimedia.media (Media)"
updated: "2026-12-02 11:54:16"
---
# Interface (AVPlayer)

AVPlayer provides APIs to manage and play media assets. It supports audio and video playback, playback control (play, pause, stop, seek, and speed adjustment), status management, and event listening. It is applicable to various scenarios such as local audio and video playback, network streaming media playback, and livestreaming. The AVPlayer can be used to quickly implement playback functions, simplifying the development process and improving app performance and user experience. Before calling any API in AVPlayer, you must use [createAVPlayer()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-f#mediacreateavplayer9) to create an AVPlayer instance.

When using the AVPlayer instance, you are advised to register the following callbacks to proactively obtain status changes: [on('stateChange')](#onstatechange9): listens for AVPlayer state changes. [on('error')](#onerror9): listens for error events.

Your app needs to control the number of AVPlayer instances. After the playback is complete, call **release()** to release resources in a timely manner. You are advised to hold a reasonable number of AVPlayer instances to prevent excessive memory consumption which may trigger the system protection mechanism to terminate the app.

For details about the audio and video playback demo, see [Using AVPlayer to Play Audio (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-avplayer-for-playback) and [Using AVPlayer to Play Videos (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-playback).

- The initial APIs of this module are supported since API version 6. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this interface are supported since API version 9.

#### Modules to Import

```
import { media } from '@kit.MediaKit';
```

#### Properties

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| url9+ | string | No | Yes | URL of the media asset. It can be set only when the AVPlayer is in the idle state. Supported video formats: MP4, MPEG-TS, and MKV. Supported audio formats: M4A, AAC, MP3, OGG, WAV, FLAC, AMR, and APE. **Example of supported URLs**: 1. FD: fd://xx ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/e4gj56eiSoawdshIzxXt9w/en-us_image_0000002828552213.png?HW-CC-KV=V1&HW-CC-Date=20261205T130623Z&HW-CC-Expire=31536000000&HW-CC-Sign=7982BB09C9ABE520E67B1117ED6BCA5C3E4BF8ECFE0CB7F22A316F33FC64A158) 2. HTTP: [http://xx](http://xx) 3. HTTPS: [https://xx](https://xx) 4. HLS: [http://xx](http://xx) or [https://xx](https://xx) **NOTE** - To set the playback URL, you need to declare the [ohos.permission.INTERNET](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-all#ohospermissioninternet) permission. The related error code is [201 Permission Denied](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section201-permission-denied). - WebM is no longer supported since API version 11. - After the resource handle (FD) is transferred to an AVPlayer instance, do not use the resource handle to perform other read and write operations, including but not limited to transferring this handle to other AVPlayer, AVMetadataExtractor, AVImageGenerator, or AVTranscoder instance. Competition occurs when multiple AVPlayers use the same resource handle to read and write files at the same time, resulting in errors in obtaining data. **Atomic service API**: This API can be used in atomic services since API version 11. |
| fdSrc9+ | [AVFileDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#avfiledescriptor9) | No | Yes | FD of the media asset. It can be set only when the AVPlayer is in the idle state. **Use scenario**: This property is required when media assets of an application are continuously stored in a file. The video formats MP4, MPEG-TS, and MKV are supported. The audio formats M4A, AAC, MP3, OGG, WAV, FLAC, AMR, and APE are supported. **Example:** Assume that a media file that stores continuous assets consists of the following: Video 1 (address offset: 0, byte length: 100) Video 2 (address offset: 101; byte length: 50) Video 3 (address offset: 151, byte length: 150) 1. To play video 1: AVFileDescriptor { fd = resource handle; offset = 0; length = 100; } 2. To play video 2: AVFileDescriptor { fd = resource handle; offset = 101; length = 50; } 3. To play video 3: AVFileDescriptor { fd = resource handle; offset = 151; length = 150; } To play an independent media file, use **src=fd://xx**. **NOTE** WebM is no longer supported since API version 11. **Atomic service API**: This API can be used in atomic services since API version 11. |
| dataSrc10+ | [AVDataSrcDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#avdatasrcdescriptor10) | No | Yes | Descriptor of a streaming media asset. It can be set only when the AVPlayer is in the idle state. **Use scenario**: An application plays a file that has been downloaded from a remote source and saved locally. When the application has not yet downloaded the complete audio or video resources, it can start playing the data that has already been retrieved. By writing the retrieved data to a local file and simultaneously reading from that file, the application can achieve the capability of playing while caching. The video formats MP4, MPEG-TS, and MKV are supported. The audio formats M4A, AAC, MP3, OGG, WAV, FLAC, AMR, and APE are supported. **Example:** A user is obtaining an audio and video file from a remote server and wants to play the downloaded file content. To implement this scenario, do as follows: 1. Obtain the total file size, in bytes. If the total size cannot be obtained, set **fileSize** to **-1**. 2. Implement the **func** callback to fill in data. If **fileSize** is **-1**, the format of **func** is **func(buffer: ArrayBuffer, length: number)**, and the AVPlayer obtains data in sequence; otherwise, the format is **func(buffer: ArrayBuffer, length: number, pos: number)**, and the AVPlayer seeks and obtains data in the required positions. 3. Set **AVDataSrcDescriptor {fileSize = size, callback = func}**. **Notes:** If the media file to play is in MP4/M4A format, ensure that the **moov** field (specifying the media information) is before the **mdat** field (specifying the media data) or the fields before the **moov** field is less than 10 MB. Otherwise, the parsing fails and the media file cannot be played. **NOTE** WebM is no longer supported since API version 11. **Atomic service API**: This API can be used in atomic services since API version 11. |
| surfaceId9+ | string | No | Yes | Video window ID. The default value is empty, indicating that no window is set. This property can be set for the first time only when the AVPlayer is in the initialized state. It can be updated when the AVPlayer is in the prepared, playing, paused, completed, or stopped state. After the reset, the video is played in the new window. **Use scenario**: It is used to render the window for video playback (not involved in audio-only playback scenarios). **Example:** Create a surface ID using the [getXComponentSurfaceId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent#getxcomponentsurfaceid9) API. **Atomic service API**: This API can be used in atomic services since API version 11. |
| loop9+ | boolean | No | No | Whether to loop playback. **true** to loop, **false** otherwise. The default value is **false**. It is a dynamic property and can be set only when the AVPlayer is in the prepared, playing, paused, or completed state. This setting is not supported in live mode. **Atomic service API**: This API can be used in atomic services since API version 12. |
| videoScaleType9+ | [VideoScaleType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-e#videoscaletype9) | No | Yes | Video scale type. The default value is **VIDEO_SCALE_TYPE_FIT**. It is a dynamic property and can be set only when the AVPlayer is in the prepared, playing, paused, or completed state. **Atomic service API**: This API can be used in atomic services since API version 12. |
| audioInterruptMode9+ | [audio.InterruptMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#interruptmode9) | No | Yes | Audio interruption mode. The default value is **SHARE_MODE**. It is a dynamic property and can be set only when the AVPlayer is in the prepared, playing, paused, or completed state. To take effect, this property must be set before [play()](#play9) is called for the first time. **Atomic service API**: This API can be used in atomic services since API version 12. |
| audioRendererInfo10+ | [audio.AudioRendererInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-i#audiorendererinfo8) | No | Yes | Audio renderer information. If the media source contains videos, the default value of **usage** is **STREAM_USAGE_MOVIE**. Otherwise, the default value of **usage** is **STREAM_USAGE_MUSIC**. The default value of **rendererFlags** is 0. If the default value of **usage** does not meet the requirements, configure [audio.AudioRendererInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-i#audiorendererinfo8). This parameter can be set only when the AVPlayer is in the initialized state. To take effect, this property must be set before [prepare()](#prepare9) is called for the first time. **Atomic service API**: This API can be used in atomic services since API version 12. |
| audioEffectMode10+ | [audio.AudioEffectMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audioeffectmode10) | No | Yes | Sets the audio sound effect mode. This parameter is set when a specific sound effect needs to be enabled. If this parameter is not set, the default value **EFFECT_DEFAULT** (default sound effect, suitable for common playback scenarios) is used. This is a dynamic property. The **EFFECT_NONE** mode is suitable for scenarios where the original audio is required. Other sound effect modes are suitable for specific audio processing requirements and is restored to the default value **EFFECT_DEFAULT** when **usage** of **audioRendererInfo** is changed. It can be set only when the AVPlayer is in the prepared, playing, paused, or completed state. **Atomic service API**: This API can be used in atomic services since API version 12. |
| state9+ | [AVPlayerState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-t#avplayerstate9) | Yes | No | AVPlayer state. It can be used as a query parameter when the AVPlayer is in any state. **Atomic service API**: This API can be used in atomic services since API version 12. |
| currentTime9+ | number | Yes | No | Current playback position, in ms. It can be used as a query parameter when the AVPlayer is in the prepared, playing, paused, or completed state. The value **-1** indicates an invalid value. In live mode, **-1** is returned by default. **Atomic service API**: This API can be used in atomic services since API version 12. |
| duration9+ | number | Yes | No | Audio or video duration, in ms. It can be used as a query parameter when the AVPlayer is in the prepared, playing, paused, or completed state. The value **-1** indicates an invalid value. In live mode, **-1** is returned by default. **Atomic service API**: This API can be used in atomic services since API version 11. |
| width9+ | number | Yes | No | Video width, in px. It can be used as a query parameter when the AVPlayer is in the prepared, playing, paused, or completed state. The value **0** indicates an invalid value. **Atomic service API**: This API can be used in atomic services since API version 12. |
| height9+ | number | Yes | No | Video height, in px. It can be used as a query parameter when the AVPlayer is in the prepared, playing, paused, or completed state. The value **0** indicates an invalid value. **Atomic service API**: This API can be used in atomic services since API version 12. |
| playlistLoopMode | [PlaylistLoopMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-e#playlistloopmode) | No | Yes | Loop mode for playing the media list. The default value is **PLAYLIST_LOOP_MODE_ALL**, indicating that all items in the playlist are looped. **Since**: 26.0.0 **Atomic service API**: This API can be used in atomic services since API version 26.0.0. **Model restriction**: This API can be used only in the stage model. |
| privacyType | [audio.AudioPrivacyType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audioprivacytype10) | No | Yes | Audio privacy configuration. Use this parameter to set the audio privacy level. If this parameter is not set, the default value **PRIVACY_TYPE_PUBLIC** (public audio, suitable for common playback scenarios) is used. **PRIVACY_TYPE_PRIVATE** (private audio) is suitable for playing privacy-sensitive audio content. For details, see [audio.AudioPrivacyType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audioprivacytype10). **Since**: 26.0.0 **Model restriction**: This API can be used only in the stage model. |

#### on('stateChange')9+

on(type: 'stateChange', callback: OnAVPlayerStateChangeHandle): void

Subscribes to AVPlayer state changes.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is used to register a listener for AVPlayer state changes. The supported event type is **'stateChange'**. This event is triggered by both user operations and the system. |
| callback12+ | [OnAVPlayerStateChangeHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-t#onavplayerstatechangehandle12) | Yes | Callback invoked when the event is triggered. If the listener is registered multiple times, the last registration takes effect. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  // Subscribe to AVPlayer state changes.
  avPlayer.on('stateChange', async (state: string, reason: media.StateChangeReason) => {
    switch (state) {
      case 'idle':
        console.info('state idle called');
        break;
      case 'initialized':
        console.info('state initialized called');
        break;
      case 'prepared':
        console.info('state prepared called');
        break;
      case 'playing':
        console.info('state playing called');
        break;
      case 'paused':
        console.info('state paused called');
        break;
      case 'completed':
        console.info('state completed called');
        break;
      case 'stopped':
        console.info('state stopped called');
        break;
      case 'released':
        console.info('state released called');
        break;
      case 'error':
        console.info('state error called');
        break;
      default:
        console.info('unknown state :' + state);
        break;
    }
  });
}
```

#### off('stateChange')9+

off(type: 'stateChange', callback?: OnAVPlayerStateChangeHandle): void

Unsubscribes from [AVPlayerState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-t#avplayerstate9) state changes.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'stateChange'** in this case. |
| callback12+ | [OnAVPlayerStateChangeHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-t#onavplayerstatechangehandle12) | No | Callback invoked when the event is triggered. All callbacks for the **stateChange** event are unregistered. Unregistration of a single callback is not supported. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  // After unsubscription, the AVPlayer state changes will no longer be received.
  avPlayer.off('stateChange');
}
```

#### on('error')9+

on(type: 'error', callback: ErrorCallback): void

Subscribes to [AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer) errors. This event is used only for error prompt and does not require the user to stop playback control. If the [AVPlayerState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-t#avplayerstate9) is also switched to error, call [reset()](#reset9) or [release()](#release9) to exit the playback. If the playback remains in the error state after the [reset()](#reset9) method is called, you are advised to directly invoke the [release()](#release9) method to exit the playback operation.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is used to register a callback for AVPlayer error events. The supported event type is **'error'**. This event is triggered by both user operations and the system. |
| callback | [ErrorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#errorcallback) | Yes | Callback used to return the error code ID and error message. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

In API versions 9 to 13, error code 5400103 is reported when the network or server data flow is abnormal. In API version 14 and later, error codes 5411001 to 5411012 are reported for refined management.

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | The parameter check failed. |
| 801 | Capability not supported. |
| 5400101 | No memory. |
| 5400102 | Operation not allowed. |
| 5400103 | I/O error. Applicable versions: 9-13 |
| 5400104 | Time out. |
| 5400105 | Service died. |
| 5400106 | Unsupported format. |
| 5410002 | Seek continuous unsupported. Applicable versions: 18+ |
| 5411001 | IO can not find host. Applicable versions: 14+ |
| 5411002 | IO connection timeout. Applicable versions: 14+ |
| 5411003 | IO network abnormal. Applicable versions: 14+ |
| 5411004 | IO network unavailable. Applicable versions: 14+ |
| 5411005 | IO no permission. Applicable versions: 14+ |
| 5411006 | IO request denied. Applicable versions: 14+ |
| 5411007 | IO resource not found. Applicable versions: 14+ |
| 5411008 | IO SSL client cert needed. Applicable versions: 14+ |
| 5411009 | IO SSL connect fail. Applicable versions: 14+ |
| 5411010 | IO SSL server cert untrusted. Applicable versions: 14+ |
| 5411011 | IO unsupported request. Applicable versions: 14+ |
| 5411012 | Http cleartext traffic is not permitted. Applicable versions: 23+ |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';
async function test(){
  let avPlayer = await media.createAVPlayer();
  // Subscribe to AVPlayer errors. This event is used only for error prompt and does not require the user to stop playback control.
  avPlayer.on('error', (error: BusinessError) => {
    console.info('error happened,and error message is :' + error.message);
    console.info('error happened,and error code is :' + error.code);
  });
}
```

#### off('error')9+

off(type: 'error', callback?: ErrorCallback): void

Unsubscribes from AVPlayer errors.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'error'** in this case. |
| callback12+ | [ErrorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#errorcallback) | No | Callback used to return the error code ID and error message. If this parameter is specified, only the specified callback is unregistered. Otherwise, all callbacks associated with the **error** event will be unregistered. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function test(){
  let avPlayer = await media.createAVPlayer();
  // After unsubscription, the AVPlayer error events will not be listened for.
  avPlayer.off('error');
}
```

#### setMediaSource12+

setMediaSource(src:MediaSource, strategy?: PlaybackStrategy): Promise<void>

Sets a source of streaming media that can be pre-downloaded. Pre-downloading refers to the process of downloading some media data before playback, which reduces the waiting time at the beginning of playback and improves user experience. This method is used to download the streaming media data corresponding to the URL and temporarily store the data in the memory. This API can be called only when the AVPlayer is in the idle state. This API uses a promise to return the result.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| src | [MediaSource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-mediasource) | Yes | Media source of the streaming media to pre-download. |
| strategy | [PlaybackStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#playbackstrategy12) | No | Playback strategy for the streaming media to pre-download. If this parameter is not passed, the player does not apply any specific playback strategy. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3. Parameter verification failed. |
| 5400102 | Operation not allowed. Return by promise. |

**Example**

```
async function test(){
  let player = await media.createAVPlayer();
  let headers: Record<string, string> = {"User-Agent" : "User-Agent-Value"};
  let mediaSource : media.MediaSource = media.createMediaSourceWithUrl("http://xxx",  headers);
  let playStrategy : media.PlaybackStrategy = {
    preferredWidth: 1,
    preferredHeight: 2,
    preferredBufferDuration: 3,
    preferredHdr: false,
    preferredBufferDurationForPlaying: 1,
    thresholdForAutoQuickPlay: 5
  };
  player.setMediaSource(mediaSource, playStrategy);
}
```

#### getTrackSelectionFilter

getTrackSelectionFilter(): Promise<TrackSelectionFilter>

Obtains the track selection filter configured for the player. This API uses a promise to return the result.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Return value**

| Type | Description |
| --- | --- |
| Promise<[TrackSelectionFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#trackselectionfilter)> | Promise used to return the track selection filter configured for the player. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function test() {
  let player = await media.createAVPlayer();
  player.getTrackSelectionFilter().then((selectionFilter: media.TrackSelectionFilter) => {
    console.info(`Succeeded in getting TrackSelectionFilter: ${selectionFilter}`);
  }).catch((err: BusinessError) => {
    console.error('Failed to getTrackSelectionFilter, error message is:' + err.message);
  });
}
```

#### setTrackSelectionFilter

setTrackSelectionFilter(filter : TrackSelectionFilter): Promise<void>

Sets a track selection filter for the player. The player will use this filter to select available tracks for playback. This API uses a promise to return the result.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| filter | [TrackSelectionFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#trackselectionfilter) | Yes | Track selection filter configuration object, which is used to set the conditions for selecting video or audio tracks, such as the bit rate range, resolution range, and frame rate range. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function test() {
  let player = await media.createAVPlayer();
  let selectionFilter: media.TrackSelectionFilter = {
    maxVideoBitrate: 80000,
    minVideoBitrate: 0,
    maxVideoFrameRate: 60,
    minVideoFrameRate: 0,
    maxVideoResolution: { width: 1080, height: 720 },
    minVideoResolution: { width: 0, height: 0 },
    preferredVideoMimeTypes: [media.CodecMimeType.VIDEO_AVC],
    maxAudioBitrate: 8000,
    minAudioBitrate: 0,
    maxAudioChannels: 3,
    preferredAudioMimeTypes: [media.CodecMimeType.AUDIO_AAC, media.CodecMimeType.AUDIO_MP3],
    preferredAudioLanguages: [],
    preferredSubtitleLanguages: []
  };
  player.setTrackSelectionFilter(selectionFilter).then(() => {
    console.info('Succeeded in setting TrackSelectionFilter');
  }).catch((err: BusinessError) => {
    console.error('Failed to setTrackSelectionFilter, error message is:' + err.message);
  });
}
```

#### addPlaybackMediaSource

addPlaybackMediaSource(src: MediaSource, id?: string): Promise<string>

Adds a new media source to the playlist of the player. This API uses a promise to return the result.

**Since**: 26.0.0

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| src | [MediaSource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-mediasource) | Yes | Media source object to be added to the playlist. |
| id | string | No | Unique ID of an existing media source in the playlist. The new media source will be inserted before the specified media source. If this parameter is not set, the new media source will be added to the end of the list by default. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<string> | Promise used to return the ID of the media asset. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. Return by promise. |
| 5400108 | The media source ID does not exist in the playlist. Returned by promise. |

**Example**

```
async function test() {
  let player = await media.createAVPlayer();
  let headers: Record<string, string> = {"User-Agent" : "MyApp/1.0"};
  let mediaSource1: media.MediaSource = media.createMediaSourceWithUrl("http://example.com/video1.mp4", headers);
  let source1 = await player.addPlaybackMediaSource(mediaSource1);
  let mediaSource2: media.MediaSource = media.createMediaSourceWithUrl("http://example.com/video2.mp4", headers);
  let source2 = await player.addPlaybackMediaSource(mediaSource2, source1);
}
```

#### removePlaybackMediaSource

removePlaybackMediaSource(id: string): Promise<void>

Removes a specified media source from the playlist of the player. This API uses a promise to return the result.

- If the ID does not exist in the current playlist, an error code is returned.

**Since**: 26.0.0

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| id | string | Yes | Unique ID of the media source to be removed. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. Return by promise. |
| 5400108 | The media source ID does not exist in the playlist. Returned via promise. |

**Example**

```
async function test() {
  let player = await media.createAVPlayer();
  let headers: Record<string, string> = {"User-Agent" : "MyApp/1.0"};
  let mediaSource1: media.MediaSource = media.createMediaSourceWithUrl("http://example.com/video1.mp4", headers);
  let sourceId = await player.addPlaybackMediaSource(mediaSource1);
  await player.removePlaybackMediaSource(sourceId);
}
```

#### clearPlaybackList

clearPlaybackList(): Promise<void>

Clears all items in the playlist. The media source that is being played will be stopped immediately. This API uses a promise to return the result.

**Since**: 26.0.0

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | operation not allowed . Returned via promise. |

**Example**

```
async function test() {
  let player = await media.createAVPlayer();
  let headers: Record<string, string> = {"User-Agent" : "MyApp/1.0"};
  let mediaSource1: media.MediaSource = media.createMediaSourceWithUrl("http://example.com/video1.mp4", headers);
  let sourceId1 = await player.addPlaybackMediaSource(mediaSource1);
  let mediaSource2: media.MediaSource = media.createMediaSourceWithUrl("http://example.com/video2.mp4", headers);
  let sourceId2 = await player.addPlaybackMediaSource(mediaSource2, sourceId1);
  await player.clearPlaybackList();
}
```

#### getCurrentMediaSource

getCurrentMediaSource(): MediaSource | undefined;

Obtains the media source object that is being played. This API can be called only when the AVPlayer is in the prepared, playing, paused, or completed state.

**Since**: 26.0.0

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Return value**

| Type | Description |
| --- | --- |
| MediaSource \| undefined | If the operation is successful, the current media source is returned. Otherwise, **undefined** is returned. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. Return by promise. |

**Example**

```
async function test() {
  let player = await media.createAVPlayer();
  let headers: Record<string, string> = {"User-Agent" : "MyApp/1.0"};
  let mediaSource: media.MediaSource = media.createMediaSourceWithUrl("http://example.com/video1.mp4", headers);
  await player.addPlaybackMediaSource(mediaSource);
  let currentMediaSource: media.MediaSource | undefined = player.getCurrentMediaSource();
}
```

#### getMediaSources

getMediaSources(): Array<MediaSource | undefined>

Obtains the array of all media sources in the current playlist. This API can be called when the AVPlayer is in the idle, prepared, playing, paused, completed, or stopped state.

**Since**: 26.0.0

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Return value**

| Type | Description |
| --- | --- |
| Array<[MediaSource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-mediasource) \| undefined> | Array of media sources in the playlist. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. Return by promise. |

**Example**

```
async function test() {
  let player = await media.createAVPlayer();
  let headers: Record<string, string> = {"User-Agent" : "MyApp/1.0"};
  let mediaSource1: media.MediaSource = media.createMediaSourceWithUrl("http://example.com/video1.mp4", headers);
  let sourceId1 = await player.addPlaybackMediaSource(mediaSource1);
  let mediaSource2: media.MediaSource = media.createMediaSourceWithUrl("http://example.com/video2.mp4", headers);
  let sourceId2 = await player.addPlaybackMediaSource(mediaSource2);
  let sources: Array<media.MediaSource | undefined> = player.getMediaSources();
}
```

#### advanceToNextMediaSource

advanceToNextMediaSource(): Promise<void>

Stops playing the current media source and starts playing the next media source in the media source list. This API uses a promise to return the result.

**Since**: 26.0.0

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. Return by promise. |
| 5400108 | The previous media source does not exist in the playlist. Returned via promise. |

**Example**

```
async function test() {
  let player = await media.createAVPlayer();

  let headers: Record<string, string> = {"User-Agent" : "MyApp/1.0"};
  let mediaSource1: media.MediaSource = media.createMediaSourceWithUrl("http://example.com/video1.mp4", headers);
  await player.addPlaybackMediaSource(mediaSource1);
  let mediaSource2: media.MediaSource = media.createMediaSourceWithUrl("http://example.com/video2.mp4", headers);
  await player.addPlaybackMediaSource(mediaSource2);

  await player.prepare();
  await player.play();
  await player.advanceToNextMediaSource();
}
```

#### advanceToPrevMediaSource

advanceToPrevMediaSource(): Promise<void>

Stops playing the current media source and starts playing the previous media source in the media source list. This API uses a promise to return the result.

**Since**: 26.0.0

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. Return by promise. |
| 5400108 | The next media source does not exist in the playlist. Returned via promise. |

**Example**

```
async function test() {
  let player = await media.createAVPlayer();

  let headers: Record<string, string> = {"User-Agent" : "MyApp/1.0"};
  let mediaSource1: media.MediaSource = media.createMediaSourceWithUrl("http://example.com/video1.mp4", headers);
  await player.addPlaybackMediaSource(mediaSource1);
  let mediaSource2: media.MediaSource = media.createMediaSourceWithUrl("http://example.com/video2.mp4", headers);
  await player.addPlaybackMediaSource(mediaSource2);
  let mediaSource3: media.MediaSource = media.createMediaSourceWithUrl("http://example.com/video3.mp4", headers);
  await player.addPlaybackMediaSource(mediaSource3);

  await player.prepare();
  await player.play();
  await player.advanceToNextMediaSource();
  await player.advanceToPrevMediaSource();
}
```

#### advanceToMediaSource

advanceToMediaSource(id: string): Promise<void>

Stops playing the current media source and starts playing the specified media source in the playlist. This API uses a promise to return the result.

**Since**: 26.0.0

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| id | string | Yes | Unique ID of the media source for seek playback. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. Return by promise. |
| 5400108 | The mediasource does not exist in the playlist. Returned via promise. |

**Example**

```
async function test() {
  let player = await media.createAVPlayer();
  let headers: Record<string, string> = {"User-Agent" : "MyApp/1.0"};

  let mediaSource1: media.MediaSource = media.createMediaSourceWithUrl("http://example.com/video1.mp4", headers);
  let sourceId1 = await player.addPlaybackMediaSource(mediaSource1);
  let mediaSource2: media.MediaSource = media.createMediaSourceWithUrl("http://example.com/video2.mp4", headers);
  let sourceId2 = await player.addPlaybackMediaSource(mediaSource2);
  let mediaSource3: media.MediaSource = media.createMediaSourceWithUrl("http://example.com/video3.mp4", headers);
  let sourceId3 = await player.addPlaybackMediaSource(mediaSource3);
  await player.prepare();
  await player.play();
  await player.advanceToMediaSource(sourceId3);
}
```

#### setPlaybackStrategy12+

setPlaybackStrategy(strategy: PlaybackStrategy): Promise<void>

Sets a playback strategy. This API can be called only when the AVPlayer is in the initialized state. This API uses a promise to return the result.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| strategy | [PlaybackStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#playbackstrategy12) | Yes | Playback strategy configuration object, which is used to set player parameters, such as **preferredWidth**, **preferredHeight**, **preferredBufferDuration**, **preferredHdr**, and **mutedMediaType**, to optimize playback experience. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Incorrect parameter types. 2. Parameter verification failed. |
| 5400102 | Operation not allowed. Return by promise. |

**Example**

```
import { common } from '@kit.AbilityKit';

let player = await media.createAVPlayer();
let context = this.getUIContext().getHostContext() as common.UIAbilityContext;
let fileDescriptor = await context.resourceManager.getRawFd('xxx.mp4');
player.fdSrc = fileDescriptor
let playStrategy : media.PlaybackStrategy = {
  preferredWidth: 1,
  preferredHeight: 2,
  preferredBufferDuration: 3,
  preferredHdr: false,
  mutedMediaType: media.MediaType.MEDIA_TYPE_AUD,
  preferredBufferDurationForPlaying: 1,
  thresholdForAutoQuickPlay: 5
};
player.setPlaybackStrategy(playStrategy);
```

#### setPlaybackRange18+

setPlaybackRange(startTimeMs: number, endTimeMs: number, mode?: SeekMode) : Promise<void>

Sets the playback range and seeks to the start position of the range based on the specified [SeekMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-e#seekmode8). After the setting, only the content in the specified range of the audio or video file is played. This API uses a promise to return the result. It can be used in the initialized, prepared, paused, stopped, or completed state.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| startTimeMs | number | Yes | Start position of the interval, in milliseconds. The value must be an integer in the range of [0, **duration**). The value **-1** indicates that the playback starts from position 0. If the value is less than -1, an error is reported. |
| endTimeMs | number | Yes | End position of the interval, in milliseconds. The value must be an integer in the range of (**startTimeMs**, **duration**]. The value **-1** indicates that the asset is played until its end is reached. |
| mode | [SeekMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-e#seekmode8) | No | Seek mode, which can be **SeekMode.SEEK_PREV_SYNC** or **SeekMode.SEEK_CLOSEST**. The default value is **SeekMode.SEEK_PREV_SYNC**. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. Return by promise. |
| 5400102 | Operation not allowed. Return by promise. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function  test(){
  let avPlayer = await media.createAVPlayer();
  avPlayer.setPlaybackRange(0, 6000, media.SeekMode.SEEK_CLOSEST).then(() => {
    console.info('Succeeded setPlaybackRange');
  }).catch((err: BusinessError) => {
    console.error('Failed to setPlaybackRange' + err.message);
  });
}
```

#### prepare9+

prepare(callback: AsyncCallback<void>): void

Prepares for audio and video playback. This API can be called only when the AVPlayer is in the initialized state. The state changes can be detected by subscribing to the [stateChange](#onstatechange9) event. This API uses an asynchronous callback to return the result.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. Return by callback. |
| 5400106 | Unsupported format. Return by callback. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function  test(){
  let avPlayer = await media.createAVPlayer();
  // Here is only an example. In real development, you must wait for the stateChange event to successfully trigger and reach the initialized state before proceeding.
  avPlayer.prepare((err: BusinessError) => {
    if (err) {
      console.error(`Failed to prepare.Code:${err.code},message:${err.message}`);
    } else {
      console.info('Succeeded in preparing');
    }
  });
}
```

#### prepare9+

prepare(): Promise<void>

Prepares for audio and video playback. This API can be called only when the AVPlayer is in the initialized state. The state changes can be detected by subscribing to the [stateChange](#onstatechange9) event. This API uses a promise to return the result.

If your application frequently switches between short videos, you can create multiple AVPlayer objects to prepare the next video in advance, thereby improving the switching performance. For details, see [Smooth Switchover Between Online Short Videos](https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-smooth-switching).

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. Return by promise. |
| 5400106 | Unsupported format. Return by promise. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function  test(){
  let avPlayer = await media.createAVPlayer();
  // Here is only an example. In real development, you must wait for the stateChange event to successfully trigger and reach the initialized state before proceeding.
  avPlayer.prepare().then(() => {
    console.info('Succeeded in preparing');
  }, (err: BusinessError) => {
    console.error(`Failed to prepare.Code:${err.code},message:${err.message}`);
  });
}
```

#### setMediaMuted12+

setMediaMuted(mediaType: MediaType, muted: boolean ): Promise<void>

Mutes or unmutes the audio. Since API version 20, this API also supports whether to display the video image. This API uses a promise to return the result.

This API can be called only when the AVPlayer is in the prepared, playing, paused, or completed state.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| mediaType | [MediaType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-e#mediatype8) | Yes | Media type, which determines the control scope of muting or image display. For API version 12 to 19, only **MEDIA_TYPE_AUD** is supported, which affects audio muting. Since API version 20, **MEDIA_TYPE_VID** is supported, which affects video feed display. |
| muted | boolean | Yes | For API version 12 to 19, only audio playback strategies are supported. This parameter specifies whether to mute or unmute the audio. **true** to mute, **false** otherwise. Since API version 20, video playback strategies are also supported. This parameter specifies whether to disable or enable the video image. **true** to disable, false otherwise. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. Return by promise. |
| 5400102 | Operation not allowed. Return by promise. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function  test(){
  let avPlayer = await media.createAVPlayer();
  // Here is only an example. In real development, you must wait for the stateChange event to successfully trigger and reach the initialized state before proceeding.
  avPlayer.prepare().then(() => {
    console.info('Succeeded in preparing');
    avPlayer.setMediaMuted(media.MediaType.MEDIA_TYPE_AUD, true);
  }, (err: BusinessError) => {
    console.error(`Failed to prepare.Code:${err.code},message:${err.message}`);
  });
}
```

#### play9+

play(callback: AsyncCallback<void>): void

Starts to play an audio and video asset. This API can be called only when the AVPlayer is in the prepared, paused, or completed state. This API uses an asynchronous callback to return the result.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. Return by callback. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function  test(){
  let avPlayer = await media.createAVPlayer();
  // Here is only an example. In real development, you must wait for the stateChange event to successfully trigger and reach the prepared, paused, or completed state before proceeding.
  avPlayer.play((err: BusinessError) => {
    if (err) {
      console.error(`Failed to play.Code:${err.code},message:${err.message}`);
    } else {
      console.info('Succeeded in playing');
    }
  });
}
```

#### play9+

play(): Promise<void>

Starts to play an audio and video asset. This API can be called only when the AVPlayer is in the prepared, paused, or completed state. This API uses a promise to return the result.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. Return by promise. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function  test(){
  let avPlayer = await media.createAVPlayer();
  // Here is only an example. In real development, you must wait for the stateChange event to successfully trigger and reach the prepared, paused, or completed state before proceeding.
  avPlayer.play().then(() => {
    console.info('Succeeded in playing');
  }, (err: BusinessError) => {
    console.error(`Failed to play.Code:${err.code},message:${err.message}`);
  });
}
```

#### pause9+

pause(callback: AsyncCallback<void>): void

Pauses audio and video playback. This API can be called only when the AVPlayer is in the playing state. This API uses an asynchronous callback to return the result.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. Return by callback. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function  test(){
  let avPlayer = await media.createAVPlayer();
  // Here is only an example. In real development, you must wait for the stateChange event to successfully trigger and reach the playing state before proceeding.
  avPlayer.pause((err: BusinessError) => {
    if (err) {
      console.error(`Failed to pause.Code:${err.code},message:${err.message}`);
    } else {
      console.info('Succeeded in pausing');
    }
  });
}
```

#### pause9+

pause(): Promise<void>

Pauses audio and video playback. This API can be called only when the AVPlayer is in the playing state. This API uses a promise to return the result.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. Return by promise. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function  test(){
  let avPlayer = await media.createAVPlayer();
  // Here is only an example. In real development, you must wait for the stateChange event to successfully trigger and reach the playing state before proceeding.
  avPlayer.pause().then(() => {
    console.info('Succeeded in pausing');
  }, (err: BusinessError) => {
    console.error(`Failed to pause.Code:${err.code},message:${err.message}`);
  });
}
```

#### stop9+

stop(callback: AsyncCallback<void>): void

Stops audio and video playback. This API can be called only when the AVPlayer is in the prepared, playing, paused, or completed state. This API uses an asynchronous callback to return the result.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. Return by callback. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function  test(){
  let avPlayer = await media.createAVPlayer();
  // Here is only an example. In real development, you must wait for the stateChange event to successfully trigger and reach the prepared, playing, paused, or completed state before proceeding.
  avPlayer.stop((err: BusinessError) => {
    if (err) {
      console.error(`Failed to stop.Code:${err.code},message:${err.message}`);
    } else {
      console.info('Succeeded in stopping');
    }
  });
}
```

#### stop9+

stop(): Promise<void>

Stops audio and video playback. This API can be called only when the AVPlayer is in the prepared, playing, paused, or completed state. This API uses a promise to return the result.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. Return by promise. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function  test(){
  let avPlayer = await media.createAVPlayer();
  // Here is only an example. In real development, you must wait for the stateChange event to successfully trigger and reach the prepared, playing, paused, or completed state before proceeding.
  avPlayer.stop().then(() => {
    console.info('Succeeded in stopping');
  }, (err: BusinessError) => {
    console.error(`Failed to stop.Code:${err.code},message:${err.message}`);
  });
}
```

#### reset9+

reset(callback: AsyncCallback<void>): void

Resets playback. This API resets the AVPlayer to the idle state and clears the configured media resources. This API can be called only when the AVPlayer is in the initialized, prepared, playing, paused, completed, stopped, or error state. This API uses an asynchronous callback to return the result.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. Return by callback. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function  test(){
  let avPlayer = await media.createAVPlayer();
  // Here is only an example. In real development, you must wait for the stateChange event to successfully trigger and reach the initialized, prepared, playing, paused, completed, stopped, or error state before proceeding.
  avPlayer.reset((err: BusinessError) => {
    if (err) {
      console.error(`Failed to reset.Code:${err.code},message:${err.message}`);
    } else {
      console.info('Succeeded in resetting');
    }
  });
}
```

#### reset9+

reset(): Promise<void>

Resets playback. This API resets the AVPlayer to the idle state and clears the configured media resources. This API can be called only when the AVPlayer is in the initialized, prepared, playing, paused, completed, stopped, or error state. This API uses a promise to return the result.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. Return by promise. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function  test(){
  let avPlayer = await media.createAVPlayer();
  // Here is only an example. In real development, you must wait for the stateChange event to successfully trigger and reach the initialized, prepared, playing, paused, completed, stopped, or error state before proceeding.
  avPlayer.reset().then(() => {
    console.info('Succeeded in resetting');
  }, (err: BusinessError) => {
    console.error(`Failed to reset.Code:${err.code},message:${err.message}`);
  });
}
```

#### release9+

release(callback: AsyncCallback<void>): void

Releases the playback resources. This API can be called when the AVPlayer is in any state except released. Apps should reasonably use AVPlayer objects in accordance with actual service requirements, create them on demand, and release them in a timely manner. This avoids excessive memory consumption caused by holding too many AVPlayer instances, which may result in the system terminating the app. This API uses an asynchronous callback to return the result.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. Return by callback. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function  test(){
  let avPlayer = await media.createAVPlayer();
  // Here is only an example. In real development, you must wait for the stateChange event to successfully trigger and reach a state other than released before proceeding.
  avPlayer.release((err: BusinessError) => {
    if (err) {
      console.error(`Failed to release.Code:${err.code},message:${err.message}`);
    } else {
      console.info('Succeeded in releasing');
    }
  });
}
```

#### release9+

release(): Promise<void>

Releases the playback resources. This API can be called when the AVPlayer is in any state except released. Apps should reasonably use AVPlayer objects in accordance with actual service requirements, create them on demand, and release them in a timely manner. This avoids excessive memory consumption caused by holding too many AVPlayer instances, which may result in the system terminating the app. This API uses a promise to return the result.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. Return by promise. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function  test(){
  let avPlayer = await media.createAVPlayer();
  // Here is only an example. In real development, you must wait for the stateChange event to successfully trigger and reach a state other than released before proceeding.
  avPlayer.release().then(() => {
    console.info('Succeeded in releasing');
  }, (err: BusinessError) => {
    console.error(`Failed to release.Code:${err.code},message:${err.message}`);
  });
}
```

#### getTrackDescription9+

getTrackDescription(callback: AsyncCallback<Array<MediaDescription>>): void

Obtains the audio and video track information. This API can be called only when the AVPlayer is in the prepared, playing, or paused state. To obtain information about all audio and video tracks, this API must be called after the data loading callback is triggered. This API uses an asynchronous callback to return the result.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<Array<[MediaDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#mediadescription8)>> | Yes | Callback used to return the result. If the operation is successful, **err** is **undefined** and **data** is the MediaDescription array obtained; otherwise, **err** is an error object. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. Return by callback. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function  test(){
  let avPlayer = await media.createAVPlayer();
  // Here is only an example. In real development, you must wait for the stateChange event to successfully trigger and reach the prepared, playing, or paused state before proceeding.
  avPlayer.getTrackDescription((error: BusinessError, arrList: Array<media.MediaDescription>) => {
    if (error) {
      console.error(`Failed to do getTrackDescription, error:${error}`);
    } else {
      console.info('Succeeded in doing getTrackDescription');
    }
  });
}
```

#### getTrackDescription9+

getTrackDescription(): Promise<Array<MediaDescription>>

Obtains the audio and video track information. This API can be called only when the AVPlayer is in the prepared, playing, or paused state. This API uses a promise to return the result.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Return value**

| Type | Description |
| --- | --- |
| Promise<Array<[MediaDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#mediadescription8)>> | Promise used to return the MediaDescription array that holds the audio and video track information. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. Return by promise. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function  test(){
  let avPlayer = await media.createAVPlayer();
  // Here is only an example. In real development, you must wait for the stateChange event to successfully trigger and reach the prepared, playing, or paused state before proceeding.
  avPlayer.getTrackDescription().then((arrList: Array<media.MediaDescription>) => {
    console.info('Succeeded in getting TrackDescription');
  }).catch((error: BusinessError) => {
    console.error(`Failed to get TrackDescription.Code:${error.code},message:${error.message}`);
  });
}
```

#### getSelectedTracks12+

getSelectedTracks(): Promise<Array<number>>

Obtains the indexes of the selected audio or video tracks. This API can be called only when the AVPlayer is in the prepared, playing, or paused state. This API uses a promise to return the result.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Return value**

| Type | Description |
| --- | --- |
| Promise<Array<number>> | Promise used to return the index array. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function  test(){
  let avPlayer = await media.createAVPlayer();
  // Here is only an example. In real development, you must wait for the stateChange event to successfully trigger and reach the prepared, playing, or paused state before proceeding.
  avPlayer.getSelectedTracks().then((arrList: Array<number>) => {
    console.info('Succeeded in getting SelectedTracks');
  }).catch((error: BusinessError) => {
    console.error(`Failed to get SelectedTracks.Code:${error.code},message:${error.message}`);
  });
}
```

#### getPlaybackInfo12+

getPlaybackInfo(): Promise<PlaybackInfo>

Obtains the playback information. This API can be called only when the AVPlayer is in the prepared, playing, or paused state. This API uses a promise to return the result.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Return value**

| Type | Description |
| --- | --- |
| Promise<[PlaybackInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#playbackinfo12)> | Promise If the operation is successful, **resolve** returns a **PlaybackInfo** object, including playback information such as the playback state and buffering state. If the operation fails, **reject** returns an error message. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

let avPlayer: media.AVPlayer | undefined;
let playbackInfo: media.PlaybackInfo | undefined;
media.createAVPlayer(async (err: BusinessError, player: media.AVPlayer) => {
  if (player) {
    avPlayer = player;
    console.info(`Succeeded in creating AVPlayer`);
    if (avPlayer) {
      try {
        playbackInfo = await avPlayer.getPlaybackInfo();
        console.info(`AVPlayer getPlaybackInfo = ${JSON.stringify(playbackInfo)}`); // Print PlaybackInfo.
      } catch (error) {
        console.error(`error = ${error}`);
      }
    }
  } else {
    console.error(`Failed to create AVPlayer, error message:${err.message}`);
  }
});
```

#### getPlaybackPosition18+

getPlaybackPosition(): number

Obtains the current playback position. This API can be called only when the AVPlayer is in the prepared, playing, paused, or completed state.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Return value**

| Type | Description |
| --- | --- |
| number | Current playback time, in milliseconds. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function  test(){
  let avPlayer = await media.createAVPlayer();
  // Here is only an example. In real development, you must wait for the stateChange event to successfully trigger and reach the initialized state before proceeding.
  avPlayer.prepare().then(() => {
    console.info('Succeeded in preparing');
    let playbackPosition: number = avPlayer.getPlaybackPosition();
    console.info(`AVPlayer getPlaybackPosition== ${playbackPosition}`);
  }, (err: BusinessError) => {
    console.error(`Failed to prepare.Code:${err.code},message:${err.message}`);
  });
}
```

#### getCurrentPresentationTimestamp23+

getCurrentPresentationTimestamp() : number

Obtains the current playback time. This API can be called only when the AVPlayer is in the **playing**, **paused**, or **completed** state.

**Atomic service API**: This API can be used in atomic services since API version 23.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Return value**

| Type | Description |
| --- | --- |
| number | Current playback time, in microseconds. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function  test(){
  let avPlayer = await media.createAVPlayer();
  // Here is only an example. In real development, you must wait for the stateChange event to successfully trigger and reach the initialized state before proceeding.
  avPlayer.play().then(() => {
    console.info('Succeeded in playing');
    let currentPresentation: number = avPlayer.getCurrentPresentationTimestamp();
    console.info(`AVPlayer getCurrentPresentationTimestamp== ${currentPresentation}`);
  }, (err: BusinessError) => {
    console.error(`Failed to play.Code:${err.code},message:${err.message}`);
  });
}
```

#### selectTrack12+

selectTrack(index: number, mode?: SwitchMode): Promise<void>

When AVPlayer is used to play multi-audio and multi-video track resources, users can switch to a specified track in a specified mode to continue playback. This API uses a promise to return the result.

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| index | number | Yes | Index of the multi-audio or multi-video track. The value must be an integer. Value range: The value can be obtained from the key corresponding to MD_KEY_TRACK_INDEX in the audio and video track information returned by the [getTrackDescription](#gettrackdescription9-1) API. For details about the object type and value range of each key, see the description of the key in [MediaDescriptionKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-e#mediadescriptionkey8). |
| mode | [SwitchMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-e#switchmode12) | No | Mode of switching tracks. Value range: This mode is applicable only to video track switching. The default value is **SMOOTH**, indicating that the switching is performed at the end of a segment to ensure video playback continuity. **This parameter is valid only for switching between video tracks in DASH/HLS streaming.** HLS streaming is supported from API version 26.0.0. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. Return by promise. |
| 5400102 | Operation not allowed. Return by promise. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function  test(){
  let avPlayer: media.AVPlayer = await media.createAVPlayer();
  let audioTrackIndex: Object = 0;
  avPlayer.getTrackDescription((error: BusinessError, arrList: Array<media.MediaDescription>) => {
    if (arrList != null) {
      // Traverse the track description list and extract the index of the non-first track for audio track selection.
      for (let i = 0; i < arrList.length; i++) {
        if (i != 0) {
          // Obtain the audio track list.
          audioTrackIndex = arrList[i][media.MediaDescriptionKey.MD_KEY_TRACK_INDEX];
        }
      }
    } else {
      console.error(`Failed to get TrackDescription.Code:${error.code},message:${error.message}`);
    }
  });

  // Select an audio track.
  avPlayer.selectTrack(parseInt(audioTrackIndex.toString()));
}
```

#### deselectTrack12+

deselectTrack(index: number): Promise<void>

Deselects the specified track when the AVPlayer plays multimedia resources with multiple audio or video tracks. This API uses a promise to return the result.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| index | number | Yes | Track index, which is obtained from [MediaDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#mediadescription8) by calling [getTrackDescription](#gettrackdescription9-1). |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. Return by promise. |
| 5400102 | Operation not allowed. Return by promise. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

let avPlayer: media.AVPlayer = await media.createAVPlayer();
let audioTrackIndex: Object = 0;
avPlayer.getTrackDescription((error: BusinessError, arrList: Array<media.MediaDescription>) => {
  if (arrList != null) {
    for (let i = 0; i < arrList.length; i++) {
      if (i != 0) {
        // Obtain the audio track list.
        audioTrackIndex = arrList[i][media.MediaDescriptionKey.MD_KEY_TRACK_INDEX];
      }
    }
  } else {
    console.error(`Failed to get TrackDescription.Code:${error.code},message:${error.message}`);
  }
});

// Select an audio track.
avPlayer.selectTrack(parseInt(audioTrackIndex.toString()));
// Deselect the audio track and restore to the default audio track.
avPlayer.deselectTrack(parseInt(audioTrackIndex.toString()));
```

#### setDecryptionConfig11+

setDecryptionConfig(mediaKeySession: drm.MediaKeySession, secureVideoPath: boolean): void

Sets the decryption configuration. When receiving an [on('mediaKeySystemInfoUpdate')](#onmediakeysysteminfoupdate11) event, create the **MediaKeySystem** and **MediaKeySession** objects based on **MediaKeySystemInfo** in the reported event, and call **setDecryptionConfig** to set the decryption configuration. Otherwise, the playback fails.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| mediaKeySession | [drm.MediaKeySession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-mediakeysession) | Yes | Decryption session object, which is used to play DRM-encrypted content. |
| secureVideoPath | boolean | Yes | Whether a secure video channel is used. The value **true** indicates that a secure video channel is used (for playing protected DRM content), and the value **false** indicates that a non-secure video channel is used (for playing common content). Generally, this parameter needs to be set to **true** when DRM-encrypted HD video content is played. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3. Parameter verification failed. |

**Example**

For details about the DRM module, see [@ohos.multimedia.drm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm).

```
import { drm } from '@kit.DrmKit';

async function  test(){
  let avPlayer = await media.createAVPlayer();
  // Create a media key system.
  let keySystem:drm.MediaKeySystem = drm.createMediaKeySystem('com.wiseplay.drm');
  // Create a media key session.
  let keySession:drm.MediaKeySession = keySystem.createMediaKeySession(drm.ContentProtectionLevel.CONTENT_PROTECTION_LEVEL_SW_CRYPTO);
  // Generate a media key request and set the response to the media key request.
  // Flag indicating whether a secure video channel is used.
  let secureVideoPath:boolean = false;
  // Set the decryption configuration.
  avPlayer.setDecryptionConfig(keySession, secureVideoPath);
}
```

#### getMediaKeySystemInfos11+

getMediaKeySystemInfos(): Array<drm.MediaKeySystemInfo>

Obtains the media key system information of the media asset that is being played. This API can be called only after the [on('mediaKeySystemInfoUpdate')](#onmediakeysysteminfoupdate11) event is successfully triggered.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Return value**

| Type | Description |
| --- | --- |
| Array<[drm.MediaKeySystemInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-i#mediakeysysteminfo)> | Array of MediaKeySystemInfo objects, each of which contains the **uuid** and **pssh** properties. If the return value is undefined, the mediaKeySystemInfoUpdate event is not triggered. |

**Example**

```
import { drm } from '@kit.DrmKit';

async function  test(){
  let avPlayer = await media.createAVPlayer();
  // Here is only an example. In real development, you must wait for the mediaKeySystemInfoUpdate event to successfully trigger before proceeding.
  const infos = avPlayer.getMediaKeySystemInfos();
  console.info('GetMediaKeySystemInfos count: ' + infos.length);
  for (let i = 0; i < infos.length; i++) {
    console.info('GetMediaKeySystemInfos uuid: ' + infos[i]["uuid"]);
    console.info('GetMediaKeySystemInfos pssh: ' + infos[i]["pssh"]);
  }
}
```

#### seek9+

seek(timeMs: number, mode?:SeekMode): void

Seeks to the specified playback position. This API can be called only when the AVPlayer is in the prepared, playing, paused, or completed state. You can check whether the seek operation takes effect by subscribing to the [on('seekDone')](#onseekdone9) event.

Starting from API version 26.0.0, the seek function is supported in live streaming scenarios.

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| timeMs | number | Yes | Position to seek to, in ms. The value range is [0, [duration](#properties)]. When the seek mode is [SEEK_CONTINUOUS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-e#seekmode8), you can set this parameter to **-1** to end the **SEEK_CONTINUOUS** mode. The value must be an integer. |
| mode | [SeekMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-e#seekmode8) | No | Seek mode based on the video I frame. The default value is **SEEK_PREV_SYNC**. **Set this parameter only for video playback.** |

**Example**

```
async function  test(){
  let avPlayer = await media.createAVPlayer();
  let seekTime: number = 1000;
  // Here is only an example. In real development, you must wait for the stateChange event to successfully trigger and reach the prepared, playing, paused, or completed state before proceeding.
  avPlayer.seek(seekTime, media.SeekMode.SEEK_PREV_SYNC);
}
```

```
async function  test(){
  // Use SEEK_CONTINUOUS with the onChange callback of the Slider. When slideMode is Moving, it triggers continuous seeking during the drag.
  let avPlayer = await media.createAVPlayer();
  let slideMovingTime: number = 2000;
  // Here is only an example. In real development, you must wait for the stateChange event to successfully trigger and reach the prepared, playing, paused, or completed state before proceeding.
  avPlayer.seek(slideMovingTime, media.SeekMode.SEEK_CONTINUOUS);

  // To end the seek when slideMode is End, call seek(-1, media.SeekMode.SEEK_CONTINUOUS).
  avPlayer.seek(-1, media.SeekMode.SEEK_CONTINUOUS);
}
```

#### isSeekContinuousSupported18+

isSeekContinuousSupported() : boolean

Checks whether the media source supports [seek](#seek9) in SEEK_CONTINUOUS mode (specified by [SeekMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-e#seekmode8)). The actual value is returned when this API is called in the prepared, playing, paused, or completed state. The value **false** is returned if it is called in other states. For devices that do not support the seek operation in SEEK_CONTINUOUS mode, **false** is returned.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Return value**

| Type | Description |
| --- | --- |
| boolean | Check result for the support of the seek operation in **SEEK_CONTINUOUS** mode. **true** to support, **false** otherwise. |

**Example**

```
async function  test(){
  let avPlayer = await media.createAVPlayer();
  // Here is only an example. In real development, you must wait for the stateChange event to successfully trigger and reach the prepared, playing, paused, or completed state before proceeding.
  let isSupported = avPlayer.isSeekContinuousSupported();
}
```

#### on('seekDone')9+

on(type: 'seekDone', callback: Callback<number>): void

Subscribes to the event to check whether the seek operation takes effect.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Atomic service API**: This API can be used in atomic services since API version 11.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'seekDone'** in this case. This event is triggered each time **seek()** is called, except in SEEK_CONTINUOUS mode. |
| callback | Callback<number> | Yes | Callback invoked when the event is triggered. It reports the time position requested by the user. For video playback, [SeekMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-e#seekmode8) may cause the actual position to be different from that requested by the user. The exact position can be obtained from the **currentTime** property. The time in this callback only means that the requested seek operation is complete. |

**Example**

```
async function  test(){
  let avPlayer = await media.createAVPlayer();
  // After subscription, the callback for the seek operation taking effect is received.
  avPlayer.on('seekDone', (seekDoneTime:number) => {
    console.info('seekDone called,and seek time is:' + seekDoneTime);
  });
}
```

#### off('seekDone')9+

off(type: 'seekDone', callback?: Callback<number>): void

Unsubscribes from the event that checks whether the seek operation takes effect.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'seekDone'** in this case. |
| callback12+ | Callback<number> | No | Callback invoked when the event is triggered. It reports the time position requested by the user. For video playback, [SeekMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-e#seekmode8) may cause the actual position to be different from that requested by the user. The exact position can be obtained from the **currentTime** property. The time in this callback only means that the requested seek operation is complete. If this parameter is specified, only the specified callback is unregistered. Otherwise, all callbacks associated with the **seekDone** event will be unregistered. |

**Example**

```
async function  test(){
  let avPlayer = await media.createAVPlayer();
  // After unsubscription, the callback for the seek operation taking effect is no longer received
  avPlayer.off('seekDone');
}
```

#### setSpeed9+

setSpeed(speed: PlaybackSpeed): void

Sets the playback speed. This API can be called only when the AVPlayer is in the prepared, playing, paused, or completed state. You can check whether the speed setting takes effect by subscribing to the [on('speedDone')](#onspeeddone9) event.

Fixed playback speeds are used for **setSpeed**, which are suitable for standard playback speed settings. Any playback speed within a larger range can be used for **setPlaybackRate**, making it suitable for custom speed settings. Both methods provide the same functionality. You are advised to choose one based on the API version and precision requirements: Use **setSpeed** for API versions 9 to 19. Use **setPlaybackRate** for API version 20 or later when precise playback speed control is required.

This method is not supported in live streaming scenarios.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| speed | [PlaybackSpeed](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-e#playbackspeed8) | Yes | Playback speed. After this parameter is set, the player will play the video at the specified speed. For example, **SPEED_FORWARD_2_00_X** indicates that the video is played at 2x speed. |

**Example**

```
async function  test(){
  let avPlayer = await media.createAVPlayer();
  // Here is only an example. In real development, you must wait for the stateChange event to successfully trigger and reach the prepared, playing, paused, or completed state before proceeding.
  avPlayer.setSpeed(media.PlaybackSpeed.SPEED_FORWARD_2_00_X);
}
```

#### on('speedDone')9+

on(type: 'speedDone', callback: Callback<number>): void

Subscribes to the event to check whether the playback speed is successfully set.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'speedDone'** in this case. This event is triggered each time **setSpeed()** is called. |
| callback | Callback<number> | Yes | Callback used to return the result. When the call of **setSpeed** is successful, the effective speed mode is reported. For details, see [PlaybackSpeed](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-e#playbackspeed8). |

**Example**

```
async function  test(){
  let avPlayer = await media.createAVPlayer();
  // After subscription, the callback for the setSpeed operation taking effect is received.
  avPlayer.on('speedDone', (speed:number) => {
    console.info('speedDone called,and speed value is:' + speed);
  });
}
```

#### off('speedDone')9+

off(type: 'speedDone', callback?: Callback<number>): void

Unsubscribes from the event that checks whether the playback speed is successfully set.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'speedDone'** in this case. |
| callback12+ | Callback<number> | No | Callback used to return the result. When the call of **setSpeed** is successful, the effective speed mode is reported. For details, see [PlaybackSpeed](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-e#playbackspeed8). If this parameter is specified, only the specified callback is unregistered. Otherwise, all callbacks associated with the **speedDone** event will be unregistered. |

**Example**

```
async function  test(){
  let avPlayer = await media.createAVPlayer();
  // After unsubscription, the callback for the **setSpeed** operation taking effect is no longer received.
  avPlayer.off('speedDone');
}
```

#### setPlaybackRate20+

setPlaybackRate(rate: number): void

Sets the playback rate. This API can be called only when the AVPlayer is in the prepared, playing, paused, or completed state. The value range is [0.125, 8.0] for API version 26.0.0 and later, and [0.125, 4.0] for versions earlier than API version 26.0.0. You can check whether the setting takes effect through the [playbackRateDone](#onplaybackratedone20) event.

This API is not supported in live mode.

**Atomic service API**: This API can be used in atomic services since API version 20.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| rate | number | Yes | Playback rate to set (x). The value range is [0.125, 4.0] for API versions earlier than 26.0.0 and [0.125, 8.0] for API version 26.0.0 or later. The default value is 1.0x (normal speed). |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400108 | The parameter check failed, parameter value out of range. |
| 5400102 | Operation not allowed, if invalid state or live stream. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  // Here is only an example. In real development, you must wait for the stateChange event to successfully trigger and reach the prepared, playing, paused, or completed state before proceeding.
  avPlayer.setPlaybackRate(2.0);
}
```

#### getPlaybackRate23+

getPlaybackRate(): Promise<number>

Obtains the playback speed of an AVPlayer. This API uses a promise to return the result.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Return value**

| Type | Description |
| --- | --- |
| Promise<number> | Promise object, which returns the playback speed. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  avPlayer.getPlaybackRate().then((rate: number) => {
    console.info('Succeeded getPlaybackRate' + rate);
  });
}
```

#### on('playbackRateDone')20+

on(type: 'playbackRateDone', callback: OnPlaybackRateDone): void

Subscribes to the event indicating that the playback rate set by calling [setPlaybackRate](#setplaybackrate20) is applied.

**Atomic service API**: This API can be used in atomic services since API version 20.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'playbackRateDone'** in this case. This event is triggered each time **setPlaybackRate** is called. |
| callback | [OnPlaybackRateDone](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-t#onplaybackratedone20) | Yes | Callback invoked when the event is triggered. It reports the new playback rate. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  // After subscription, the callback for the setPlaybackRate operation taking effect is received.
  avPlayer.on('playbackRateDone', (rate:number) => {
    console.info('playbackRateDone called,and rate value is:' + rate);
  });
}
```

#### off('playbackRateDone')20+

off(type: 'playbackRateDone', callback?: OnPlaybackRateDone): void

Unsubscribes from the event indicating that the playback rate set by calling [setPlaybackRate](#setplaybackrate20) is applied.

**Atomic service API**: This API can be used in atomic services since API version 20.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'playbackRateDone'** in this case. |
| callback | [OnPlaybackRateDone](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-t#onplaybackratedone20) | No | Callback invoked when the event is triggered. It reports the new playback rate. If this parameter is specified, only the specified callback is unregistered. Otherwise, all callbacks associated with the **playbackRateDone** event will be unregistered. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  // After unsubscription, the callback for the setPlaybackRate operation taking effect is no longer received.
  avPlayer.off('playbackRateDone');
}
```

#### getLoadedTimeRanges

getLoadedTimeRanges(): Promise<Array<Range>>

Obtains the list of loaded time ranges. This API uses a promise to return the result.

- For local media resources, the time range is from 0 to the entire media duration.
- For network media resources, the list of locally loaded time ranges is returned.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Return value**

| Type | Description |
| --- | --- |
| Promise<Array<[Range](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#range11)>> | Promise used to return the list of loaded time ranges on the player. The time range is represented by the **[start, end]** position on the playback timeline, in milliseconds. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function test(){
  let avPlayer = await media.createAVPlayer();
  avPlayer.getLoadedTimeRanges().then((range: Array<media.Range>) => {
    console.info(`Succeeded in calling getLoadedTimeRanges: ${range}`);
  }).catch((err: BusinessError) => {
    console.error(`Failed to getLoadedTimeRanges.Code:${err.code},message:${err.message}`);
  });
}
```

#### getSeekableTimeRanges

getSeekableTimeRanges(): Promise<Array<Range>>

Obtains the list of seekable time ranges. This API uses a promise to return the result.

- For local media resources and media resources that support segment-based requests, the time range is from 0 to the entire media duration.
- For media resources that support only chunk-based transmission, there is no seekable time range.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Return value**

| Type | Description |
| --- | --- |
| Promise<Array<[Range](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#range11)>> | Promise used to return the list of seekable time ranges on the player. The time range is represented by the **[start, end]** position on the playback timeline, in milliseconds. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function test(){
  let avPlayer = await media.createAVPlayer();
  avPlayer.getSeekableTimeRanges().then((range: Array<media.Range>) => {
    console.info(`Succeeded in calling getSeekableTimeRanges: ${range}`);
  }).catch((err: BusinessError) => {
    console.error(`Failed to getSeekableTimeRanges.Code:${err.code},message:${err.message}`);
  });
}
```

#### seekToDefaultPosition

seekToDefaultPosition(): void

Seeks to the default access point of the playback source. For live streams, the latest recommended access point is used. For on-demand videos, the start position of the video is used (equivalent to **seek(0)**).

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. Return by callback. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function test(){
  let avPlayer = await media.createAVPlayer();
  try {
    avPlayer.seekToDefaultPosition()
    console.info('Succeeded in calling seekToDefaultPosition.');
  } catch (err) {
    console.error(`Failed to seekToDefaultPosition.Code:${err.code},message:${err.message}`);
  }
}
```

#### setBitrate9+

setBitrate(bitrate: number): void

Sets the bitrate for the streaming media. This API is valid only for HLS/DASH streams. By default, the AVPlayer selects a proper bitrate based on the network connection speed. This API can be called only when the AVPlayer is in the prepared, playing, paused, or completed state. You can check whether the setting takes effect by subscribing to the [bitrateDone](#onbitratedone9) event.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| bitrate | number | Yes | Bitrate to set, in bit/s. You can obtain the available bitrates of the current HLS/DASH stream by subscribing to the [availableBitrates](#onavailablebitrates9) event. If the bitrate to set is not in the list of the available bitrates, the AVPlayer selects from the list the bitrate that is closest to the bitrate to set. If the length of the available bitrate list obtained through the event is 0, no bitrate can be set and the **bitrateDone** callback will not be triggered. |

**Example**

```
async function  test(){
  let avPlayer = await media.createAVPlayer();
  let bitrate: number = 96000;
  // Here is only an example. In real development, you must wait for the stateChange event to successfully trigger and reach the prepared, playing, paused, or completed state before proceeding.
  avPlayer.setBitrate(bitrate);
}
```

#### on('bitrateDone')9+

on(type: 'bitrateDone', callback: Callback<number>): void

Subscribes to the event to check whether the bitrate is successfully set.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'bitrateDone'** in this case. This event is triggered each time **setBitrate()** is called. |
| callback | Callback<number> | Yes | Callback invoked when the event is triggered. It reports the effective bitrate. |

**Example**

```
async function  test(){
  let avPlayer = await media.createAVPlayer();
  // After subscription, the callback for the setBitrate operation taking effect is received.
  avPlayer.on('bitrateDone', (bitrate:number) => {
    console.info('bitrateDone called,and bitrate value is:' + bitrate);
  });
}
```

#### off('bitrateDone')9+

off(type: 'bitrateDone', callback?: Callback<number>): void

Unsubscribes from the event that checks whether the bitrate is successfully set.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'bitrateDone'** in this case. |
| callback12+ | Callback<number> | No | Callback invoked when the event is triggered. It reports the effective bitrate. If this parameter is specified, only the specified callback is unregistered. Otherwise, all callbacks associated with the **bitrateDone** event will be unregistered. |

**Example**

```
async function  test(){
  let avPlayer = await media.createAVPlayer();
  // After unsubscription, the callback for the **setBitrate** operation taking effect is no longer received.
  avPlayer.off('bitrateDone');
}
```

#### on('availableBitrates')9+

on(type: 'availableBitrates', callback: Callback<Array<number>>): void

Subscribes to available bitrates of HLS/DASH streams. This event is reported only after the AVPlayer switches to the prepared state.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'availableBitrates'** in this case. This event is triggered once after the AVPlayer switches to the prepared state. |
| callback | Callback<Array<number>> | Yes | Callback invoked when the event is triggered. It returns an array that holds the available bitrates. If the array length is 0, no bitrate can be set. |

**Example**

```
async function  test(){
  let avPlayer = await media.createAVPlayer();
  // After subscription, when the playback state changes to prepared, the callback for the available bitrate list of HLS/DASH protocol network streams is received.
  avPlayer.on('availableBitrates', (bitrates: Array<number>) => {
    console.info('availableBitrates called,and availableBitrates length is:' + bitrates.length);
  });
}
```

#### off('availableBitrates')9+

off(type: 'availableBitrates', callback?: Callback<Array<number>>): void

Unsubscribes from available bitrates of HLS/DASH streams. This event is reported after [prepare](#prepare9) is called.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'availableBitrates'** in this case. |
| callback12+ | Callback<Array<number>> | No | Callback invoked when the event is triggered. It returns an array that holds the available bitrates. If the array length is 0, no bitrate can be set. If this parameter is specified, only the specified callback is unregistered. Otherwise, all callbacks associated with the **availableBitrates** event will be unregistered. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  // After unsubscription, the callback for the available bitrate list of HLS/DASH protocol network streams will not be received.
  avPlayer.off('availableBitrates');
}
```

#### on('mediaKeySystemInfoUpdate')11+

on(type: 'mediaKeySystemInfoUpdate', callback: Callback<Array<drm.MediaKeySystemInfo>>): void

Subscribes to media key system information changes.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'mediaKeySystemInfoUpdate'** in this case. This event is triggered when the copyright protection information of the media asset being played changes. |
| callback | Callback<Array<drm.[MediaKeySystemInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-i#mediakeysysteminfo)>> | Yes | Callback invoked when the event is triggered. It reports a **MediaKeySystemInfo** array. |

**Example**

```
import { drm } from '@kit.DrmKit';

async function test(){
  let avPlayer = await media.createAVPlayer();
  // After subscription, the callback for the mediaKeySystemInfoUpdate event is received.
  avPlayer.on('mediaKeySystemInfoUpdate', (mediaKeySystemInfo: Array<drm.MediaKeySystemInfo>) => {
    for (let i = 0; i < mediaKeySystemInfo.length; i++) {
      console.info('mediaKeySystemInfoUpdate happened uuid: ' + mediaKeySystemInfo[i]["uuid"]);
      console.info('mediaKeySystemInfoUpdate happened pssh: ' + mediaKeySystemInfo[i]["pssh"]);
    }
  });
}
```

#### off('mediaKeySystemInfoUpdate')11+

off(type: 'mediaKeySystemInfoUpdate', callback?: Callback<Array<drm.MediaKeySystemInfo>>): void;

Unsubscribes from media key system information changes.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'mediaKeySystemInfoUpdate'** in this case. |
| callback | Callback<Array<drm.[MediaKeySystemInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-i#mediakeysysteminfo)>> | No | Callback invoked when the event is triggered. It reports a **MediaKeySystemInfo** array. If this parameter is specified, only the specified callback is unregistered. Otherwise, all callbacks associated with the **mediaKeySystemInfoUpdate** event will be unregistered. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  // After unsubscription, the callback for the mediaKeySystemInfoUpdate event is no longer received.
  avPlayer.off('mediaKeySystemInfoUpdate');
}
```

#### setLoudnessGain21+

setLoudnessGain(loudnessGain: number): Promise<void>

Sets the loudness gain of the AVPlayer. Loudness refers to the subjective perception of audio intensity. The loudness gain changes the perceived volume by adjusting the intensity of audio signals, which is different from the relative volume adjustment of **setVolume**. After this API is called, the loudness gain takes effect immediately. This API uses a promise to return the result.

- This API can be called when the AVPlayer is in the prepared, playing, paused, completed, or stopped state.
- Before calling this API, ensure that the audio rendering information has been set in AVPlayer.audioRendererInfo and the usage parameter in audioRendererInfo has been set to STREAM_USAGE_MUSIC, STREAM_USAGE_MOVIE, or STREAM_USAGE_AUDIOBOOK.
- Loudness settings are not supported for high-definition channels.
- The latency mode of the audio stream must be normal latency.
- The error information of this API is returned through the on('error') callback.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| loudnessGain | number | Yes | Loudness gain, in the range [-90.0, 24.0], in dB. The default value is 0.0 dB. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example**

```
import { audio } from '@kit.AudioKit';

async function test(){
  let avPlayer = await media.createAVPlayer();

  let loudnessGain: number = 1.0;
  avPlayer.audioRendererInfo = {
    usage: audio.StreamUsage.STREAM_USAGE_MOVIE,
    rendererFlags: 0
  }
  avPlayer.setLoudnessGain(loudnessGain);
}
```

#### setVolume9+

setVolume(volume: number): void

Sets the playback volume of the current video/audio. This API can be called only when the AVPlayer is in the prepared, playing, paused, or completed state. You can check whether the volume setting takes effect by subscribing to the [on('volumeChange')](#onvolumechange9) event. This API does not take effect on other system volumes. To adjust other volumes (such as the system volume and app volume), see [Volume Management](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/volume-management).

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| volume | number | Yes | Relative volume. The value ranges from 0.00 to 1.00. The value **1.00** indicates the maximum volume (100%). |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  let volume: number = 1.0;
  avPlayer.setVolume(volume);
}
```

#### on('volumeChange')9+

on(type: 'volumeChange', callback: Callback<number>): void

Subscribes to the event to check whether the volume is successfully set.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'volumeChange'** in this case. This event is triggered each time **setVolume()** is called. |
| callback | Callback<number> | Yes | Callback invoked when the event is triggered. It reports the effective volume. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  // After subscription, the callback for the setVolume operation taking effect is received.
  avPlayer.on('volumeChange', (vol: number) => {
    console.info('volumeChange called,and new volume is :' + vol);
  });
}
```

#### off('volumeChange')9+

off(type: 'volumeChange', callback?: Callback<number>): void

Unsubscribes from the event that checks whether the volume is successfully set.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'volumeChange'** in this case. |
| callback12+ | Callback<number> | No | Callback invoked when the event is triggered. It reports the effective volume. If this parameter is specified, only the specified callback is unregistered. Otherwise, all callbacks associated with the **volumeChange** event will be unregistered. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  // After unsubscription, the callback for the setVolume operation taking effect is no longer received.
  avPlayer.off('volumeChange');
}
```

#### on('endOfStream')9+

on(type: 'endOfStream', callback: Callback<void>): void

Subscribes to the event that indicates the end of the stream being played. If **[loop](#properties) = true** is set, the AVPlayer seeks to the beginning of the stream and plays the stream again. If **loop** is not set, the completed state is reported through the [stateChange](#onstatechange9) event.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'endOfStream'** in this case. This event is triggered when the AVPlayer finishes playing the media asset. |
| callback | Callback<void> | Yes | Callback invoked when the event is triggered. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  // After subscription, the callback for the endOfStream event is received.
  avPlayer.on('endOfStream', () => {
    console.info('endOfStream called');
  });
}
```

#### off('endOfStream')9+

off(type: 'endOfStream', callback?: Callback<void>): void

Unsubscribes from the event that indicates the end of the stream being played.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'endOfStream'** in this case. |
| callback12+ | Callback<void> | No | Callback invoked when the event is triggered. If this parameter is specified, only the specified callback is unregistered. Otherwise, all callbacks associated with the **endOfStream** event will be unregistered. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  // After unsubscription, the callback for the endOfStream event is no longer received.
  avPlayer.off('endOfStream');
}
```

#### on('timeUpdate')9+

on(type: 'timeUpdate', callback: Callback<number>): void

Subscribes to playback position changes. It is used to refresh the current position of the progress bar. By default, this event is reported every 100 ms. However, it is reported immediately upon a successful seek operation.

- The 'timeUpdate' event is not supported in live streaming scenarios.
- When a seek operation is performed, the progress bar can be updated based on the 'timeUpdate' event only after the seek operation is complete ('seekdone' received).
- In the pause state, the player reports the timeUpdate event when the buffering ends.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'timeUpdate'** in this case. |
| callback | Callback<number> | Yes | return the current time. |

**Example 1**:

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  // After subscription, the callback for the current playback time event is received.
  avPlayer.on('timeUpdate', (time:number) => {
    console.info('timeUpdate called,and new time is :' + time);
  });
}
```

**Example 2**:

```
async function test() {
  let avPlayer = await media.createAVPlayer();

  let isSeeking = false;    // Specify whether a seek operation is in progress.
  let seekTargetTime = 0;   // Record the target time (in milliseconds).

  // 1. Listen for seekDone to confirm that the seek operation is complete.
  avPlayer.on('seekDone', (seekDoneTime: number) => {
    console.info('seekDone called, and seek time is: ' + seekDoneTime);
    isSeeking = false;
    seekTargetTime = seekDoneTime; // (Optional) Record the final positioning time.
  });

  // 2. Listen for timeUpdate. The progress bar is updated only after seekDone is received.
  avPlayer.on('timeUpdate', (time: number) => {
    // Key logic: The progress bar can be updated only after the seekDone event is received.
    if (isSeeking) {
      console.info('seek in progress, ignore timeUpdate');
      return; // Ignore the timeUpdate event during seek.
    }

    // Update the playback progress (valid only after seekDone is received).
    console.info('timeUpdate: ' + time + ' ms');
    // Update the progress bar.
  });

  // 3. Simulate a seek operation.
  let seekTime: number = 1000;
  // Here is only an example. In real development, you must wait for the stateChange event to successfully trigger and reach the prepared, playing, paused, or completed state before proceeding.
  avPlayer.seek(seekTime, media.SeekMode.SEEK_PREV_SYNC); // Unit: milliseconds.
  isSeeking = true; // Mark that a seek operation is in progress.
}
```

#### off('timeUpdate')9+

off(type: 'timeUpdate', callback?: Callback<number>): void

Unsubscribes from playback position changes.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'timeUpdate'** in this case. |
| callback12+ | Callback<number> | No | Callback used to return the current time. If this parameter is specified, only the specified callback is unregistered. Otherwise, all callbacks associated with the **timeUpdate** event will be unregistered. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  // After unsubscription, the callback for the current playback time event is no longer received.
  avPlayer.off('timeUpdate');
}
```

#### on('durationUpdate')9+

on(type: 'durationUpdate', callback: Callback<number>): void

Subscribes to media asset duration changes. It is used to refresh the length of the progress bar. By default, this event is reported once in the prepared state. However, it can be repeatedly reported for special streams that trigger duration changes.

The **durationUpdate** event is not supported in live streaming scenarios.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'durationUpdate'** in this case. |
| callback | Callback<number> | Yes | Callback used to return the resource duration. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  // After subscription, the callback for the media asset duration change event is received.
  avPlayer.on('durationUpdate', (duration: number) => {
    console.info('durationUpdate called,new duration is :' + duration);
  });
}
```

#### off('durationUpdate')9+

off(type: 'durationUpdate', callback?: Callback<number>): void

Unsubscribes from media asset duration changes.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'durationUpdate'** in this case. |
| callback12+ | Callback<number> | No | Callback used to return the resource duration. If this parameter is specified, only the specified callback is unregistered. Otherwise, all callbacks associated with the **durationUpdate** event will be unregistered. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  // After unsubscription, the callback for the media asset duration change event is no longer received.
  avPlayer.off('durationUpdate');
}
```

#### on('bufferingUpdate')9+

on(type: 'bufferingUpdate', callback: OnBufferingUpdateHandler): void

Subscribes to audio and video buffer changes. This subscription is supported only in network playback scenarios.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'bufferingUpdate'** in this case. |
| callback | [OnBufferingUpdateHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-t#onbufferingupdatehandler12) | Yes | Callback invoked when the event is triggered. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  // After subscription, the callback for the audio and video buffer change event is received.
  avPlayer.on('bufferingUpdate', (infoType: media.BufferingInfoType, value: number) => {
    console.info('bufferingUpdate called,and infoType value is:' + infoType + ', value is :' + value);
  });
}
```

#### off('bufferingUpdate')9+

off(type: 'bufferingUpdate', callback?: OnBufferingUpdateHandler): void

Unsubscribes from audio and video buffer changes.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'bufferingUpdate'** in this case. |
| callback | [OnBufferingUpdateHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-t#onbufferingupdatehandler12) | No | Callback invoked when the event is triggered. If this parameter is specified, only the specified callback is unregistered. Otherwise, all callbacks associated with the **bufferingUpdate** event will be unregistered. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  // After unsubscription, the callback for the media asset duration change event is no longer received.
  avPlayer.off('bufferingUpdate');
}
```

#### on('startRenderFrame')9+

on(type: 'startRenderFrame', callback: Callback<void>): void

Subscribes to the event that indicates rendering starts for the first frame. This subscription is supported only in video playback scenarios. This event only means that the playback service sends the first frame to the display module. The actual rendering effect depends on the rendering performance of the display service.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'startRenderFrame'** in this case. |
| callback | Callback<void> | Yes | Callback invoked when the event is triggered. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  // After subscription, the callback for the event that rendering starts for the first frame is received.
  avPlayer.on('startRenderFrame', () => {
    console.info('startRenderFrame called');
  });
}
```

#### off('startRenderFrame')9+

off(type: 'startRenderFrame', callback?: Callback<void>): void

Unsubscribes from the event that indicates rendering starts for the first frame.

**Atomic service API**: This API can be used in atomic services since API version 19.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'startRenderFrame'** in this case. |
| callback12+ | Callback<void> | No | Callback invoked when the event is triggered. If this parameter is specified, only the specified callback is unregistered. Otherwise, all callbacks associated with the **startRenderFrame** event will be unregistered. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  // After unsubscription, the callback for the event that rendering starts for the first frame is no longer received.
  avPlayer.off('startRenderFrame');
}
```

#### on('videoSizeChange')9+

on(type: 'videoSizeChange', callback: OnVideoSizeChangeHandler): void

Subscribes to video size (width and height) changes. This subscription is supported only in video playback scenarios. By default, this event is reported only once in the prepared state. However, it is also reported upon resolution changes in the case of HLS streams.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'videoSizeChange'** in this case. |
| callback | [OnVideoSizeChangeHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-t#onvideosizechangehandler12) | Yes | Callback invoked when the event is triggered. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  // Subscribe to video size (width and height) changes. This subscription is supported only in video playback scenarios. By default, this event is reported only once in the prepared state.
  avPlayer.on('videoSizeChange', (width: number, height: number) => {
    console.info('videoSizeChange called,and width is:' + width + ', height is :' + height);
  });
}
```

#### off('videoSizeChange')9+

off(type: 'videoSizeChange', callback?: OnVideoSizeChangeHandler): void

Unsubscribes from video size changes.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'videoSizeChange'** in this case. |
| callback12+ | [OnVideoSizeChangeHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-t#onvideosizechangehandler12) | No | Callback invoked when the event is triggered. If this parameter is specified, only the specified callback is unregistered. Otherwise, all callbacks associated with the **videoSizeChange** event will be unregistered. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  // After the unsubscription, the video size changes will no longer be listened for.
  avPlayer.off('videoSizeChange');
}
```

#### on('audioInterrupt')9+

on(type: 'audioInterrupt', callback: Callback<audio.InterruptEvent>): void

Subscribes to the audio interruption event. When multiple audio and video assets are played at the same time, this event is triggered based on the audio interruption mode [audio.InterruptMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#interruptmode9). The application needs to perform corresponding processing based on different audio interruption events. For details, see [Handling Audio Interruption Events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-playback-concurrency).

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'audioInterrupt'** in this case. |
| callback | Callback<[audio.InterruptEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-i#interruptevent9)> | Yes | Callback invoked when the event is triggered. |

**Example**

```
import { audio } from '@kit.AudioKit';

async function test(){
  let avPlayer = await media.createAVPlayer();
  // Subscribe to the audio interruption event. When multiple audio and video assets are played at the same time, this event is triggered based on audio.InterruptMode.
  avPlayer.on('audioInterrupt', (info: audio.InterruptEvent) => {
    console.info('audioInterrupt called,and InterruptEvent info is:' + info);
  });
}
```

#### off('audioInterrupt')9+

off(type: 'audioInterrupt', callback?: Callback<audio.InterruptEvent>): void

Unsubscribes from the audio interruption event.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'audioInterrupt'** in this case. |
| callback12+ | Callback<[audio.InterruptEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-i#interruptevent9)> | No | Callback invoked when the event is triggered. If this parameter is specified, only the specified callback is unregistered. Otherwise, all callbacks associated with the **audioInterrupt** event will be unregistered. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  // After unsubscription, the callback for the audio focus change event is no longer received.
  avPlayer.off('audioInterrupt');
}
```

#### on('audioOutputDeviceChangeWithInfo')11+

on(type: 'audioOutputDeviceChangeWithInfo', callback: Callback<audio.AudioStreamDeviceChangeInfo>): void

Subscribes to audio output device changes, carrying the change reason. This API uses an asynchronous callback to return the result.

When subscribing to this event, you are advised to implement the player behavior when the device is connected or disconnected by referring to [Handling Output Device Changes Gracefully](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-output-device-change).

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'audioOutputDeviceChangeWithInfo'** in this case. |
| callback | Callback<[audio.AudioStreamDeviceChangeInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-i#audiostreamdevicechangeinfo11)> | Yes | Callback used to return the output device descriptor of the current audio stream and the change reason. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3. Parameter verification failed. |

**Example**

```
import { audio } from '@kit.AudioKit';

async function test(){
  let avPlayer = await media.createAVPlayer();
  // Subscribe to audio stream output device changes and reasons.
  avPlayer.on('audioOutputDeviceChangeWithInfo', (data: audio.AudioStreamDeviceChangeInfo) => {
    console.info(`${JSON.stringify(data)}`);
  });
}
```

#### off('audioOutputDeviceChangeWithInfo')11+

off(type: 'audioOutputDeviceChangeWithInfo', callback?: Callback<audio.AudioStreamDeviceChangeInfo>): void

Unsubscribes from audio output device changes, carrying the change reason. This API uses an asynchronous callback to return the result.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'audioOutputDeviceChangeWithInfo'** in this case. |
| callback | Callback<[audio.AudioStreamDeviceChangeInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-i#audiostreamdevicechangeinfo11)> | No | Callback used to return the output device descriptor of the current audio stream and the change reason. If this parameter is specified, only the specified callback is unregistered. Otherwise, all callbacks associated with the **audioOutputDeviceChangeWithInfo** event will be unregistered. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3. Parameter verification failed. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  // After unsubscription, the callback for the audio stream output device change event is no longer received.
  avPlayer.off('audioOutputDeviceChangeWithInfo');
}
```

#### addSubtitleFromFd12+

addSubtitleFromFd(fd: number, offset?: number, length?: number): Promise<void>

Adds an external subtitle to a video based on the FD. Currently, the external subtitle must be set after **fdSrc** of the video resource is set in an AVPlayer instance. This API uses a promise to return the result.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fd | number | Yes | Resource handle, which is obtained by calling [resourceManager.getRawFd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resource-manager#getrawfd9). |
| offset | number | No | Resource offset. The value range is [0, +∞). The value needs to be entered based on the preset resource information. An invalid value causes a failure to parse subtitle resources. The default value is **0**. The unit is bytes. |
| length | number | No | Resource length. The value range is [0, +∞). If this parameter is not passed, the remaining bytes from the offset in the file are used by default. If this parameter is passed, the default value is **0**, which needs to be entered based on the preset asset information. An invalid value will cause a failure to parse subtitle assets. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. Return by promise. |
| 5400102 | Operation not allowed. Return by promise. |

**Example**

```
import { common } from '@kit.AbilityKit'

let avPlayer = await media.createAVPlayer();
let context = this.getUIContext().getHostContext() as common.UIAbilityContext;
let fileDescriptor = await context.resourceManager.getRawFd('xxx.srt');

avPlayer.addSubtitleFromFd(fileDescriptor.fd, fileDescriptor.offset, fileDescriptor.length);
```

#### addSubtitleFromUrl12+

addSubtitleFromUrl(url: string): Promise<void>

Adds an external subtitle to a video based on the URL. Currently, the external subtitle must be set after **fdSrc** of the video resource is set in an AVPlayer instance. This API uses a promise to return the result.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| url | string | Yes | Address of the external subtitle file. HTTP/HTTPS URLs and local file paths are supported. Currently, common subtitle file formats such as SRT and VTT are supported. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. Return by promise. |
| 5400102 | Operation not allowed. Return by promise. |

**Example**

```
async function test(){
  let fdUrl:string = 'https://abc.bcd.example/cde/index.srt'; // Example only. Replace with the actual resource URL.
  let avPlayer: media.AVPlayer = await media.createAVPlayer();
  avPlayer.addSubtitleFromUrl(fdUrl);
}
```

#### on('subtitleUpdate')12+

on(type: 'subtitleUpdate', callback: Callback<SubtitleInfo>): void

Subscribes to subtitle update events. When external subtitles exist, the system notifies the application through the subscribed-to callback. An application can subscribe to only one subtitle update event. When the application initiates multiple subscriptions to this event, the last subscription is applied.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is used to register a callback for external subtitle update events. The supported event type is **'subtitleUpdate'**. |
| callback | Callback<[SubtitleInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#subtitleinfo12)> | Yes | Callback invoked when the subtitle is updated. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  // Subscribe to subtitle update events. When subtitles exist, this event is triggered.
  avPlayer.on('subtitleUpdate', async (info: media.SubtitleInfo) => {
    if (info) {
      let text = (!info.text) ? '' : info.text
      let startTime = (!info.startTime) ? 0 : info.startTime
      let duration = (!info.duration) ? 0 : info.duration
      console.info('subtitleUpdate info: text=' + text + ' startTime=' + startTime +' duration=' + duration);
    } else {
      console.info('subtitleUpdate info is null');
    }
  });
}
```

#### off('subtitleUpdate')12+

off(type: 'subtitleUpdate', callback?: Callback<SubtitleInfo>): void

Unsubscribes from subtitle update events.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'subtitleUpdate'** in this case. The event is triggered when the external subtitle is updated. |
| callback | Callback<[SubtitleInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#subtitleinfo12)> | No | Callback that has been registered to listen for subtitle update events. If this parameter is specified, only the specified callback is unregistered. Otherwise, all callbacks associated with the **subtitleUpdate** event will be unregistered. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  // After unsubscription, the callback for the subtitle update event is no longer received.
  avPlayer.off('subtitleUpdate');
}
```

#### on('trackChange')12+

on(type: 'trackChange', callback: OnTrackChangeHandler): void

Subscribes to track change events. When the track changes, the system notifies the application through the subscribed-to callback. An application can subscribe to only one track change event. When the application initiates multiple subscriptions to this event, the last subscription is applied.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is used to register a callback for track change events. The supported event type is **'trackChange'**. |
| callback | [OnTrackChangeHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-t#ontrackchangehandler12) | Yes | Callback invoked when the event is triggered. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  // Subscribe to track change events. When the track changes, the event callback is triggered.
  avPlayer.on('trackChange', (index: number, isSelect: boolean) => {
    console.info('trackChange info: index=' + index + ' isSelect=' + isSelect);
  });
}
```

#### off('trackChange')12+

off(type: 'trackChange', callback?: OnTrackChangeHandler): void

Unsubscribes from track change events.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'trackChange'** in this case. The event is triggered when the track changes. |
| callback | [OnTrackChangeHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-t#ontrackchangehandler12) | No | Callback that has been registered to listen for track changes. If this parameter is specified, only the specified callback is unregistered. Otherwise, all callbacks associated with the **trackChange** event will be unregistered. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  // After unsubscription, the callback for the track change event is no longer received.
  avPlayer.off('trackChange');
}
```

#### on('trackInfoUpdate')12+

on(type: 'trackInfoUpdate', callback: Callback<Array<MediaDescription>>): void

Subscribes to track information update events. When the track information is updated, the system notifies the application through the subscribed-to callback. An application can subscribe to only one track change event. When the application initiates multiple subscriptions to this event, the last subscription is applied.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is used to register a callback for track information update events. The supported event type is **'trackInfoUpdate'**. |
| callback | Callback<Array<[MediaDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#mediadescription8)>> | Yes | Callback invoked when the event is triggered. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  // Subscribe to track information update events. When the track information is updated, the event callback is triggered.
  avPlayer.on('trackInfoUpdate', (info: Array<media.MediaDescription>) => {
    if (info) {
      for (let i = 0; i < info.length; i++) {
        let propertyIndex: Object = info[i][media.MediaDescriptionKey.MD_KEY_TRACK_INDEX];
        let propertyType: Object = info[i][media.MediaDescriptionKey.MD_KEY_TRACK_TYPE];
        console.info('track info: index=' + propertyIndex + ' tracktype=' + propertyType);
      }
    } else {
      console.info('track info is null');
    }
  });
}
```

#### off('trackInfoUpdate')12+

off(type: 'trackInfoUpdate', callback?: Callback<Array<MediaDescription>>): void

Unsubscribes from track information update events.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'trackInfoUpdate'** in this case. The event is triggered when the track information is updated. |
| callback | Callback<Array<[MediaDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#mediadescription8)>> | No | Callback that has been registered to listen for track information updates. If this parameter is specified, only the specified callback is unregistered. Otherwise, all callbacks associated with the **trackInfoUpdate** event will be unregistered. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  // After unsubscription, the callback for the track information update event is no longer received.
  avPlayer.off('trackInfoUpdate');
}
```

#### on('amplitudeUpdate')13+

on(type: 'amplitudeUpdate', callback: Callback<Array<number>>): void

Subscribes to update events of the maximum audio level value (amplitude strength), which is periodically reported when audio resources are played. This API is used in scenarios such as audio visualization. The audio level indicates the instantaneous amplitude of the audio signal.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is used to register a callback for update events of the maximum audio level value. The supported event type is **'amplitudeUpdate'**. |
| callback | Callback<Array<number>> | Yes | Callback invoked when the event is triggered. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  // Subscribes to update events of the maximum audio level value, which is periodically reported when audio resources are played.
  avPlayer.on('amplitudeUpdate', (value: Array<number>) => {
    console.info(`amplitudeUpdate called,and amplitudeUpdate = ${value}`);
  });
}
```

#### off('amplitudeUpdate')13+

off(type: 'amplitudeUpdate', callback?: Callback<Array<number>>): void

Unsubscribes from update events of the maximum amplitude.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'amplitudeUpdate'** in this case. The event is triggered when the amplitude changes. |
| callback | Callback<Array<number>> | No | Callback that has been registered to listen for amplitude updates. If this parameter is specified, only the specified callback is unregistered. Otherwise, all callbacks associated with the **amplitudeUpdate** event will be unregistered. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  // After unsubscription, the callback for the update events of the maximum amplitude is no longer received.
  avPlayer.off('amplitudeUpdate');
}
```

#### on('seiMessageReceived')18+

on(type: 'seiMessageReceived', payloadTypes: Array<number>, callback: OnSeiMessageHandle): void

Subscribes to events indicating that a Supplemental Enhancement Information (SEI) message is received. This applies only to HTTP-FLV live streaming and is triggered when SEI messages are present in the video stream. You must initiate the subscription before calling **prepare**. If you initiate multiple subscriptions to this event, the last subscription is applied.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is used to register a callback for the SEI message receiving event. The supported event type is **'seiMessageReceived'**. This parameter applies only to HTTP-FLV live streams. |
| payloadTypes | Array<number> | Yes | Array of payload types for SEI message subscription, which specifies the types of SEI messages to be listened for. Currently, only payloadType = 5 is supported. |
| callback | [OnSeiMessageHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-t#onseimessagehandle18) | Yes | Callback used to listen for SEI message events and receive the subscribed-to payload types. |

**Example**

```
import { util } from '@kit.ArkTS';

async function test(){
  let avPlayer = await media.createAVPlayer();

  // After listening, start to receive the callback for the seiMessageReceived event. Subscribe to the SEI message whose payloadType is 5 and decode the payload (excluding the first 16-byte header) into a UTF-8 string.
  avPlayer.on('seiMessageReceived', [5], (messages: Array<media.SeiMessage>, playbackPosition?: number) =>
  {
    console.info('seiMessageReceived playbackPosition ' + playbackPosition);

    for (let key = 0; key < messages.length; key++) {
      console.info('seiMessageReceived messages payloadType ' + messages[key].payloadType + ' payload size ' + messages[key].payload.byteLength);

      let textDecoder = util.TextDecoder.create("utf-8",{ignoreBOM: true});
      let ab = messages[key]?.payload?.slice(16, messages[key].payload.byteLength);
      let result: Uint8Array = new Uint8Array(ab);
      let retStr: string = textDecoder.decodeToString(result);
      console.info('seiMessageReceived messages payload ' + retStr);
    }
  });
}
```

#### off('seiMessageReceived')18+

off(type: 'seiMessageReceived', payloadTypes?: Array<number>, callback?: OnSeiMessageHandle): void

Unsubscribes from the events indicating that an SEI message is received.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'seiMessageReceived'** in this case. The event is triggered when an SEI message is received. |
| payloadTypes | Array<number> | No | Array of subscribed-to payload types of SEI messages. |
| callback | [OnSeiMessageHandle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-t#onseimessagehandle18) | No | Callback used to listen for SEI message events and receive the subscribed-to payload types. If this parameter is specified, only the specified callback is unregistered. Otherwise, all callbacks associated with the **seiMessageReceived** event will be unregistered. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  // After unsubscription, the callback for the seiMessageReceived event is no longer received.
  avPlayer.off('seiMessageReceived');
}
```

#### setSuperResolution18+

setSuperResolution(enabled: boolean) : Promise<void>

Dynamically enables or disables the super-resolution algorithm. Super resolution is a video image quality enhancement technology that can improve the resolution of low-resolution videos. This API can be called when the AVPlayer is in the initialized, prepared, playing, paused, completed, or stopped state. This API uses a promise to return the result.

- Before calling prepare(), enable super resolution by using PlaybackStrategy.
- The default target resolution is 1920 × 1080 pixels.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| enabled | boolean | Yes | Whether to enable or disable super resolution. The value **true** indicates that super resolution is enabled (when the display quality of low-resolution videos needs to be improved), and the value **false** indicates that super resolution is disabled (when the original resolution is sufficient or super resolution processing is not required). |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. Return by promise. |
| 5410003 | Super-resolution not supported. Return by promise. |
| 5410004 | Missing enable super-resolution feature in [PlaybackStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#playbackstrategy12). Return by promise. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  let url: string = 'http://abc.bcd.efg/aa/test.mp4'; // Replace it with the actual URL of the resource file.
  avPlayer.url = url;
  let playStrategy : media.PlaybackStrategy = {
      enableSuperResolution: true
  };
  avPlayer.setPlaybackStrategy(playStrategy);
  // Here is only an example. In real development, you must wait for the stateChange event to successfully trigger and reach the initialized, prepared, playing, paused, completed, or stopped state before proceeding.
  avPlayer.setSuperResolution(true);
}
```

#### setVideoWindowSize18+

setVideoWindowSize(width: number, height: number) : Promise<void>

Sets the resolution of the output video after super resolution. This API can be called when the AVPlayer is in the initialized, prepared, playing, paused, completed, or stopped state. This API uses a promise to return the result.

The input parameter values must be in the range of 320 × 320 to 1920 × 1080 (in px).

Before calling [prepare()](#prepare9), enable super resolution by using [PlaybackStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#playbackstrategy12).

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| width | number | Yes | Target width of the output video after super resolution. The value range is [320-1920], in px. |
| height | number | Yes | Target width of the output video after super resolution. The value range is [320-1080], in px. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Return by promise. |
| 5400102 | Operation not allowed. Return by promise. |
| 5410003 | Super-resolution not supported. Return by promise. |
| 5410004 | Missing enable super-resolution feature in [PlaybackStrategy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#playbackstrategy12). Return by promise. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  let url: string = 'http://abc.bcd.efg/aa/test.mp4'; // Replace it with the actual URL of the resource file.
  avPlayer.url = url;
  let playStrategy : media.PlaybackStrategy = {
      enableSuperResolution: true
  };
  avPlayer.setPlaybackStrategy(playStrategy);
  avPlayer.setSuperResolution(true);
  // Here is only an example. In real development, you must wait for the stateChange event to successfully trigger and reach the initialized, prepared, playing, paused, completed, or stopped state before proceeding.
  avPlayer.setVideoWindowSize(1920, 1080);
}
```

#### on('superResolutionChanged')18+

on(type:'superResolutionChanged', callback: OnSuperResolutionChanged): void

Subscribes to the event indicating that super resolution is enabled or disabled.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'superResolutionChanged'** in this case. The event is triggered when super resolution is enabled or disabled. |
| callback | [OnSuperResolutionChanged](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-t#onsuperresolutionchanged-18) | Yes | Callback used to listen for super resolution status changes. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  // Subscribe to the event indicating that super resolution is enabled or disabled.
  avPlayer.on('superResolutionChanged', (enabled: boolean) => {
    console.info('superResolutionChanged called, and enabled is:' + enabled);
  });
}
```

#### off('superResolutionChanged')18+

off(type:'superResolutionChanged', callback?: OnSuperResolutionChanged): void

Unsubscribes from the event indicating that super resolution is enabled or disabled.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Event type, which is **'superResolutionChanged'** in this case. The event is triggered when super resolution is enabled or disabled. |
| callback | [OnSuperResolutionChanged](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-t#onsuperresolutionchanged-18) | No | Callback used to listen for super resolution status changes. If this parameter is specified, only the specified callback is unregistered. Otherwise, all callbacks associated with the **superResolutionChanged** event will be unregistered. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  // After unsubscription, the callback for the event indicating that super resolution is enabled or disabled is no longer received.
  avPlayer.off('superResolutionChanged');
}
```

#### onPlaybackContentChanged

onPlaybackContentChanged(callback: Callback<string>):void;

Registers a listener for playback content change events. The event is triggered when the current playback source in the playlist changes, for example, when the **advanceToNextMediaSource** or **advanceToMediaSource** method is called to switch the playback source. This API uses an asynchronous callback to return the result.

**Since**: 26.0.0

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | Callback<string> | Yes | Callback used to receive playback content change events. The callback parameter is **id** (string type), indicating the unique ID of the media asset being played. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  avPlayer.onPlaybackContentChanged((id: string) => {
    console.info('MediaSourceChange called, SourceId:' + id);
  });
}
```

#### offPlaybackContentChanged

offPlaybackContentChanged(callback?: Callback<string>):void;

Unregisters a listener for the playback content change events.

**Since**: 26.0.0

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | Callback<string> | No | Callback to unregister. If this parameter is not set, all listeners are unregistered. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  let callback = (id: string) => {
    console.info('MediaSourceChange callback called');
  };

  avPlayer.onPlaybackContentChanged(callback);
  avPlayer.offPlaybackContentChanged(callback);
}
```

#### getPlaybackStatisticMetrics23+

getPlaybackStatisticMetrics(): Promise<PlaybackMetrics>

Obtains the statistic metrics of the current player. This API can be called when the AVPlayer is in the prepared, playing, paused, completed, or stopped state. This API uses a promise to return the result.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Return value**

| Type | Description |
| --- | --- |
| Promise<[PlaybackMetrics](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-t#playbackmetrics23)> | Promise **resolve** returns the **PlaybackMetrics** object, which contains the player statistics, such as the playback duration, buffering duration, and number of errors. **reject** returns an error message. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

let avPlayer: media.AVPlayer | undefined;
let playbackMetrics: media.PlaybackMetrics | undefined;
media.createAVPlayer(async (err: BusinessError, player: media.AVPlayer) => {
  if (player) {
    avPlayer = player;
    console.info(`Succeeded in creating AVPlayer`);
    if (avPlayer) {
      try {
        playbackMetrics = await avPlayer.getPlaybackStatisticMetrics();
        console.info(`AVPlayer getPlaybackStatisticMetrics = ${JSON.stringify(playbackMetrics)}`); // Print the value of playbackMetrics.
      } catch (error) {
        console.error(`error = ${error}`);
      }
    }
  } else {
    console.error(`Failed to create AVPlayer, error message:${err.message}`);
  }
});
```

#### onMetricsEvent23+

onMetricsEvent(callback: Callback<Array<AVMetricsEvent>>): void

Subscribes to metric events during playback.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | Callback<Array<[AVMetricsEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#avmetricsevent23)>> | Yes | Callback invoked to report metric events. The callback receives an array of **AVMetricsEvent** objects as the parameter. This API uses an asynchronous callback to return the result. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  avPlayer.onMetricsEvent((info: Array<media.AVMetricsEvent>) => {
    if (info) {
      for (let i = 0; i < info.length; i++) {
        console.info('metrics info: index=' + i + ' info=' + JSON.stringify(info));
      }
    } else {
      console.info('metrics info is null');
    }
  });
}
```

#### offMetricsEvent23+

offMetricsEvent(callback?: Callback<Array<AVMetricsEvent>>): void

Unsubscribes from metric events during playback.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | Callback<Array<[AVMetricsEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#avmetricsevent23)>> | No | Callback to unregister. If this parameter is not specified, all callbacks for the event are unregistered. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  avPlayer.offMetricsEvent();
}
```

#### onTimedMetaData

onTimedMetaData(callback: Callback<AVTimedMetaData>): void

Registers a listener to detect time-based metadata. Currently, only the #EXT-X-DATERANGE information in HLS and the Event Stream information in DASH are supported. For example, the metadata information of the inserted ads can be listened to. This API uses an asynchronous callback to return the result.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | Callback<[AVTimedMetaData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#avtimedmetadata)> | Yes | Callback function, which returns the reported time-based metadata. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  avPlayer.onTimedMetaData((data: media.AVTimedMetaData) => {
  });
}
```

#### offTimedMetaData

offTimedMetaData(callback?: Callback<AVTimedMetaData>): void

Cancels the registration of a listener to detect time-based metadata. Currently, only the #EXT-X-DATERANGE information of HLS and the event stream information of DASH are supported. For example, you can cancel the listener to detect the metadata of an inserted ad. This API uses an asynchronous callback to return the result.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | Callback<[AVTimedMetaData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#avtimedmetadata)> | No | Callback function, which returns the reported time-based metadata. If this parameter is not specified, all callbacks for the event are unregistered. |

**Example**

```
async function test(){
  let avPlayer = await media.createAVPlayer();
  avPlayer.offTimedMetaData();
}
```

#### getCurrentTrack

getCurrentTrack(trackType: MediaType): Promise<number>

Obtains the selected track of a specified media type. This API uses a promise to return the result.

This API can be called only when the AVPlayer is in the prepared, playing, or paused state.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.AVPlayer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| trackType | [MediaType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-e#mediatype8) | Yes | Media type, which determines the type of the track index to be obtained. Only **MEDIA_TYPE_AUD** can be set to obtain the audio track index, and **MEDIA_TYPE_VID** can be set to obtain the video track index. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<number> | Promise used to return the index of the selected track of the specified media type. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400101 | No memory. Return by promise. |
| 5400102 | Operation not allowed. Return by promise. |
| 5400103 | I/O error. Return by promise. |
| 5400105 | Service died. Return by promise. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';

async function test(){
  let avPlayer = await media.createAVPlayer();
  // Here is only an example. In real development, you must wait for the stateChange event to successfully trigger and reach the prepared, playing, or paused state before proceeding.
  let myTrackId : number;
  let trackType: media.MediaType = media.MediaType.MEDIA_TYPE_AUD;
  avPlayer.getCurrentTrack(trackType).then((trackId: number) => {
    console.info('Succeeded in getting CurrentTrack');
    myTrackId = trackId;
  }).catch((error: BusinessError) => {
    console.error(`Failed to get CurrentTrack.Code:${error.code},message:${error.message}`);
  });
}
```
