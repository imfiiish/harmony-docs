---
title: "Interface (AVMetadataExtractor)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avmetadataextractor
fileName: arkts-apis-media-avmetadataextractor
lang: en
section: "Guides and API references > API references > Media > Media Kit > ArkTS APIs > @ohos.multimedia.media (Media)"
updated: "2026-12-02 11:54:13"
---
# Interface (AVMetadataExtractor)

AVMetadataExtractor is a class for metadata retrieval. It provides APIs to obtain metadata and thumbnails from media assets. Before calling any API of AVMetadataExtractor, you must use [media.createAVMetadataExtractor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-f#mediacreateavmetadataextractor11) to create an AVMetadataExtractor instance.

For details about the demo of obtaining audio or video metadata and video thumbnails, see [Using AVMetadataExtractor to Extract Audio and Video Metadata (ArkTS)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avmetadataextractor).

- The initial APIs of this module are supported since API version 6. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this interface are supported since API version 11.

#### Modules to Import

```
import { media } from '@kit.MediaKit';
```

#### Properties

**System capability**: SystemCapability.Multimedia.Media.AVMetadataExtractor

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| fdSrc11+ | [AVFileDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#avfiledescriptor9) | No | Yes | Media file descriptor, which specifies the data source. Before obtaining metadata, you must set the data source through either **fdSrc** or **dataSrc**. **Example:** There is a media file that stores continuous assets, the address offset is 0, and the byte length is 100. Its file descriptor is **AVFileDescriptor { fd = resourceHandle; offset = 0; length = 100; }**. **NOTE** After the resource handle (FD) is transferred to an AVMetadataExtractor instance, do not use the resource handle to perform other read and write operations, including but not limited to transferring this handle to other AVPlayer, AVMetadataExtractor, AVImageGenerator, or AVTranscoder instance. Competition occurs when multiple AVMetadataExtractor use the same resource handle to read and write files at the same time, resulting in errors in obtaining data. |
| dataSrc11+ | [AVDataSrcDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#avdatasrcdescriptor10) | No | Yes | Streaming media resource descriptor, which specifies the data source. Before obtaining metadata, you must set the data source through either **fdSrc** or **dataSrc**. When an application obtains a media file from the remote, you can set **dataSrc** to obtain the metadata before the application finishes the downloading. |

#### setUrlSource20+

setUrlSource(url: string, headers?: Record<string, string>): void

Sets the data source for a network on-demand resource. Only network metadata ([fetchMetadata](#fetchmetadata11)) and thumbnails ([fetchFrameByTime](#fetchframebytime20)) can be obtained. The media resource URL must be set before the retrieval.

**System capability**: SystemCapability.Multimedia.Media.AVMetadataExtractor

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| url | string | Yes | URL of the media resource. 1. The video formats MP4, MPEG-TS, and MKV are supported. 2. The audio formats M4A, AAC, MP3, OGG, WAV, FLAC, and AMR are supported. **Example of supported URLs**: 1. HTTP: [http://xx](http://xx) 2. HTTPS: [https://xx](https://xx) Note: HLS/DASH and live streaming resources are not supported. |
| headers | Record<string, string> | No | Custom HTTP headers for accessing the network resource. The default value is empty. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { media } from '@kit.MediaKit';

let avMetadataExtractor: media.AVMetadataExtractor | undefined = undefined;

media.createAVMetadataExtractor((error: BusinessError, extractor: media.AVMetadataExtractor) => {
  if (extractor) {
    avMetadataExtractor = extractor;
    console.info('Succeeded in creating AVMetadataExtractor');
    let url = "http://xx";
    let headers: Record<string, string> = {
      "User-Agent": "User-Agent-Value"
    };
    avMetadataExtractor.setUrlSource(url, headers);
  } else {
    console.error(`Failed to create AVMetadataExtractor, code: ${error.code} message: ${error.message}`);
  }
});
```

#### fetchFrameByTime20+

fetchFrameByTime(timeUs: number, options: AVImageQueryOptions, param: PixelMapParams): Promise<image.PixelMap>

Obtains a video thumbnail. This API uses a promise to return the result.

**System capability**: SystemCapability.Multimedia.Media.AVMetadataExtractor

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| timeUs | number | Yes | Time of the video for which a thumbnail is to be obtained, in μs. |
| options | [AVImageQueryOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-e#avimagequeryoptions12) | Yes | Relationship between the time passed in and the video frame. |
| param | [PixelMapParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#pixelmapparams12) | Yes | Format parameters of the thumbnail to be obtained. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap)> | Promise used to return the video thumbnail. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. Returned by promise. |
| 5400106 | Unsupported format. Returned by promise. |
| 5400108 | Parameter check failed. Returned by promise. |
| 5411012 | Http cleartext traffic is not permitted. Applicable versions: 23+ |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { image } from '@kit.ImageKit';
import { media } from '@kit.MediaKit';

let avMetadataExtractor: media.AVMetadataExtractor | undefined = undefined;
let pixelMap: image.PixelMap | undefined = undefined;

// Initialize input parameters.
let timeUs: number = 0;
let queryOption: media.AVImageQueryOptions = media.AVImageQueryOptions.AV_IMAGE_QUERY_PREVIOUS_SYNC;
let param: media.PixelMapParams = {
  width: 300,
  height: 300
};
// Obtain the thumbnail.
media.createAVMetadataExtractor((error: BusinessError, extractor: media.AVMetadataExtractor) => {
  if (extractor) {
    avMetadataExtractor = extractor;
    console.info('Succeeded in creating AVMetadataExtractor');
    avMetadataExtractor.fetchFrameByTime(timeUs, queryOption, param).then((fetchedPixelMap: image.PixelMap) => {
      pixelMap = fetchedPixelMap;
    }).catch((error: BusinessError) => {
      console.error(`Failed to fetch FrameByTime, code:${error.code} message:${error.message}`);
    });
  } else {
    console.error(`Failed to create AVMetadataExtractor, code: ${error.code} message: ${error.message}`);
  }
});
```

#### fetchFrameByTimeWithTimeout

fetchFrameByTimeWithTimeout(timeUs: number, options: AVImageQueryOptions, param: PixelMapParams, timeoutMs: number): Promise<image.PixelMap | undefined>

Obtains a video thumbnail. You can set the maximum timeout interval (**timeoutMs**) for obtaining the thumbnail. This API uses a promise to return the result.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.AVMetadataExtractor

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| timeUs | number | Yes | Time of the video for which a thumbnail is to be obtained, in μs. |
| options | [AVImageQueryOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-e#avimagequeryoptions12) | Yes | Relationship between the time passed in and the video frame. |
| param | [PixelMapParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#pixelmapparams12) | Yes | Format parameters of the thumbnail to be obtained. |
| timeoutMs | number | Yes | Timeout interval for obtaining the thumbnail. The value range is (0, 20000], in milliseconds. If the thumbnail is not obtained within the specified timeout interval, error code 5400104 is returned. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) \| undefined> | Promise used to return the video thumbnail. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. Returned by promise. |
| 5400104 | Operation timeout. |
| 5400106 | Unsupported format. Returned by promise. |
| 5400108 | Parameter check failed. Returned by promise. |
| 5411012 | Http cleartext traffic is not permitted. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { image } from '@kit.ImageKit';
import { media } from '@kit.MediaKit';

let avMetadataExtractor: media.AVMetadataExtractor | undefined = undefined;
let pixelMap: image.PixelMap | undefined = undefined;

// Initialize input parameters.
let timeUs: number = 0;
let timeoutMs: number = 3000;
let queryOption: media.AVImageQueryOptions = media.AVImageQueryOptions.AV_IMAGE_QUERY_PREVIOUS_SYNC;
let param: media.PixelMapParams = {
  width: 300,
  height: 300
};
// Obtain the thumbnail.
media.createAVMetadataExtractor((error: BusinessError, extractor: media.AVMetadataExtractor) => {
  if (extractor) {
    avMetadataExtractor = extractor;
    console.info('Succeeded in creating AVMetadataExtractor');
    avMetadataExtractor.fetchFrameByTimeWithTimeout(timeUs, queryOption, param, timeoutMs).then((fetchedPixelMap: image.PixelMap | undefined) => {
      pixelMap = fetchedPixelMap;
    }).catch((error: BusinessError) => {
      console.error(`Failed to fetch FrameByTime, code: ${error.code}, message: ${error.message}`);
    });
  } else {
    console.error(`Failed to create AVMetadataExtractor, code: ${error.code}, message: ${error.message}`);
  }
});
```

#### fetchFramesByTimes23+

fetchFramesByTimes(timesUs: number[], queryOption: AVImageQueryOptions, param: PixelMapParams, callback: OnFrameFetched): void

Obtains video thumbnails in batches. This API uses an asynchronous callback to return the result.

- The given video resource is decoded first, and then image frames are extracted from each time point in the timesUs array based on the provided options and param.
- When each image extraction is complete, the system calls the callback function and passes the extraction result. Note that the execution order of the callback function may be inconsistent with the time points in the timesUs array.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.AVMetadataExtractor

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| timesUs | number[] | Yes | Set of time points of all thumbnails to be obtained in the video. The unit is microsecond (μs), and the value range of the array length is (0, 4096]. |
| queryOption | [AVImageQueryOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-e#avimagequeryoptions12) | Yes | Relationship between the time passed in and the video frame. |
| param | [PixelMapParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#pixelmapparams12) | Yes | Format parameters of the thumbnail to be obtained. |
| callback | [OnFrameFetched](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-t#onframefetched23) | Yes | Thumbnail information to be returned and possible exception types. For details about the exception types, see the returned error code information. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. Returned by callback. |
| 5400104 | Fetch timeout. Returned by callback. |
| 5400106 | Unsupported format. Returned by callback. |
| 5400105 | Service died. |
| 5400108 | Parameter check failed. e.g. The size of timesUs is larger than 4096. |
| 5411012 | Http cleartext not permitted. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { image } from '@kit.ImageKit';
import { media } from '@kit.MediaKit';

async function fetchFramesByTimesDemo() {
  // Initialize input parameters.
  let timesUs: number[] = [0];
  let queryOption: media.AVImageQueryOptions = media.AVImageQueryOptions.AV_IMAGE_QUERY_PREVIOUS_SYNC;
  let param: media.PixelMapParams = {
    width: 300,
    height: 300
  };
  // Obtain the thumbnail.
  let avMetadataExtractor = await media.createAVMetadataExtractor();
  let pixelMap: image.PixelMap | undefined = undefined;
  if (avMetadataExtractor) {
    console.info('Succeeded in creating AVMetadataExtractor');
    avMetadataExtractor.fetchFramesByTimes(timesUs, queryOption, param, (frameInfo: media.FrameInfo, err: BusinessError) => {
      if (err) {
        console.error(`fetchFramesByTimes callback failed, code: ${err.code} message: ${err.message}`);
        return;
      }
      if (frameInfo != undefined && frameInfo.image != undefined) {
        pixelMap = frameInfo.image;
      }});
  }
}
```

#### fetchFramesByTimesWithTimeout

fetchFramesByTimesWithTimeout(timesUs: number[], queryOption: AVImageQueryOptions, param: PixelMapParams, timeoutMs: number, callback: OnFrameFetched): void

Obtains video thumbnails in batches. You can set the maximum timeout interval (**timeoutMs**) for obtaining each thumbnail. This API uses an asynchronous callback to return the result.

- The given video resource is decoded first, and then image frames are extracted from each time point in the timesUs array based on the provided options and param.
- When each image extraction is complete, the system calls the callback function and passes the extraction result. Note that the execution order of the callback function may be inconsistent with the time points in the timesUs array.
- The timeoutMs parameter indicates the maximum timeout interval for obtaining each thumbnail frame, not the entire batch thumbnail extraction process.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.AVMetadataExtractor

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| timesUs | number[] | Yes | Set of time points of all thumbnails to be obtained in the video. The unit is microsecond (μs), and the value range of the array length is (0, 4096]. |
| queryOption | [AVImageQueryOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-e#avimagequeryoptions12) | Yes | Relationship between the time passed in and the video frame. |
| param | [PixelMapParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#pixelmapparams12) | Yes | Format parameters of the thumbnail to be obtained. |
| timeoutMs | number | Yes | Timeout interval for obtaining each thumbnail. The value range is (0, 20000], in milliseconds. If a thumbnail is not obtained within the specified timeout interval, error code 5400104 is returned. |
| callback | [OnFrameFetched](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-t#onframefetched23) | Yes | Thumbnail information to be returned and possible exception types. For details about the exception types, see the returned error code information. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. Returned by callback. |
| 5400104 | Fetch timeout. Returned by callback. |
| 5400106 | Unsupported format. Returned by callback. |
| 5400105 | Service died. |
| 5400108 | Parameter check failed. e.g. The size of timesUs is larger than 4096. |
| 5411012 | Http cleartext not permitted. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { image } from '@kit.ImageKit';
import { media } from '@kit.MediaKit';

async function fetchFramesByTimesDemo() {
  // Initialize input parameters.
  let timesUs: number[] = [0];
  let timeoutMs: number = 3000;
  let queryOption: media.AVImageQueryOptions = media.AVImageQueryOptions.AV_IMAGE_QUERY_PREVIOUS_SYNC;
  let param: media.PixelMapParams = {
    width: 300,
    height: 300
  };
  // Obtain the thumbnail.
  let avMetadataExtractor = await media.createAVMetadataExtractor();
  let pixelMap: image.PixelMap | undefined = undefined;
  if (avMetadataExtractor) {
    console.info('Succeeded in creating AVMetadataExtractor');
    avMetadataExtractor.fetchFramesByTimesWithTimeout(timesUs, queryOption, param, timeoutMs, (frameInfo: media.FrameInfo, err: BusinessError) => {
      if (err) {
        console.error(`fetchFramesByTimes callback failed, code: ${err.code}, message: ${err.message}`);
        return;
      }
      if (frameInfo != undefined && frameInfo.image != undefined) {
        pixelMap = frameInfo.image;
      }});
  }
}
```

#### cancelAllFetchFrames23+

cancelAllFetchFrames(): void

Cancels the ongoing task of obtaining thumbnails in batches. (The thumbnails that have been obtained are not affected.)

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.AVMetadataExtractor

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { media } from '@kit.MediaKit';

let avMetadataExtractor: media.AVMetadataExtractor | undefined = undefined;

media.createAVMetadataExtractor((error: BusinessError, extractor: media.AVMetadataExtractor) => {
  if (extractor) {
    avMetadataExtractor = extractor;
    console.info('Succeeded in creating AVMetadataExtractor');
    avMetadataExtractor.cancelAllFetchFrames();
  } else {
    console.error(`Failed to create AVMetadataExtractor, code: ${error.code} message: ${error.message}`);
  }
});
```

#### fetchMetadata11+

fetchMetadata(callback: AsyncCallback<AVMetadata>): void

Obtains the media metadata. This API uses an asynchronous callback to return the result.

**System capability**: SystemCapability.Multimedia.Media.AVMetadataExtractor

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<[AVMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#avmetadata11)> | Yes | Callback used to return the result, When the media metadata is successfully obtained, **err** is undefined and data is the obtained **AVMetadata** instance. Otherwise, **err** is an error object. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. Returned by callback. |
| 5400106 | Unsupported format. Returned by callback. |
| 5411012 | Http cleartext traffic is not permitted. Applicable versions: 23+ |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { media } from '@kit.MediaKit';

async function test() {
  // Create an AVMetadataExtractor instance.
  let avMetadataExtractor: media.AVMetadataExtractor = await media.createAVMetadataExtractor();
  avMetadataExtractor.fetchMetadata((error: BusinessError, metadata: media.AVMetadata) => {
    if (error) {
      console.error(`Failed to fetch Metadata, code: ${error.code} message: ${error.message}`);
      return;
    }
    console.info(`Succeeded in fetching Metadata, genre: ${metadata.genre}`);
  });
}
```

#### fetchMetadata11+

fetchMetadata(): Promise<AVMetadata>

Obtains the media metadata. This API uses a promise to return the result.

**System capability**: SystemCapability.Multimedia.Media.AVMetadataExtractor

**Return value**

| Type | Description |
| --- | --- |
| Promise<[AVMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#avmetadata11)> | Promise used to return the result, which is an AVMetadata instance. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. Returned by promise. |
| 5400106 | Unsupported format. Returned by promise. |
| 5411012 | Http cleartext traffic is not permitted. Applicable versions: 23+ |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { media } from '@kit.MediaKit';

async function test() {
  // Create an AVMetadataExtractor instance.
  let avMetadataExtractor: media.AVMetadataExtractor = await media.createAVMetadataExtractor();
  avMetadataExtractor.fetchMetadata().then((metadata: media.AVMetadata) => {
    console.info(`Succeeded in fetching Metadata, genre: ${metadata.genre}`);
  }).catch((error: BusinessError) => {
    console.error(`Failed to fetch Metadata, code: ${error.code} message: ${error.message}`);
  });
}
```

#### fetchMetadataWithTimeout

fetchMetadataWithTimeout(timeoutMs: number): Promise<AVMetadata | undefined>

Obtains the media metadata. You can set the maximum timeout interval (**timeoutMs**) for obtaining the metadata. This API uses a promise to return the result.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Media.AVMetadataExtractor

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| timeoutMs | number | Yes | Timeout interval for obtaining media metadata. The value range is (0, 20000], in milliseconds. If the metadata fails to be obtained within the specified timeout interval, error code 5400104 is returned. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[AVMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-i#avmetadata11) \| undefined> | Promise used to return the audio and video metadata object (**AVMetadata**) asynchronously. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. Returned by promise. |
| 5400104 | Operation timeout. |
| 5400106 | Unsupported format. Returned by promise. |
| 5400108 | Parameter check failed. Returned by promise. |
| 5411012 | Http cleartext traffic is not permitted. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { media } from '@kit.MediaKit';

async function test() {
  // Create an AVMetadataExtractor instance.
  let avMetadataExtractor: media.AVMetadataExtractor = await media.createAVMetadataExtractor();
  let timeoutMs = 3000;
  avMetadataExtractor.fetchMetadataWithTimeout(timeoutMs).then((metadata: media.AVMetadata | undefined) => {
    if (metadata) {
      console.info(`Succeeded in fetching Metadata, genre: ${metadata.genre}`);
    }
  }).catch((error: BusinessError) => {
    console.error(`Failed to fetch Metadata, code: ${error.code}, message: ${error.message}`);
  });
}
```

#### fetchAlbumCover11+

fetchAlbumCover(callback: AsyncCallback<image.PixelMap>): void

Obtains the cover of the audio album. This API uses an asynchronous callback to return the result.

**System capability**: SystemCapability.Multimedia.Media.AVMetadataExtractor

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<[image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap)> | Yes | Callback used to return the result. When the audio album cover is successfully obtained, **err** is **undefined** and **data** is the obtained **PixelMap** instance. Otherwise, **err** is an error object. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. Return by callback. |
| 5400106 | Unsupported format. Returned by callback. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { image } from '@kit.ImageKit';
import { media } from '@kit.MediaKit';

async function test() {
  // Create an AVMetadataExtractor instance.
  let avMetadataExtractor: media.AVMetadataExtractor = await media.createAVMetadataExtractor();
  let pixel_map: image.PixelMap | undefined = undefined;

  avMetadataExtractor.fetchAlbumCover((error: BusinessError, pixelMap: image.PixelMap) => {
    if (error) {
      console.error(`Failed to fetch AlbumCover, code: ${error.code} message: ${error.message}`);
      return;
    }
    pixel_map = pixelMap;
  });
}
```

#### fetchAlbumCover11+

fetchAlbumCover(): Promise<image.PixelMap>

Obtains the cover of the audio album. This API uses a promise to return the result.

**System capability**: SystemCapability.Multimedia.Media.AVMetadataExtractor

**Return value**

| Type | Description |
| --- | --- |
| Promise<[image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap)> | Promise used to return the album cover. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. Returned by promise. |
| 5400106 | Unsupported format. Returned by promise. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { image } from '@kit.ImageKit';
import { media } from '@kit.MediaKit';

async function test() {
  // Create an AVMetadataExtractor instance.
  let avMetadataExtractor: media.AVMetadataExtractor = await media.createAVMetadataExtractor();
  let pixel_map: image.PixelMap | undefined = undefined;

  avMetadataExtractor.fetchAlbumCover().then((pixelMap: image.PixelMap) => {
    pixel_map = pixelMap;
  }).catch((error: BusinessError) => {
    console.error(`Failed to fetch AlbumCover, code:${error.code} message:${error.message}`);
  });
}
```

#### release11+

release(callback: AsyncCallback<void>): void

Releases this AVMetadataExtractor instance. This API uses an asynchronous callback to return the result.

**System capability**: SystemCapability.Multimedia.Media.AVMetadataExtractor

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. If the operation is successful, **err** is **undefined**; otherwise, **err** is an error object. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. Returned by callback. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { media } from '@kit.MediaKit';

async function test() {
  // Create an AVMetadataExtractor instance.
  let avMetadataExtractor: media.AVMetadataExtractor = await media.createAVMetadataExtractor();
  avMetadataExtractor.release((error: BusinessError) => {
    if (error) {
      console.error(`Failed to release, code: ${error.code} message: ${error.message}`);
      return;
    }
    console.info(`Succeeded in releasing.`);
  });
}
```

#### release11+

release(): Promise<void>

Releases this AVMetadataExtractor instance. This API uses a promise to return the result.

**System capability**: SystemCapability.Multimedia.Media.AVMetadataExtractor

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media).

| ID | Error Message |
| --- | --- |
| 5400102 | Operation not allowed. Returned by promise. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { media } from '@kit.MediaKit';

async function test() {
  // Create an AVMetadataExtractor instance.
  let avMetadataExtractor: media.AVMetadataExtractor = await media.createAVMetadataExtractor();
  if (avMetadataExtractor) {
    avMetadataExtractor.release().then(() => {
      console.info(`Succeeded in releasing.`);
    }).catch((error: BusinessError) => {
      console.error(`Failed to release, code: ${error.code} message: ${error.message}`);
    });
  }
}
```
