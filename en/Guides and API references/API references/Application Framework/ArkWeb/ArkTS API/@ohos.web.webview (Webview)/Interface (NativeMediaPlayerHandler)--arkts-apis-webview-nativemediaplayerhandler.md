---
title: "Interface (NativeMediaPlayerHandler)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-nativemediaplayerhandler
fileName: arkts-apis-webview-nativemediaplayerhandler
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > ArkTS API > @ohos.web.webview (Webview)"
updated: "2026-12-02 11:59:05"
---
# Interface (NativeMediaPlayerHandler)

NativeMediaPlayerHandler is the parameter of the [CreateNativeMediaPlayerCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-t#createnativemediaplayercallback12) callback function. When an app uses [NativeMediaPlayerBridge](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-nativemediaplayerbridge) to take over web media playback, it must synchronize various player state changes to the ArkWeb kernel in real time. This ensures that the web JavaScript can obtain the correct player state. The ArkWeb kernel converts these states into standard HTML5 Media Events and triggers the event listeners registered in the web page, thereby ensuring the normal functioning of the web page.

- The initial APIs of this module are supported since API version 9. Updates will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this interface are supported since API version 12.
- The sample effect is subject to the actual device.

#### handleStatusChanged12+

handleStatusChanged(status: PlaybackStatus): void

Called to notify the ArkWeb engine of the playback status of the player when the playback status changes.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| status | [PlaybackStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-e#playbackstatus12) | Yes | Player status. |

**Example**

For details about the sample code, see [onCreateNativeMediaPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#oncreatenativemediaplayer12).

#### handleVolumeChanged12+

handleVolumeChanged(volume: number): void

Called to notify the ArkWeb engine of the volume of the player when the volume changes.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| volume | number | Yes | The player's volume. Value range: [0, 1.0]. When out of range, the ArkWeb kernel will not execute. |

**Example**

For details about the sample code, see [onCreateNativeMediaPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#oncreatenativemediaplayer12).

#### handleMutedChanged12+

handleMutedChanged(muted: boolean): void

Called to notify the ArkWeb engine of the muted status of the player when the muted status changes.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| muted | boolean | Yes | Whether the player is muted. The value **true** indicates that the player is muted, and **false** indicates the opposite. |

**Example**

For details about the sample code, see [onCreateNativeMediaPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#oncreatenativemediaplayer12).

#### handlePlaybackRateChanged12+

handlePlaybackRateChanged(playbackRate: number): void

When the playback rate of the player changes, this method is called to notify the ArkWeb kernel of the playback rate.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| playbackRate | number | Yes | Playback rate. Value range: [0, +∞). When a negative number is passed, the ArkWeb kernel will not execute. |

**Example**

For details about the sample code, see [onCreateNativeMediaPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#oncreatenativemediaplayer12).

#### handleDurationChanged12+

handleDurationChanged(duration: number): void

Called to notify the ArkWeb engine of the total duration of the media.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| duration | number | Yes | The total duration of the media. Unit: seconds, value range: [0, +∞). When a negative number is passed, the ArkWeb kernel will not execute. |

**Example**

For details about the sample code, see [onCreateNativeMediaPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#oncreatenativemediaplayer12).

#### handleTimeUpdate12+

handleTimeUpdate(currentPlayTime: number): void

Called to notify the ArkWeb engine of the playback progress when the playback progress changes.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| currentPlayTime | number | Yes | Current playback time. Unit: seconds, value range: [0, duration]. When out of range, the ArkWeb kernel will not execute. |

**Example**

For details about the sample code, see [onCreateNativeMediaPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#oncreatenativemediaplayer12).

#### handleBufferedEndTimeChanged12+

handleBufferedEndTimeChanged(bufferedEndTime: number): void

Called to notify the ArkWeb engine of the buffer time when the buffer time changes.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| bufferedEndTime | number | Yes | Duration of the media buffering. Unit: seconds, value range: [0, duration]. When out of range, the ArkWeb kernel will not execute. |

**Example**

For details about the sample code, see [onCreateNativeMediaPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#oncreatenativemediaplayer12).

#### handleEnded12+

handleEnded(): void

When media playback ends, this method is called to notify the ArkWeb kernel of the playback end event.

**System capability**: SystemCapability.Web.Webview.Core

**Example**

For details about the sample code, see [onCreateNativeMediaPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#oncreatenativemediaplayer12).

#### handleNetworkStateChanged12+

handleNetworkStateChanged(state: NetworkState): void

Called to notify the ArkWeb engine of the network status of the player when the network status changes.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| state | [NetworkState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-e#networkstate12) | Yes | Network status of the player. |

**Example**

For details about the sample code, see [onCreateNativeMediaPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#oncreatenativemediaplayer12).

#### handleReadyStateChanged12+

handleReadyStateChanged(state: ReadyState): void

Called to notify the ArkWeb engine of the cache status of the player when the cache status changes.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| state | [ReadyState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-e#readystate12) | Yes | Cache status of the player. |

**Example**

For details about the sample code, see [onCreateNativeMediaPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#oncreatenativemediaplayer12).

#### handleFullscreenChanged12+

handleFullscreenChanged(fullscreen: boolean): void

Called to notify the ArkWeb engine of the full screen status of the player when the full screen status changes.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fullscreen | boolean | Yes | Whether the player is in full screen. The value **true** means that the player is in full screen, and **false** means the opposite. |

**Example**

For details about the sample code, see [onCreateNativeMediaPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#oncreatenativemediaplayer12).

#### handleSeeking12+

handleSeeking(): void

When the player enters the seek state, this method is called to notify the ArkWeb kernel of the seek entry event. After the seek is complete, handleSeekFinished should be called to notify the ArkWeb kernel of the seek completion event.

**System capability**: SystemCapability.Web.Webview.Core

**Example**

For details about the sample code, see [onCreateNativeMediaPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#oncreatenativemediaplayer12).

#### handleSeekFinished12+

handleSeekFinished(): void

When the player completes seeking, this method is called to notify the ArkWeb kernel of the seek completion event.

**System capability**: SystemCapability.Web.Webview.Core

**Example**

For details about the sample code, see [onCreateNativeMediaPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#oncreatenativemediaplayer12).

#### handleError12+

handleError(error: MediaError, errorMessage: string): void

When an error occurs in the player, this method is called to notify the ArkWeb kernel of the error.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| error | [MediaError](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-e#mediaerror12) | Yes | Error object type. |
| errorMessage | string | Yes | Error message. |

**Example**

For details about the sample code, see [onCreateNativeMediaPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#oncreatenativemediaplayer12).

#### handleVideoSizeChanged12+

handleVideoSizeChanged(width: number, height: number): void

When the player parses the video dimensions, this method is called to notify the ArkWeb kernel of the video size.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| width | number | Yes | The video's width, in pixels. Value range: [0, +∞). When a negative number is passed, the ArkWeb kernel will ignore the value. |
| height | number | Yes | The video's height, in pixels. Value range: [0, +∞). When a negative number is passed, the ArkWeb kernel will ignore the value. |

**Example**

For details about the sample code, see [onCreateNativeMediaPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#oncreatenativemediaplayer12).
