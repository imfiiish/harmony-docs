---
title: "Static Map"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-static-diagram
fileName: map-static-diagram
lang: en
section: "Guides and API references > Guides > Application Services > Map Kit"
updated: "2026-12-02 11:48:23"
---
# Static Map

#### Use Cases

This section describes how to use the static map function. The static map function returns a map image. You can embed the map as an image into your app or atomic service. This function allows you to specify the requested map location and image size.

**Figure 1** Static map

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/29RVaR2gQ6WVsL-y4WxHYw/en-us_image_0000002800110522.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=C025ECCE228AA6D610136BFF838FA861DF3858E2D30577B128364D7548E5735D)

#### API Description

The following table describes static map APIs. The static map function is mainly provided by methods in the [staticMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-staticmap) namespace. For more information about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-staticmap).

| API | Description |
| --- | --- |
| [StaticMapOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-staticmap#staticmapoptions) | Static map attributes. |
| [getMapImage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-staticmap#getmapimage)(options: [StaticMapOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-staticmap#staticmapoptions)): Promise<[image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap)> | Creates a static map based on the provided parameters. |
| [getMapImage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-staticmap#getmapimage-1)(context: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context), options: [StaticMapOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-staticmap#staticmapoptions)): Promise<[image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap)> | Creates a static map based on the provided parameters. The context can be passed. |

#### Development Procedure

1. Import required modules.
  ```
  import { staticMap } from '@kit.MapKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Create static map initialization parameters. Call the [getMapImage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-staticmap#getmapimage) method to obtain a static map. The result is shown in the following figure.
  ```
  @Entry
  @Component
  struct MapStaticDiagramDemo {
    // ...
    @State image?: PixelMap = undefined;
  
    build() {
      // ...
        Column() {
          this.buildDemoUI();
        }.width('100%')
        .margin({ bottom: 48 })
        .backgroundColor(0xf2f2f2)
        .height('100%')
  
        // ...
    }
  
    @Builder
    buildDemoUI() {
      // Display the obtained static map.
      Image(this.image)
        .width('100%')
        .fitOriginalSize(false)
        .border({ width: 1 })
        .borderStyle(BorderStyle.Dashed)
        .objectFit(ImageFit.Contain)
        .height('90%')
  
      Row() {
        Button('getStaticMap')
          .fontSize(12)
          .onClick(async () => {
            // Set Markers of the static map.
            let markers: staticMap.StaticMapMarker[] = [{
              location: {
                latitude: 50,
                longitude: 126.3
              },
              font: 'statics',
              defaultIconSize: staticMap.IconSize.TINY
            }];
  
            // Set the static map drawing path.
            let path: staticMap.StaticMapPath = {
              locations: [
                {
                  latitude: 50,
                  longitude: 126
                },
                {
                  latitude: 50.3,
                  longitude: 126
                },
                {
                  latitude: 50.3,
                  longitude: 126.3
                },
                {
                  latitude: 49.7,
                  longitude: 126
                },
                {
                  latitude: 50,
                  longitude: 126
                }
              ],
              width: 3
            };
  
            // Assemble static map parameters.
            let option: staticMap.StaticMapOptions = {
              location: {
                latitude: 50,
                longitude: 126
              },
              zoom: 10,
              imageWidth: 1024,
              imageHeight: 1024,
              scale: 1,
              markers: markers,
              path: path
            };
  
            try {
              // Obtain the static map.
              this.image = await staticMap.getMapImage(option);
              console.info('Succeeded in getting image.');
            } catch (error) {
              const err: BusinessError = error as BusinessError;
              console.error(`Failed in getting image, code: ${err.code}, message: ${err.message}`);
            }
          })
      }.margin({ top: 12 })
    }
  }
  ```
  **Figure 2** Calling the getMapImage method to obtain a static map
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/4pQcWZSRRcSBFMyCjlIBlg/en-us_image_0000002828550417.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130502Z&HW-CC-Expire=31536000000&HW-CC-Sign=29D35782624B271B57CD157D8F6B4590EB7426EFAE72D68149336260F09CD2BA)
