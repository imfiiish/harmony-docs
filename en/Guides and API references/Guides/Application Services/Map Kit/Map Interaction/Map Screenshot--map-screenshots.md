---
title: "Map Screenshot"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-screenshots
fileName: map-screenshots
lang: en
section: "Guides and API references > Guides > Application Services > Map Kit > Map Interaction"
updated: "2026-12-02 11:49:12"
---
# Map Screenshot

This section describes how to implement the map screenshot function.

A map screenshot is a captured image of the visible region on a map, including map elements, overlays, and logos. The map screenshot function is applicable to scenarios where the current map state needs to be saved as an image, such as sharing the current location, generating a navigation route map, and recording map content from a specific perspective. This function helps you quickly implement visualized output of map content, improving user experience.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/hph_D9SCSFmRNnzcStt5Qg/en-us_image_0000002800110498.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=88545CACB41FDFCFA3EB7D7E89212DF44E6A34DC3FFE89A9ABD9ABE4BCC9DEBF)

#### API Description

The following table describes the map screenshot API, which is provided by [snapshot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#snapshot). For more information about the API, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#snapshot).

| API | Description |
| --- | --- |
| [snapshot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#snapshot)(): Promise<[image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap)> | Takes map screenshots. |

#### Development Procedure

1. Import required modules.
  ```
  import { MapComponent, mapCommon, map } from '@kit.MapKit';
  import { AsyncCallback } from '@kit.BasicServicesKit';
  import { image } from '@kit.ImageKit';
  ```
2. Call the [snapshot](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-map-mapcomponentcontroller#snapshot) method to take a screenshot of the current map screen.
  ```
  @Entry
  @Component
  struct MapScreenshotsDemo {
    // ...
    private mapOptions?: mapCommon.MapOptions;
    private mapController?: map.MapComponentController;
    private callback?: AsyncCallback<map.MapComponentController>;
    @State image?: image.PixelMap = undefined;
  
    aboutToAppear(): void {
      // Map initialization parameters used to set the coordinates of the map center point and zoom level.
      this.mapOptions = {
        position: {
          target: {
            latitude: 39.9,
            longitude: 116.4
          },
          zoom: 10
        }
      };
  
      // Map initialization callback.
      this.callback = async (err, mapController) => {
        if (!err) {
          // Obtain the controller class of the map to operate the map.
          this.mapController = mapController;
        } else {
          console.error(`Failed to initialize the map. Code: ${err.code}; message: ${err.message}`);
        }
      };
    }
  
    build() {
      // ...
        Stack() {
          Column() {
            MapComponent({ mapOptions: this.mapOptions, mapCallback: this.callback })
              .width('100%')
              .height('50%');
  
            Scroll(new Scroller()) {
              Column() {
                Image(this.image)
                  .objectFit(ImageFit.Auto)
                  .border({ width: 1, color: Color.Red }).width('100%')
                Button('Get Screenshot')
                  .margin({ left: 10 })
                  .fontSize(12)
                  .onClick(async () => {
                    if (this.mapController) {
                      // Obtain the screenshot.
                      let pixelMap = await this.mapController.snapshot();
                      this.image = pixelMap;
                    }
                  });
              }
            }.width('70%').height('50%')
          }.width('100%')
        }.height('100%')
  
        // ...
    }
  }
  ```
