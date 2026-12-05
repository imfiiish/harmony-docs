---
title: "Interfaces (Others)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-i
fileName: arkts-apis-avsession-i
lang: en
section: "Guides and API references > API references > Media > AVSession Kit > ArkTS APIs > @ohos.multimedia.avsession (AVSession Management)"
updated: "2026-12-02 11:54:14"
---
# Interfaces (Others)

The initial APIs of this module are supported since API version 9. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### AVCastControlCommand10+

Describes the command that can be received by a cast controller.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.AVSession.AVCast

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| command | [AVCastControlCommandType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-t#avcastcontrolcommandtype10) | No | No | Command. The parameters carried in each command are different. For details, see [AVCastControlCommandType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-t#avcastcontrolcommandtype10). |
| parameter | [media.PlaybackSpeed](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-e#playbackspeed8) \| number \| string \| [LoopMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-e#loopmode10) | No | Yes | Parameters carried in the command. |

#### CastDisplayInfo12+

Describes the information about the cast display in the case of extended screens.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.AVSession.ExtendedDisplayCast

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| id | number | No | No | ID of the cast display. The value must be an integer. |
| name | string | No | No | Name of the cast display. |
| state | [CastDisplayState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-e#castdisplaystate12) | No | No | State of the cast display. |
| width | number | No | No | Screen width of the cast display, in px. The value must be an integer. |
| height | number | No | No | Screen height of the cast display, in px. The value must be an integer. |

#### AVMetadata10+

Describes the media metadata.

**System capability**: SystemCapability.Multimedia.AVSession.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| assetId | string | No | No | Media asset ID. It uniquely identifies the media information and is defined by the application. - If this property changes, all other metadata properties will be refreshed. - If this property remains unchanged and other media metadata is not set, the corresponding media metadata will not be updated. - If this property is set to an empty value, the [setAVMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avsession#setavmetadata10) method will fail to be called and the error code 6600101 will be returned. **Atomic service API**: This API can be used in atomic services since API version 12. |
| title | string | No | Yes | Title. **Atomic service API**: This API can be used in atomic services since API version 12. |
| artist | string | No | Yes | Artist. **Atomic service API**: This API can be used in atomic services since API version 12. |
| author | string | No | Yes | Author. **Atomic service API**: This API can be used in atomic services since API version 12. |
| avQueueName12+ | string | No | Yes | Playlist name. |
| avQueueId11+ | string | No | Yes | Unique ID of the playlist. |
| avQueueImage11+ | [image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) \| string | No | Yes | Cover image of the playlist, which can be pixel data of an image or an image path (local path or Internet path). Applications call **setAVMetadata** to set the image data. - If the data type is set to **PixelMap**, the data obtained by calling **getAVMetadata** is the pixel data of an image. - If the data type is set to **url**, the data obtained is an image path. |
| album | string | No | Yes | Album name. **Atomic service API**: This API can be used in atomic services since API version 12. |
| writer | string | No | Yes | Writer. **Atomic service API**: This API can be used in atomic services since API version 12. |
| composer | string | No | Yes | Composer. |
| duration | number | No | Yes | Media duration, in ms. **Atomic service API**: This API can be used in atomic services since API version 12. |
| mediaImage | [image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) \| string | No | Yes | which can be pixel data of an image or an image path (network path). Applications call **setAVMetadata** to set the image data. - If the data type is set to **PixelMap**, the data obtained by calling **getAVMetadata** is the pixel data of an image. - If the data type is set to URL, the data obtained is an image path. **Atomic service API**: This API can be used in atomic services since API version 12. |
| bundleIcon18+ | [image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | Yes | Yes | Pixel data of the image that is used as the application icon. It is read-only and cannot be set on the application side. |
| publishDate | Date | No | Yes | Release date. |
| subtitle | string | No | Yes | Subtitle. **Atomic service API**: This API can be used in atomic services since API version 12. |
| description | string | No | Yes | Media description. **Atomic service API**: This API can be used in atomic services since API version 12. |
| lyric | string | No | Yes | Lyrics. The application needs to combine the lyrics into a string. The string length must be less than 40,960 bytes. **NOTE**: The system supports lyrics in the simple LRC format. If the lyrics are not standard (for example, having duplicate timestamps), the lyrics fail to be parsed and cannot be displayed properly in the system. |
| singleLyricText17+ | string | No | Yes | Lyrics of a single media asset. The application must combine the lyrics into a string (excluding the timestamp). The string length must be less than 40,960 bytes. **Atomic service API**: This API can be used in atomic services since API version 17. |
| previousAssetId | string | No | Yes | ID of the previous media asset. **Atomic service API**: This API can be used in atomic services since API version 12. |
| nextAssetId | string | No | Yes | ID of the next media asset. **Atomic service API**: This API can be used in atomic services since API version 12. |
| filter11+ | number | No | Yes | Protocol supported by the current session. If this option is not specified, the default value **TYPE_CAST_PLUS_STREAM** is used. For details, see [ProtocolType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-e#protocoltype11). **Atomic service API**: This API can be used in atomic services since API version 12. |
| drmSchemes12+ | Array<string> | No | Yes | DRM scheme supported by the media session. The value is the UUID of the DRM scheme. |
| skipIntervals11+ | [SkipIntervals](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-e#skipintervals11) | No | Yes | Intervals supported for fast-forwarding and rewinding. If this parameter is not set, the default value **SECONDS_15** is used, indicating 15 seconds. |
| displayTags11+ | number | No | Yes | Display tags of the media asset. For details, see [DisplayTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-e#displaytag11). |
| rewindSkipIntervals | [SkipIntervals](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-e#skipintervals11) | No | Yes | Rewind skip interval. The default value is **SECONDS_15**, that is, 15 seconds. The system uses this value as the rewind skip interval instead of the value of **skipIntervals**. If this parameter is not set, the value of **skipIntervals** is used. **Model restriction:** This API can be used only in the stage model. **Since:** 26.0.0 |
| fastForwardSkipIntervals | [SkipIntervals](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-e#skipintervals11) | No | Yes | Fast-forward skip interval. The default value is **SECONDS_15**, that is, 15 seconds. The system uses this value as the fast-forward skip interval instead of the value of **skipIntervals**. If this parameter is not set, the value of **skipIntervals** is used. **Model restriction:** This API can be used only in the stage model. **Since:** 26.0.0 |

#### AVMediaDescription10+

Describes the properties related to the media metadata in the playlist.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| assetId | string | No | No | Media ID in the playlist. It uniquely identifies the media information and is defined by the application. **System capability**: SystemCapability.Multimedia.AVSession.Core **Atomic service API**: This API can be used in atomic services since API version 12. |
| title | string | No | Yes | Name of the media asset in the playlist. **System capability**: SystemCapability.Multimedia.AVSession.Core **Atomic service API**: This API can be used in atomic services since API version 12. |
| subtitle | string | No | Yes | Subname of the media asset in the playlist. This property is not supported in audio casting scenarios where the Cast+ protocol is used. **System capability**: SystemCapability.Multimedia.AVSession.Core **Atomic service API**: This API can be used in atomic services since API version 12. |
| description | string | No | Yes | Description of the media asset in the playlist. **System capability**: SystemCapability.Multimedia.AVSession.Core **Atomic service API**: This API can be used in atomic services since API version 12. |
| mediaImage | [image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) \| string | No | Yes | Pixel data of the media image for the playback list. In audio and video casting scenarios where the Cast+ protocol is used, this field is used to set the media album cover for the target device. When the input parameter is of the string type: - Only network URIs are supported for setting the cover. Local URIs are not supported. - This parameter serves the same purpose as the **albumCoverUri** property, but takes precedence over it. Since API version 23, the input parameter can be of the image.PixelMap type to set media information for the target device. **System capability**: SystemCapability.Multimedia.AVSession.Core **Atomic service API**: This API can be used in atomic services since API version 12. |
| extras | {[key: string]: Object} | No | Yes | Additional fields of the media asset in the playlist. Since API version 26.0.0, the key-value pair **DLNA_CURRENT_URI_METADATA** and **DLNA_DIDL_LITE** in the [ExtraKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-e#extrakey) can be passed to the target device in DLNA casting scenarios. The value of the key-value pair must be a string in XML format. For example, **{[avSession.ExtraKey.DLNA_CURRENT_URI_METADATA]: '...'}**. - This parameter does not take effect in non-DLNA casting scenarios. - This parameter does not take effect for non-string types. - If the value is not in XML format, the [on('castControlIoError')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avcastcontroller#oncastcontrolioerror13) callback will be triggered and error code 6612000 will be returned. For details about the error codes, see [AVSession Management Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-avsession). - The total length of the strings passed through the **DLNA_CURRENT_URI_METADATA** and **DLNA_DIDL_LITE** keys in the [ExtraKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-e#extrakey) must be less than 40,960 bytes. **System capability**: SystemCapability.Multimedia.AVSession.Core |
| mediaUri | string | No | Yes | URI of the media asset in the playlist. **System capability**: SystemCapability.Multimedia.AVSession.Core **Atomic service API**: This API can be used in atomic services since API version 12. |
| mediaType | string | No | Yes | Type of the media asset in the playlist. **System capability**: SystemCapability.Multimedia.AVSession.Core **Atomic service API**: This API can be used in atomic services since API version 12. |
| mediaSize | number | No | Yes | Size of the media asset in the playlist. **System capability**: SystemCapability.Multimedia.AVSession.Core **Atomic service API**: This API can be used in atomic services since API version 12. |
| albumTitle | string | No | Yes | Album name of the media asset in the playlist. **System capability**: SystemCapability.Multimedia.AVSession.Core **Atomic service API**: This API can be used in atomic services since API version 12. |
| albumCoverUri | string | No | Yes | URI of the album cover of the media asset in the playlist. **System capability**: SystemCapability.Multimedia.AVSession.Core **Atomic service API**: This API can be used in atomic services since API version 12. |
| lyricContent | string | No | Yes | Lyric content of the media asset in the playlist. The string length must be less than 40,960 bytes. **System capability**: SystemCapability.Multimedia.AVSession.Core **Atomic service API**: This API can be used in atomic services since API version 12. |
| lyricUri | string | No | Yes | Lyric URI of the media asset in the playlist. **System capability**: SystemCapability.Multimedia.AVSession.Core **Atomic service API**: This API can be used in atomic services since API version 12. |
| artist | string | No | Yes | Artist of the media asset in the playlist. **System capability**: SystemCapability.Multimedia.AVSession.Core **Atomic service API**: This API can be used in atomic services since API version 12. |
| fdSrc | [media.AVFileDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#avfiledescriptor9) | No | Yes | Handle to the local media file in the playlist. **System capability**: SystemCapability.Multimedia.AVSession.Core **Atomic service API**: This API can be used in atomic services since API version 12. |
| dataSrc12+ | [media.AVDataSrcDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#avdatasrcdescriptor10) | No | Yes | Descriptor of the data source in the playlist. **System capability**: SystemCapability.Multimedia.AVSession.Core |
| pcmSrc20+ | boolean | No | Yes | Whether the playlist uses a PCM data source. **true** if the PCM data source used, **false** otherwise. **System capability**: SystemCapability.Multimedia.AVSession.Core **Atomic service API**: This API can be used in atomic services since API version 20. |
| drmScheme12+ | string | No | Yes | DRM scheme supported by the playlist. The value is the UUID of the DRM scheme. **System capability**: SystemCapability.Multimedia.AVSession.Core |
| duration | number | No | Yes | Playback duration of the media asset in the playlist, in milliseconds. **System capability**: SystemCapability.Multimedia.AVSession.Core **Atomic service API**: This API can be used in atomic services since API version 12. |
| startPosition | number | No | Yes | Start position for playing the media asset in the playlist, in milliseconds. In the audio and video casting scenario, when live streaming resources are cast, this parameter must be left empty or set to **0**. **System capability**: SystemCapability.Multimedia.AVSession.Core **Atomic service API**: This API can be used in atomic services since API version 12. |
| creditsPosition | number | No | Yes | Position for playing the closing credits of the media asset in the playlist, in milliseconds. **System capability**: SystemCapability.Multimedia.AVSession.Core **Atomic service API**: This API can be used in atomic services since API version 12. |
| appName | string | No | Yes | Name of the application provided by the playlist. **System capability**: SystemCapability.Multimedia.AVSession.Core **Atomic service API**: This API can be used in atomic services since API version 12. |
| displayTags11+ | number | No | Yes | Display tags of the media asset. For details, see [DisplayTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-e#displaytag11). This property is not supported in audio casting scenarios where the Cast+ protocol is used. **System capability**: SystemCapability.Multimedia.AVSession.Core **Atomic service API**: This API can be used in atomic services since API version 12. |
| launchClientData20+ | string | No | Yes | Custom data sent by the application to the receiver during casting. **System capability**: SystemCapability.Multimedia.AVSession.AVCast **Atomic service API**: This API can be used in atomic services since API version 20. |

#### AVQueueItem10+

Describes the properties of an item in the playlist.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.AVSession.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| itemId | number | No | No | ID of an item in the playlist. |
| description | [AVMediaDescription](#avmediadescription10) | No | Yes | Media metadata of the item in the playlist. |

#### AVPlaybackState10+

Describes the information related to the media playback state.

**System capability**: SystemCapability.Multimedia.AVSession.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| state | [PlaybackState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-e#playbackstate10) | No | Yes | Playback state. **Atomic service API**: This API can be used in atomic services since API version 12. |
| speed | number | No | Yes | Playback speed. **Atomic service API**: This API can be used in atomic services since API version 12. |
| position | [PlaybackPosition](#playbackposition10) | No | Yes | Playback position. **Atomic service API**: This API can be used in atomic services since API version 12. |
| bufferedTime | number | No | Yes | Buffered time, in milliseconds. **Atomic service API**: This API can be used in atomic services since API version 12. |
| loopMode | [LoopMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-e#loopmode10) | No | Yes | Loop mode. **Atomic service API**: This API can be used in atomic services since API version 12. |
| isFavorite | boolean | No | Yes | Whether the media asset is marked as a favorite. **true** if marked, **false** otherwise. **Atomic service API**: This API can be used in atomic services since API version 12. |
| activeItemId | number | No | Yes | ID of the item that is being played. **Atomic service API**: This API can be used in atomic services since API version 12. |
| volume | number | No | Yes | Media volume. **Atomic service API**: This API can be used in atomic services since API version 12. |
| maxVolume11+ | number | No | Yes | Maximum volume. **Atomic service API**: This API can be used in atomic services since API version 12. |
| muted11+ | boolean | No | Yes | Whether the media asset is muted. **true** if muted, **false** otherwise. **Atomic service API**: This API can be used in atomic services since API version 12. |
| duration11+ | number | No | Yes | Duration of the media asset, in milliseconds. |
| videoWidth11+ | number | No | Yes | Video width of the media asset, in px. **Atomic service API**: This API can be used in atomic services since API version 12. |
| videoHeight11+ | number | No | Yes | Video height of the media asset, in px. **Atomic service API**: This API can be used in atomic services since API version 12. |
| extras | {[key: string]: Object} | No | Yes | Custom media data. **Atomic service API**: This API can be used in atomic services since API version 12. |

#### PlaybackPosition10+

Describes the information related to the playback position.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.AVSession.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| elapsedTime | number | No | No | Elapsed time, in ms. |
| updateTime | number | No | No | Updated time, in ms. |

#### CallMetadata11+

Describes the properties related to call metadata.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.AVSession.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| name | string | No | Yes | Name (alias) of the caller. |
| phoneNumber | string | No | Yes | Phone number of the caller. |
| avatar | [image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | No | Yes | Profile picture of the caller. |

#### AVCallState11+

Describes the properties related to the call state.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.AVSession.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| state | [CallState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-e#callstate11) | No | No | Call state. |
| muted | boolean | No | No | Whether the microphone is muted. **true** if muted, **false** otherwise. |

#### DeviceInfo10+

Describes the information related to the output device.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| castCategory | [AVCastCategory](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-e#avcastcategory10) | No | No | Cast category. **System capability**: SystemCapability.Multimedia.AVSession.Core **Atomic service API**: This API can be used in atomic services since API version 12. |
| deviceId | string | No | No | ID of the output device. **System capability**: SystemCapability.Multimedia.AVSession.Core **Atomic service API**: This API can be used in atomic services since API version 12. |
| deviceName | string | No | No | Name of the output device. **System capability**: SystemCapability.Multimedia.AVSession.Core **Atomic service API**: This API can be used in atomic services since API version 12. |
| deviceType | [DeviceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-e#devicetype10) | No | No | Type of the output device. **System capability**: SystemCapability.Multimedia.AVSession.Core **Atomic service API**: This API can be used in atomic services since API version 12. |
| supportedProtocols11+ | number | No | Yes | Protocol supported by the output device. The default value is **TYPE_LOCAL**. The value is obtained from [ProtocolType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-e#protocoltype11) and can be a single protocol or a combination of multiple protocols. If the device supports only one protocol, the corresponding enumerated value is returned. If the device supports multiple protocols, the sum of the corresponding enumerated values is returned. **System capability**: SystemCapability.Multimedia.AVSession.AVCast **Atomic service API**: This API can be used in atomic services since API version 12. |
| supportedDrmCapabilities12+ | Array<string> | No | Yes | DRM capability supported by the output device. **System capability**: SystemCapability.Multimedia.AVSession.AVCast **Atomic service API**: This API can be used in atomic services since API version 12. |
| manufacturer13+ | string | No | Yes | Manufacturer of the output device. **System capability**: SystemCapability.Multimedia.AVSession.AVCast **Atomic service API**: This API can be used in atomic services since API version 13. |
| modelName13+ | string | No | Yes | Model name of the output device. **System capability**: SystemCapability.Multimedia.AVSession.AVCast **Atomic service API**: This API can be used in atomic services since API version 13. |
| audioCapabilities20+ | [AudioCapabilities](#audiocapabilities20) | No | Yes | Audio capabilities supported by the output device. **System capability**: SystemCapability.Multimedia.AVSession.AVCast **Atomic service API**: This API can be used in atomic services since API version 20. |
| supportedPullClients20+ | Array<number> | No | Yes | IDs of supported pull clients. (This field is returned only for devices that support 4K casting.) **System capability**: SystemCapability.Multimedia.AVSession.AVCast **Atomic service API**: This API can be used in atomic services since API version 20. |

#### OutputDeviceInfo10+

Describes the information related to the output device.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.AVSession.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| devices | Array<[DeviceInfo](#deviceinfo10)> | No | No | Output devices. |

#### AVControlCommand10+

Describes the command that can be received by the session.

**System capability**: SystemCapability.Multimedia.AVSession.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| command | [AVControlCommandType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-t#avcontrolcommandtype10) | No | No | Command. (Different commands correspond to different parameters.) **Atomic service API**: This API can be used in atomic services since API version 12. |
| parameter | [LoopMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-e#loopmode10) \| string \| number | No | Yes | Parameters carried in the command. **Atomic service API**: This API can be used in atomic services since API version 12. |
| commandInfo22+ | [CommandInfo](#commandinfo22) | No | Yes | Command information. |

#### AVCastPickerOptions14+

Describes the configuration options of the started casting component.

This attribute is available to wearables since API version 26.0.0.

**System capability**: SystemCapability.Multimedia.AVSession.AVCast

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| sessionType | [AVSessionType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-t#avsessiontype10) | No | Yes | Session type. The default value is **audio**. Currently, only **audio** and **video** are supported. If **voice_call** or **video_call** is passed, **audio** is used by default. **Atomic service API**: This API can be used in atomic services since API version 14. |
| pickerStyle22+ | [AVCastPickerStyle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-avcastpickerparam#avcastpickerstyle12) | No | Yes | Component style. This parameter does not need to be set for wearables. The list of devices to be started is displayed in full-screen mode. |
| menuPosition22+ | [MenuPosition](#menuposition22) | No | Yes | Menu position. This parameter can be set when the value of **pickerStyle** is **STYLE_MENU**. |

#### AudioCapabilities20+

Describes the audio capabilities supported by the casting device.

**Atomic service API**: This API can be used in atomic services since API version 20.

**System capability**: SystemCapability.Multimedia.AVSession.AVCast

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| streamInfos | Array<[audio.AudioStreamInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-i#audiostreaminfo8)> | Yes | No | Audio capability parameters. |

#### CommandInfo22+

Describes the command information to be sent to the session.

**System capability**: SystemCapability.Multimedia.AVSession.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| callerBundleName | string | No | Yes | Bundle name of the caller. |
| callerModuleName | string | No | Yes | Module name of the caller. |
| callerDeviceId | string | No | Yes | Device ID of the caller. |
| callerType | [CallerType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-e#callertype22) | No | Yes | Source of the caller. |

#### MenuPosition22+

Defines the position of a component that can pop up a menu.

**Atomic service API:** This API can be used in atomic services since API version 22.

**System capability**: SystemCapability.Multimedia.AVSession.AVCast

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| x | number | No | No | Position coordinate of a component on the X axis. The unit is vp. |
| y | number | No | No | Position coordinate of a component on the Y axis. The unit is vp. |
| width | number | No | No | Component width. The unit is vp. |
| height | number | No | No | Component height. The unit is vp. |

#### AVSessionDescriptor23+

Declares the session descriptor.

**System capability**: SystemCapability.Multimedia.AVSession.Manager

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| sessionId | string | No | No | Session ID. |
| type | [AVSessionType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-t#avsessiontype10) | No | No | Session type. |
| sessionTag | string | No | No | Custom session name. |
| elementName | [ElementName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundle-elementname) | No | No | Information about the application to which the session belongs, including the bundle name and ability name. |
| isActive | boolean | No | No | Whether the session is activated. **true**: The session is activated. **false**: The session is not activated. |
| isTopSession | boolean | No | No | Whether the session is the top session. **true**: The session is the top session. **false**: The session is not the top session. |

#### DesktopLyricState23+

Defines the desktop lyrics state.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.AVSession.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| isLocked | boolean | No | No | Whether the desktop lyrics position is locked. **true**: The position is locked. **false**: The position is not locked. If the position is locked, the lyric is fixed on the desktop and cannot be dragged. |
