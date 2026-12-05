---
title: "Generating a Barcode Image from Text"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scan-barcodegenerate
fileName: scan-barcodegenerate
lang: en
section: "Guides and API references > Guides > Media > Scan Kit > Barcode Image Generation"
updated: "2026-12-02 11:47:32"
---
# Generating a Barcode Image from Text

The barcode image generation capability can convert a string into a barcode image of a custom format.

#### Use Cases

This capability can convert a string into a 1D code or 2D code of a custom format.

You can use this capability to convert a string into a contact barcode or a phone clone barcode, for example, converting string "HUAWEI" into a barcode.

#### Constraints

The barcode generation capability supports phones, tablets, wearables, PCs/2-in-1 devices, TVs, and cars. Wearables are supported since API version 5.1.0(18), PCs/2-in-1 devices and TVs are supported since API version 5.1.1(19), and cars are supported since API version 26.0.1.

#### Flowchart

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8/v3/3spfME8ASXi2_WnxUpFDyA/en-us_image_0000002800110114.png?HW-CC-KV=V1&HW-CC-Date=20261205T130451Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D139F6611DC7A9EA71C392236CC06485567916AD5AF3112050F217BF5845E5D)

1. A user sends a barcode image generation request to your app and inputs required information, such as the barcode type and the width and height of the barcode image.
2. Your app calls the **createBarcode()** API of Scan Kit to start barcode image generation.
3. Scan Kit converts the input string into a barcode image of the specified format and sends the generated barcode image to your atomic service.
4. Your app sends the generated barcode image to the user.

#### API Description

The APIs use either a callback or promise to return the result. The table below lists the APIs using a callback and those using a promise. The APIs that use a callback provide the same functions as their counterparts that use a promise. For details about the API, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-generatebarcode).

| API | Description |
| --- | --- |
| [createBarcode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-generatebarcode#generatebarcodecreatebarcode)(content: string, options: [CreateOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-generatebarcode#createoptions)): Promise<image.[PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap)> | Generates a barcode image. This API returns the generated barcode image of the **image.PixelMap** type, which can be rendered as an image using the Image component. This API uses a promise to return the result asynchronously. |
| [createBarcode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-generatebarcode#generatebarcodecreatebarcode-1)(content: string, options: CreateOptions, callback: AsyncCallback<image.PixelMap>): void | Generates a barcode image. This API returns the generated barcode image of the **image.PixelMap** type, which can be rendered as an image using the Image component. This API uses a callback to return the result asynchronously. |

#### Development Procedure

The barcode image generation capability directly generates the required barcode image based on fixed parameters and optional parameters that are passed.

To make it easier for you to integrate the capability, a detailed [sample project](https://gitcode.com/HarmonyOS_Samples/scankit-samplecode-clientdemo-arkts) is provided for your reference.

The following describes how to call the **createBarcode()** API to generate a barcode image:

1. Import the barcode image generation API module. This module provides parameters and methods for generating a barcode image.
  ```
  // Import the image and error code modules required for generating a barcode image.
  import { scanCore, generateBarcode } from '@kit.ScanKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { image } from '@kit.ImageKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Call the **createBarcode()** API to generate a barcode image.
  - Obtain the generated barcode image using a promise.
    ```
    const TAG: string = 'Scan Kit Sample GenerateBarcode';
    
    @Entry
    @Component
    struct Index {
      @State pixelMap: image.PixelMap | undefined = undefined;
    
      build() {
        Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
          Button('generateBarcode')
            .backgroundColor($r('sys.color.ohos_id_color_button_normal'))
            .fontColor($r('sys.color.ohos_id_color_text_primary_activated'))
            .align(Alignment.Center)
            .type(ButtonType.Capsule)
            .width('90%')
            .margin({ bottom: 12 })
            .onClick(() => {
              // Set parameters for generating a barcode image, for example, a QR code image.
              const content: string = 'huawei';
              const options: generateBarcode.CreateOptions = {
                scanType: scanCore.ScanType.QR_CODE,
                height: 400,
                width: 400
              };
              try {
                // Generate a barcode image. If the operation is successful, a PixelMap image is returned.
                generateBarcode.createBarcode(content, options).then((pixelMap: image.PixelMap) => {
                  this.pixelMap = pixelMap;
                  hilog.info(0x0001, TAG, 'Succeeded in creating barcode.');
                }).catch((err: BusinessError) => {
                  hilog.error(0x0001, TAG,
                    `Failed to get PixelMap by promise with options. Code: ${err.code}, message: ${err.message}`);
                });
              } catch (err) {
                hilog.error(0x0001, TAG,
                  `Failed to createBarcode by promise with options. Code: ${err.code}, message: ${err.message}`);
              }
            })
          // Display the obtained barcode image.
          if (this.pixelMap) {
            Image(this.pixelMap).width(300).height(300).objectFit(ImageFit.Contain)
          }
        }
        .width('100%')
        .height('100%')
      }
    }
    ```
  - Obtain the generated barcode image using a callback.
    ```
    const TAG: string = 'Scan Kit Sample GenerateBarcode';
    
    @Entry
    @Component
    struct Index {
      @State pixelMap: image.PixelMap | undefined = undefined;
    
      build() {
        Flex({ direction: FlexDirection.Column, alignItems: ItemAlign.Center, justifyContent: FlexAlign.Center }) {
          Button('generateBarcode')
            .backgroundColor($r('sys.color.ohos_id_color_button_normal'))
            .fontColor($r('sys.color.ohos_id_color_text_primary_activated'))
            .align(Alignment.Center)
            .type(ButtonType.Capsule)
            .width('90%')
            .margin({ bottom: 12 })
            .onClick(() => {
              // Set parameters for generating a barcode image, for example, a QR code image.
              const content: string = 'huawei';
              const options: generateBarcode.CreateOptions = {
                scanType: scanCore.ScanType.QR_CODE,
                height: 400,
                width: 400
              };
              try {
                // Generate a barcode image. If the operation is successful, a PixelMap image is returned.
                generateBarcode.createBarcode(content, options, (err: BusinessError, pixelMap: image.PixelMap) => {
                  if (err) {
                    hilog.error(0x0001, TAG,
                      `Failed to get PixelMap by callback with options. Code: ${err.code}, message: ${err.message}`);
                    return;
                  }
                  this.pixelMap = pixelMap;
                  hilog.info(0x0001, TAG, 'Succeeded in creating barcode.');
                });
              } catch (err) {
                hilog.error(0x0001, TAG,
                  `Failed to createBarcode by callback with options. Code: ${err.code}, message: ${err.message}`);
              }
            })
          // Display the obtained barcode image.
          if (this.pixelMap) {
            Image(this.pixelMap).width(300).height(300).objectFit(ImageFit.Contain)
          }
        }
        .width('100%')
        .height('100%')
      }
    }
    ```

#### Emulator-based Development

This capability does not support Emulator-based development currently, and the error message "The capability is not supported on the emulator at this time." will be displayed if you attempt to perform Emulator-based development.
