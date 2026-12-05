---
title: "Recognizing Barcodes in Image Data"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scan-decodeimage
fileName: scan-decodeimage
lang: en
section: "Guides and API references > Guides > Media > Scan Kit > Recognizing Barcodes in an Image"
updated: "2026-12-02 11:47:37"
---
# Recognizing Barcodes in Image Data

The image-based barcode recognition capability can scan and recognize a barcode image from NV21 pixel-format images to retrieve information.

#### Use Cases

This capability can recognize 1D codes, QR codes, and multifunctional codes from NV21 pixel-format images and retrieve information such as the code type, value, position information, and expected image zoom ratio. It can be used to recognize one or multiple barcodes, such as 1D codes and payment codes, on an image.

#### Flowchart

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/geAnSvCxTX2d1HfH3wrdSQ/en-us_image_0000002800270050.png?HW-CC-KV=V1&HW-CC-Date=20261205T130451Z&HW-CC-Expire=31536000000&HW-CC-Sign=15C30CF4C9FDF5D35F7B8E9A7D35A3AEB89950540CE6A5265465FFBAC4479CCC)

1. A user sends a barcode recognition request to your app.
2. Your app calls [Camera Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-overview) to start the camera and obtain the preview stream data.
3. Your app calls the **decodeImage()** API of Scan Kit to recognize the barcode image.
4. Scan Kit returns the barcode recognition result.
5. Your app sends the barcode recognition result to the user.

#### API Description

Scan Kit provides an API for recognizing a barcode image in the passed image data and returns the recognition result using a promise. For details about the APIs, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-imagedecode).

| API | Description |
| --- | --- |
| [decodeImage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-imagedecode#detectbarcodedecodeimage)(image: [ByteImage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-imagedecode#byteimage), options?: scanBarcode.[ScanOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-scanbarcode-api#scanoptions)): Promise<[DetectResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-imagedecode#detectresult)> | Starts image-based barcode scanning. This API uses **ByteImage** to pass the image data and a promise to return the recognition result asynchronously. |

#### Development Procedure

The image-based barcode recognition capability can recognize 1D codes, QR codes, and multifunctional codes from NV21 pixel-format images and return information such as the code type, value, position information (coordinates of the upper left and lower right corners of the minimum bounding rectangle of a barcode image, and coordinates of four corner points of the QR code), and expected image zoom ratio.

To make it easier for you to integrate the capability, a detailed [sample project](https://gitcode.com/HarmonyOS_Samples/scankit-samplecode-clientdemo-arkts) is provided for your reference.

The following describes how to call the **decodeImage()** API to obtain barcode image information.

1. Import the image-based barcode scanning API module and other relevant API modules. This API module provides parameters and methods for recognizing barcodes in images.
  ```
  import { detectBarcode, scanBarcode, scanCore } from '@kit.ScanKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { camera } from '@kit.CameraKit';
  import { image } from '@kit.ImageKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Call Camera Kit to start the camera to implement [dual-channel preview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-dual-channel-preview).
3. Obtain preview image data in real time through the **ImageReceiver** object (for details, please refer to [dual-channel preview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/camera-dual-channel-preview) capability) and call the **decodeImage()** API to parse the image data. Release the image data after the recognition is complete.
  ```
  const TAG: string = 'Scan Kit Sample DetectImageData';
  
  // Obtain imgComponent and the preview stream width and height from the ImageReceiver object.
  export function decodeImageBuffer(imgComponent: image.Component, width: number, height: number) {
    const stride: number = imgComponent.rowStride;
    let imgByteBuffer: ArrayBuffer = imgComponent.byteBuffer;
  
    // The width of the image data is inconsistent with the stride.
    if (stride !== width) {
      // Remove the stride data from **imgComponent.byteBuffer** to obtain a new buffer by means of copy
      const dstBufferSize: number = width * height * 1.5;
      const dstArr = new Uint8Array(dstBufferSize);
      for (let j = 0; j < height * 1.5; j++) {
        const srcBuf = new Uint8Array(imgByteBuffer, j * stride, width);
        dstArr.set(srcBuf, j * width);
      }
      imgByteBuffer = dstArr.buffer as ArrayBuffer;
    }
  
    const byteImg: detectBarcode.ByteImage = {
      byteBuffer: imgByteBuffer,
      width: width,
      height: height,
      format: detectBarcode.ImageFormat.NV21
    };
    const options: scanBarcode.ScanOptions = {
      scanTypes: [scanCore.ScanType.ALL],
      enableMultiMode: true,
      enableAlbum: false
    };
    try {
      detectBarcode.decodeImage(byteImg, options).then((data: detectBarcode.DetectResult) => {
        hilog.info(0x0001, TAG,
          `Succeeded in getting DetectResult by promise with options, result length: ${data.scanResults.length}, zoomValue: ${data.zoomValue}`);
      }).catch((err: BusinessError) => {
        hilog.error(0x0001, TAG,
          `Failed to get DetectResult by promise with options. Code: ${err.code}, message: ${err.message}`);
      });
    } catch (err) {
      hilog.error(0x0001, TAG, `Failed to detectBarcode. Code: ${err.code}, message: ${err.message}`);
    }
  }
  ```
4. Process the data in **cornerPoints** returned in [DetectResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-imagedecode#detectresult) as follows:
  - Since the screen's orientation differs from the camera sensor's orientation, the coordinates of the four corner points in **cornerPoints** need to be converted into the coordinate system that aligns with the screen's orientation. The conversion logic for the four corner points is as follows (assuming the camera preview stream resolution is 1080 x 1920 px):
    - Lower right corner (x, y): (1080 - cornerPoints[0].y, cornerPoints[0].x)
    - Lower left corner (x, y): (1080 - cornerPoints[1].y, cornerPoints[1].x)
    - Upper left corner (x, y): (1080 - cornerPoints[2].y, cornerPoints[2].x)
    - Upper right corner (x, y): (1080 - cornerPoints[3].y, cornerPoints[3].x)
  - When there's a mismatch between the camera preview stream's resolution and XComponent's dimensions, the coordinates of the four points in **cornerPoints** need to be converted based on the zoom ratio. For example, if the camera preview stream's resolution is 1080 x 1920 and the dimensions of XComponent are represented as **width** x **height**, the zoom ratio would be **width**/1080. In this case, the converted coordinates would be (x x **Ratio**, y x **Ratio**).

#### Emulator-based Development

This capability does not support Emulator-based development currently, and the error message "The capability is not supported on the emulator at this time." will be displayed if you attempt to perform Emulator-based development.
