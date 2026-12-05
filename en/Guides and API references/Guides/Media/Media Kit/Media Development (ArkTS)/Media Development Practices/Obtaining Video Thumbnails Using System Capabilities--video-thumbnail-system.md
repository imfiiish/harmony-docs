---
title: "Obtaining Video Thumbnails Using System Capabilities"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-thumbnail-system
fileName: video-thumbnail-system
lang: en
section: "Guides and API references > Guides > Media > Media Kit > Media Development (ArkTS) > Media Development Practices"
updated: "2026-12-02 11:48:07"
---
# Obtaining Video Thumbnails Using System Capabilities

#### Overview

A video thumbnail serves as a static preview image extracted from a video and is often used as a cover of the video. It facilitates rapid content browsing and selection in scenarios like video browsing, sharing, and management, thereby enhancing user experience. HarmonyOS provides specific module capabilities to help you obtain the thumbnail of a video file. There are two scenarios based on the application's strategy for acquiring thumbnails:

- Obtaining the Default Video Thumbnail
- Selecting a Video Frame as the Thumbnail

#### Obtaining the Default Video Thumbnail

#### How to Implement

The default thumbnail of a video is usually the first frame of the video, which can be obtained using [getThumbnail()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-photoasset#getthumbnail-2) of the [PhotoAsset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-photoasset) class. The following example describes the scenario of obtaining the default thumbnail of a video stored in Gallery.

#### How to Develop

1. Use [PhotoViewPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-photoviewpicker) of the album management module [@ohos.file.photoAccessHelper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-photoaccesshelper) to select a video from the gallery and obtain the video URL.
  ```
  async selectVideo(): Promise<string> {
    try {
      let photoViewPicker = new photoAccessHelper.PhotoViewPicker();
      return photoViewPicker.select({
        MIMEType: photoAccessHelper.PhotoViewMIMETypes.VIDEO_TYPE,
        maxSelectNumber: 1
      }).then((photoSelectResult: photoAccessHelper.PhotoSelectResult): string => {
        if (photoSelectResult.photoUris.length <= 0) {
          return '';
        }
        return photoSelectResult.photoUris[0];
      })
    } catch (error) {
      hilog.error(0x0000, TAG, `selectVideo catch error, code: ${error.code}, message: ${error.message}`);
      return '';
    }
  }
  ```
2. Use [getAssets()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-photoaccesshelper#getassets-1) to obtain the video resource based on the URL of the selected gallery video.
  ```
  let predicates: dataSharePredicates.DataSharePredicates = new dataSharePredicates.DataSharePredicates();
  predicates.equalTo('uri', videoUrl);
  let videoFetchResult: photoAccessHelper.FetchResult<photoAccessHelper.PhotoAsset> =
    await this.phAccessHelper.getAssets({
      fetchColumns: ['width', 'height', 'orientation'],
      predicates: predicates
    });
  let photoAsset: photoAccessHelper.PhotoAsset = await videoFetchResult.getFirstObject();
  ```
3. Configure the thumbnail size based on the video resource attributes and call the **getThumbnail()** method to obtain an image in PixelMap format.
  ```
  let thumbnailSize: Size = { width: 0, height: 0 };
  if (photoAsset.get(photoAccessHelper.PhotoKeys.ORIENTATION) === 90 ||
    photoAsset.get(photoAccessHelper.PhotoKeys.ORIENTATION) === 270) {
    thumbnailSize.width = photoAsset.get(photoAccessHelper.PhotoKeys.HEIGHT) as number;
    thumbnailSize.height = photoAsset.get(photoAccessHelper.PhotoKeys.WIDTH) as number;
  } else {
    thumbnailSize.width = photoAsset.get(photoAccessHelper.PhotoKeys.WIDTH) as number;
    thumbnailSize.height = photoAsset.get(photoAccessHelper.PhotoKeys.HEIGHT) as number;
  }
  return photoAsset.getThumbnail(thumbnailSize);
  ```

To use **getAsset()** and **getThumbnail()**, you need to apply for the restricted permission '[ohos.permission.READ_IMAGEVIDEO'](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/restricted-permissions#ohospermissionread_imagevideo). This permission is required for applications that need to clone, back up, or synchronize image or video files. You can use [getAlbums()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-photoaccesshelper#getalbums) to obtain gallery resources and then call the two methods to obtain thumbnails. Alternatively, you can use the picker method to access the specified Gallery resources and call the two methods to obtain the thumbnail without obtaining the permission. This topic uses the picker mode.

#### Effect

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/tAwdhLTgQuW1espi-gTfLw/en-us_image_0000002828549991.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=0CC56AEF6BF4C71B0BF5591B21913711DE7F5260CF9F00FBC18C9BC1BA34FC99)

#### Selecting a Video Frame as the Thumbnail

#### How to Implement

In HarmonyOS, the [AVImageGenerator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avimagegenerator) class is used to obtain video thumbnails by enabling the selection of a frame at a specific time within the video to serve as the thumbnail. The following example describes the scenario of selecting a thumbnail for a video stored in the gallery.

#### How to Develop

1. Launch the Gallery picker to select a video and obtain the file descriptor for the resource.
  ```
  async imageGeneratorGetThumbnail() {
    this.photoUtils.selectVideo().then(async (result: string) => {
      // ...
      this.fileAlbum = fileIo.openSync(result, fileIo.OpenMode.READ_ONLY);
      this.avFileDescriptor = { fd: this.fileAlbum.fd };
      // ...
    }).catch((error: BusinessError) => {
      hilog.error(0x0000, TAG,
        `Invoke imageGeneratorGetThumbnail failed!, error code: ${error.code}, message: ${error.message}`);
    })
  }
  ```
2. Obtain video metadata based on the file descriptor.
  ```
  async getVideoData(avFileDescriptor: media.AVFileDescriptor): Promise<VideoSizeData> {
    let videoSize: VideoSizeData = new VideoSizeData();
    try {
      let avMetaDataExtractor: media.AVMetadataExtractor = await media.createAVMetadataExtractor();
      avMetaDataExtractor.fdSrc = avFileDescriptor;
      let metadata = await avMetaDataExtractor.fetchMetadata();
      videoSize.photoSize.width = parseInt(metadata.videoWidth as string);
      videoSize.photoSize.height = parseInt(metadata.videoHeight as string);
      if (metadata.duration) {
        videoSize.totalTime = parseInt(metadata.duration);
      }
      avMetaDataExtractor.release();
    } catch (error) {
      hilog.error(0x0000, TAG, `getVideoData catch error, code: ${error.code}, message: ${error.message}`);
    }
    return videoSize;
  }
  ```
3. Create an AVImageGenerator.
  ```
  this.avImageGenerator = await media.createAVImageGenerator();
  if (this.avImageGenerator) {
    this.avImageGenerator.fdSrc = this.avFileDescriptor;
  } else {
    hilog.error(0X0000, TAG, 'Create AVImageGenerator failed!');
    return;
  }
  ```
4. Use [fetchFrameByTime()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avimagegenerator#fetchframebytime12-1) to obtain the thumbnail at a specified time. The returned image is in PixelMap format.
  ```
  async fetchFrameByTime(time: number) {
    this.pixelMap = await this.avImageGenerator?.fetchFrameByTime(time,
      media.AVImageQueryOptions.AV_IMAGE_QUERY_CLOSEST_SYNC, this.videoSize.photoSize).catch((error: BusinessError)=>{
      hilog.error(0x0000, TAG, `release catch error, code: ${error.code}, message: ${error.message}`);
      return undefined;
    });
  }
  ```

#### Effect

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/05/v3/qo98GesNRRWSnZPW1QHS2g/en-us_image_0000002828669919.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C5FB1660BFC3A29345C8BA4A2C72E6A6194F6A1B7D673CA48F50CC4B27CC57D)

#### FAQs

#### How do I obtain the thumbnail of an online video?

You are advised to use the new API [setUrlSource()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avmetadataextractor#seturlsource20) in API version 20. Call this API in the [AVMetadataExtractor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avmetadataextractor) instance to obtain the data source corresponding to the URL of the online video, and then call the [fetchFrameByTime()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avmetadataextractor#fetchframebytime20) API to obtain the thumbnail of the online video.

#### Sample Code

- Obtaining Video Thumbnails Using System Capabilities
