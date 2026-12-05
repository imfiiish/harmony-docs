---
title: "Generating a Barcode Image from a Byte Array"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scan-generatearray
fileName: scan-generatearray
lang: en
section: "Guides and API references > Guides > Media > Scan Kit > Barcode Image Generation"
updated: "2026-12-02 11:47:37"
---
# Generating a Barcode Image from a Byte Array

The barcode image generation capability can convert a byte array into a barcode image of a custom format.

#### Use Cases

The barcode image generation capability can convert a byte array into a barcode image of a custom format.

For example, you can use the capability to convert a byte array into a QR code of a transportation card.

#### Constraints

- The barcode generation capability supports phones, tablets, wearables, PCs/2-in-1 devices, TVs, and cars. Wearables are supported since API version 5.1.0(18), PCs/2-in-1 devices and TVs are supported since API version 5.1.1(19), and cars are supported since API version 26.0.1.
- If the data that Scan Kit recognizes from a barcode image generated based on a byte array is garbled characters, a dedicated decoder is required to decode the byte array. Such cases include barcode recognition of subway turnstiles.

#### Flowchart

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/Cz2ldm3hSxO5tJ9s7Jr6tw/en-us_image_0000002828550011.png?HW-CC-KV=V1&HW-CC-Date=20261205T130451Z&HW-CC-Expire=31536000000&HW-CC-Sign=1EA1BF253A6E6B528458104AF957F00A39FD7E666CBEF5A4F4A231B554B55B6B)

1. A user sends a barcode image generation request to your app and inputs required information, such as the barcode type and the width and height of the barcode image.
2. Your app calls the **createBarcode()** API of Scan Kit to start barcode image generation.
3. Scan Kit converts the input byte array into a barcode image and sends it to your app.
4. Your app sends the generated barcode image to the user.

#### API Description

Generates a barcode image from a byte array and returns the result using a promise. For details about the API, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-generatebarcode).

| API | Description |
| --- | --- |
| [createBarcode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-generatebarcode#generatebarcodecreatebarcode-2)(content: ArrayBuffer, options: [CreateOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-generatebarcode#createoptions)): Promise<image.[PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap)> | Generates a barcode image. This API returns the generated barcode image of the **image.PixelMap** type, which can be rendered as an image using the Image component. This API uses a promise to return the result asynchronously. |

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
  import { buffer } from '@kit.ArkTS';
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
              const content: string =
                '0177C10DD10F7768600202312110000063458FD14112345678FFFFD381012610b746365409210201b66636540ad0200020000000000110e617003201000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000006645fbec664358ECF657CB40693c92da';
              const contentBuffer: ArrayBuffer = buffer.from(content, 'hex').buffer; // Convert a character string that contains hexadecimal characters into an ArrayBuffer.
              const options: generateBarcode.CreateOptions = {
                scanType: scanCore.ScanType.QR_CODE,
                height: 400,
                width: 400
              };
              try {
                // Generate a barcode image. If the operation is successful, a PixelMap image is returned.
                generateBarcode.createBarcode(contentBuffer, options).then((pixelMap: image.PixelMap) => {
                  this.pixelMap = pixelMap;
                  hilog.info(0x0001, TAG, 'Succeeded in creating barcode.');
                }).catch((err: BusinessError) => {
                  hilog.error(0x0001, TAG,
                    `Failed to createBarcode by promise with options. Code: ${err.code}, message: ${err.message}`);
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

#### Emulator-based Development

This capability does not support Emulator-based development currently, and the error message "The capability is not supported on the emulator at this time." will be displayed if you attempt to perform Emulator-based development.
