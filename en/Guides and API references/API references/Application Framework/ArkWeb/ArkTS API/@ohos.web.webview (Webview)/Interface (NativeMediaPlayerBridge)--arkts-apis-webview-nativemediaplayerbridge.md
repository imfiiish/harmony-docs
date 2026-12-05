---
title: "Interface (NativeMediaPlayerBridge)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-nativemediaplayerbridge
fileName: arkts-apis-webview-nativemediaplayerbridge
lang: en
section: "Guides and API references > API references > Application Framework > ArkWeb > ArkTS API > @ohos.web.webview (Webview)"
updated: "2026-12-02 11:59:04"
---
# Interface (NativeMediaPlayerBridge)

NativeMediaPlayerBridge is the return value type of the [CreateNativeMediaPlayerCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-t#createnativemediaplayercallback12) callback function. It is an interface class between the player that takes over web page media and the ArkWeb kernel. The ArkWeb kernel uses an object of this interface class to control the player created by the app to take over web page media. This interface allows the app to use a custom media player to take over media content playback in web pages. It also supports player suspension and resumption mechanisms.

- The initial APIs of this module are supported since API version 9. Updates will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this interface are supported since API version 12.
- The sample effect is subject to the actual device.

#### updateRect12+

updateRect(x: number, y: number, width: number, height: number): void

Notifies the app of the surface position information. This method is called back by the ArkWeb kernel when the web page layout changes, the page scrolls, or the playback area changes. The app must update the position and size of the native player's rendering surface accordingly.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x | number | Yes | X coordinate of the surface relative to the Web component. Unit: px. |
| y | number | Yes | Y coordinate of the surface relative to the Web component. Unit: px. |
| width | number | Yes | Width of the surface. Unit: px. |
| height | number | Yes | Height of the surface. Unit: px. |

**Example**

For details about the sample code, see [onCreateNativeMediaPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#oncreatenativemediaplayer12).

#### play12+

play(): void

Plays the media.

**System capability**: SystemCapability.Web.Webview.Core

**Example**

For details about the sample code, see [onCreateNativeMediaPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#oncreatenativemediaplayer12).

#### pause12+

pause(): void

Pauses playback.

**System capability**: SystemCapability.Web.Webview.Core

**Example**

For details about the sample code, see [onCreateNativeMediaPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#oncreatenativemediaplayer12).

#### seek12+

seek(targetTime: number): void

Seeks to a specific time point in the media.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| targetTime | number | Yes | Time point to which playback jumps, calculated from the start of media playback. Unit: seconds. |

**Example**

For details about the sample code, see [onCreateNativeMediaPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#oncreatenativemediaplayer12).

#### setVolume12+

setVolume(volume: number): void

Sets the playback volume.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| volume | number | Yes | Volume of the player. Value range: [0, 1.0], where 0 indicates muted and 1.0 indicates maximum volume. When the value is out of range, it is automatically corrected to the boundary value. |

**Example**

For details about the sample code, see [onCreateNativeMediaPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#oncreatenativemediaplayer12).

#### setMuted12+

setMuted(muted: boolean): void

Sets the muted status.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| muted | boolean | Yes | Whether to mute the player. The value **true** means to mute the player, and **false** means the opposite. |

**Example**

For details about the sample code, see [onCreateNativeMediaPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#oncreatenativemediaplayer12).

#### setPlaybackRate12+

setPlaybackRate(playbackRate: number): void

Sets the playback rate.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| playbackRate | number | Yes | Playback rate. Value range: [0, 10.0], where 1 indicates normal speed. When the value is out of range, it is automatically corrected to the boundary value. |

**Example**

For details about the sample code, see [onCreateNativeMediaPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#oncreatenativemediaplayer12).

#### release12+

release(): void

Releases this player.

**System capability**: SystemCapability.Web.Webview.Core

**Example**

For details about the sample code, see [onCreateNativeMediaPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#oncreatenativemediaplayer12).

#### enterFullscreen12+

enterFullscreen(): void

Enables the player to enter full screen mode.

**System capability**: SystemCapability.Web.Webview.Core

**Example**

For details about the sample code, see [onCreateNativeMediaPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#oncreatenativemediaplayer12).

#### exitFullscreen12+

exitFullscreen(): void

Enables the player to exit full screen mode.

**System capability**: SystemCapability.Web.Webview.Core

**Example**

For details about the sample code, see [onCreateNativeMediaPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#oncreatenativemediaplayer12).

#### resumePlayer12+

resumePlayer?(): void

Notifies the app to rebuild the player and restore its status information. This method is used only in pair with suspendPlayer.

**System capability**: SystemCapability.Web.Webview.Core

**Example**

For details about the sample code, see [onCreateNativeMediaPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#oncreatenativemediaplayer12).

#### suspendPlayer12+

suspendPlayer?(type: SuspendType): void

Notifies the app to destroy the player and save its status information. This method is used only in pair with resumePlayer.

**System capability**: SystemCapability.Web.Webview.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | [SuspendType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-e#suspendtype12) | Yes | Player suspension type, used to specify how the player is suspended. Different SuspendType values correspond to different suspension scenarios. |

**Example**

For details about the sample code, see [onCreateNativeMediaPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webviewcontroller#oncreatenativemediaplayer12).
