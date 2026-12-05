---
title: "Geolocation Information Is Missing from Images"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/medialibrary-asset-hidesensitive-faq
fileName: medialibrary-asset-hidesensitive-faq
lang: en
section: "Guides and API references > Guides > Media > Media Library Kit > Media Library Kit FAQs"
updated: "2026-12-02 11:47:39"
---
# Geolocation Information Is Missing from Images

#### Symptom

After an image is opened in read-only mode, geolocation information in the image cannot be obtained during image parsing.

#### Possible Cause

To protect sensitive information in user images, [Media Library Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-overview) desensitizes images when applications read them by removing sensitive fields from the image EXIF data. As a result, geolocation information may be missing when the image is used.

Desensitization applies only to images, not videos.

#### Solution

After the app requests the [ohos.permission.MEDIA_LOCATION](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-all-user#ohospermissionmedia_location) permission, the desensitization level of the app changes to no desensitization, allowing the app to obtain all sensitive information of the image normally.

**Example**

```
import { photoAccessHelper } from '@kit.MediaLibraryKit';
import { dataSharePredicates } from '@kit.ArkData';
import { common } from '@kit.AbilityKit';
import { fileIo as fs } from '@kit.CoreFileKit';
import { image } from '@kit.ImageKit';

@Entry({ routeName : 'Scene1' })
@Component
export struct Scene1 {

  @State latitude: string = '';

  build() {
    NavDestination() {
      Column({ space: 20 }) {

        Button('example')
          .width('80%')
          .height(50)
          .fontSize(16)
          .onClick(async () => {
            let context: Context = this.getUIContext().getHostContext() as common.UIAbilityContext;
            let phAccessHelper = photoAccessHelper.getPhotoAccessHelper(context);
            this.latitude = await example(phAccessHelper, context);
          })
      }
      .width('100%')
      .height('100%')
    }
    .title('Get from Media Library')
  }
}

async function example(phAccessHelper: photoAccessHelper.PhotoAccessHelper, context: Context): Promise<string> {
  try {
    // Obtain the image URI.
    let predicates: dataSharePredicates.DataSharePredicates = new dataSharePredicates.DataSharePredicates();
    let fetchOption: photoAccessHelper.FetchOptions = {
      fetchColumns: [],
      predicates: predicates
    };
    let fetchResult: photoAccessHelper.FetchResult<photoAccessHelper.PhotoAsset> =
      await phAccessHelper.getAssets(fetchOption);
    let photoAsset: photoAccessHelper.PhotoAsset = await fetchResult.getFirstObject();
    // Open the image using the image URI.
    let file: fs.File = fs.openSync(photoAsset.uri, fs.OpenMode.READ_ONLY);
    const imageSourceObj = image.createImageSource(file.fd);
    console.info("getImagePropertySync");
    // Obtain the latitude information from the image.
    let latitude = imageSourceObj.getImagePropertySync(image.PropertyKey.GPS_LATITUDE);
    return latitude;
  } catch (err) {
    console.error(`get latitude failed with error: ${err.code}, ${err.message}`);
    return `get latitude failed with error: ${err.code}, ${err.message}`;
  }
}
```

#### Appendix

For details about geolocation fields and how to use them, see [PropertyKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-e#propertykey7) in Image Kit.

| Name | Value | Description |
| --- | --- | --- |
| GPS_LATITUDE | GPSLatitude | Image latitude. |
| GPS_LONGITUDE | GPSLongitude | Image longitude. |
| GPS_TIME_STAMP | GPSTimeStamp | GPS timestamp. |
| GPS_DATE_STAMP | GPSDateStamp | GPS date stamp. |
| GPS_ALTITUDE | GPSAltitude | Altitude based on **GPSAltitudeRef**. |
| GPS_VERSION_ID | GPSVersionID | GPS information version. |
