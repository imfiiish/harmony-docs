---
title: "Interface (MediaSource)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-mediasource
fileName: arkts-apis-media-mediasource
lang: en
section: "Guides and API references > API references > Media > Media Kit > ArkTS APIs > @ohos.multimedia.media (Media)"
updated: "2026-12-02 11:54:25"
---
# Interface (MediaSource)

The MediaSource class defines the media data information, which is from [createMediaSourceWithUrl](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-f#mediacreatemediasourcewithurl12).

- The initial APIs of this module are supported since API version 6. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this interface are supported since API version 12.

#### Modules to Import

```
import { media } from '@kit.MediaKit';
```

#### setMimeType12+

setMimeType(mimeType: AVMimeTypes): void

Sets the MIME type to help the player process extended media sources.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Media.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| mimeType | [AVMimeTypes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-e#avmimetypes12) | Yes | MIME type. |

#### setMediaResourceLoaderDelegate18+

setMediaResourceLoaderDelegate(resourceLoader: MediaSourceLoader): void

Sets a MediaSourceLoader object, which is used to help the player request media data.

**Atomic service API**: This API can be used in atomic services since API version 18.

**System capability**: SystemCapability.Multimedia.Media.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| resourceLoader | [MediaSourceLoader](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#mediasourceloader18) | Yes | **MediaSourceLoader** object used to obtain media data for the player. |

**Example**

```
import { HashMap } from '@kit.ArkTS';
import { media } from '@kit.MediaKit';

let headers: Record<string, string> = {"User-Agent" : "User-Agent-Value"};
let mediaSource : media.MediaSource = media.createMediaSourceWithUrl("http://xxx",  headers);
let uuid: number = 1;
let requests: HashMap<number, media.MediaSourceLoadingRequest> = new HashMap();

let sourceOpenCallback: media.SourceOpenCallback = (request: media.MediaSourceLoadingRequest) => {
  console.info(`Opening resource: ${request.url}`);
  // Open the resource and return a unique handle, ensuring the mapping between the UUID and request.
  uuid += 1;
  requests.set(uuid, request);
  return uuid;
};

let sourceReadCallback: media.SourceReadCallback = (uuid: number, requestedOffset: number, requestedLength: number) => {
  console.info(`Reading resource with handle ${uuid}, offset: ${requestedOffset}, length: ${requestedLength}`);
  // Check whether the UUID is valid and store the read request. Avoid blocking the request while pushing data and header information.
};

let sourceCloseCallback: media.SourceCloseCallback = (uuid: number) => {
  console.info(`Closing resource with handle ${uuid}`);
  // Clear resources related to the current UUID.
  requests.remove(uuid);
};

// Implemented by applications as required.
let resourceLoader: media.MediaSourceLoader = {
  open: sourceOpenCallback,
  read: sourceReadCallback,
  close: sourceCloseCallback
};

mediaSource.setMediaResourceLoaderDelegate(resourceLoader);
```

#### enableOfflineCache23+

enableOfflineCache(enable: boolean): void

Sets whether to enable offline caching during video playback.

**System capability**: SystemCapability.Multimedia.Media.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| enable | boolean | Yes | Whether to enable offline caching during video playback. **true** to enable, **false** otherwise. |

#### getID

getID(): string

Obtains the ID of a media source.

**Since**: 26.0.0

**Atomic service API**: This API can be used in atomic services since API version 26.0.0.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.Core

**Return value**

| Type | Description |
| --- | --- |
| string | ID of the media source. If the operation fails, an empty string is returned. |

#### setTrackSelectionFilter

setTrackSelectionFilter(filter: TrackSelectionFilter): void

Sets the track selection filter criteria for the MediaSource. After the user defines the track selection filter criteria for the MediaSource, the corresponding operations are performed based on the filter criteria first during playback or offline download of MediaSource data.

**Since:** 26.0.1

**Model restriction**: This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.Media.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| filter | [TrackSelectionFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#trackselectionfilter) | Yes | Track selection filter criteria for the streaming media to be pre-downloaded. |

#### setRetrieveKey

setRetrieveKey(key: string): void

Sets the matching string used by MediaSource during retrieval. After the resource corresponding to MediaSource is cached locally, when the resource is played again, the media resource URL provided by the Content Delivery Network may change, causing a match failure. This problem can be resolved by setting the matching string.

**Since:** 26.0.1

**Model restriction**: This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.Media.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| key | string | Yes | Key value set for MediaSource and used for matching in the local cache. |

#### getTrackSelectionFilter

getTrackSelectionFilter(): TrackSelectionFilter | undefined

Gets the configured track selection filter criteria.

**Since:** 26.0.1

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.Core

**Return value**

| Type | Description |
| --- | --- |
| [TrackSelectionFilter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#trackselectionfilter) \| undefined | The **TrackSelectionFilter** object if it exists; otherwise, **undefined**. |
