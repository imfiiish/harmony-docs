---
title: "Using ImagePacker to Encode Images"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-encoding
fileName: image-encoding
lang: en
section: "Guides and API references > Guides > Media > Image Kit > Image Development (ArkTS) > Image Encoding"
updated: "2026-12-02 11:47:54"
---
# Using ImagePacker to Encode Images

Image encoding refers to the process of compressing a PixelMap into different image file formats for the purpose of saving and transferring.

[PackToData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-imagepacker#packtodata13-1) and [PackToFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-imagepacker#packtofile11-2) can be used to encode a [PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) into JPEG, WebP, PNG, HEIC, and TIFF formats.

Starting from API version 18, you can use [PackToDataFromPixelmapSequence](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-imagepacker#packtodatafrompixelmapsequence18) and [PackToFileFromPixelmapSequence](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-imagepacker#packtofilefrompixelmapsequence18) to encode multiple PixelMaps into the GIF format.

Starting from API version 26.0.0, [PackBinaryImageToTiffFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-imagepacker#packbinaryimagetotifffile) and [PackBinaryImageToTiffData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-imagepacker#packbinaryimagetotiffdata) can be used to encode binary image data into TIFF format.

#### How to Develop

For details about image encoding APIs, see [ImagePacker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-imagepacker).

#### Encoding Images into File Streams

1. Import the required modules.
  ```
  // Import related modules.
  import { image } from '@kit.ImageKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { common } from '@kit.AbilityKit';
  import { fileIo } from '@kit.CoreFileKit';
  import { resourceManager } from '@kit.LocalizationKit';
  ```
2. Set the encoding options [PackingOption](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-i#packingoption).
  2.1 This example encodes an image in JPEG format. The target encoding format follows the MIME standard, so PackingOption.format must be set to image/jpeg, and the encoded file extension can be .jpg or .jpeg.
  ```
  // The default quality value is 0, and a value no less than 80 is recommended. In this example, it is uniformly set to 90 to balance image quality and file size.
  let packOpts : image.PackingOption = { format: 'image/jpeg', quality: 90 };
  ```
  2.2 When the image source is HDR and you want to encode it as an HDR image file, you must additionally configure desiredDynamicRange.
  ```
  // If the resource is HDR and the device supports HDR encoding, the content is encoded as HDR (requires the resource to be HDR and the device to support HDR encoding; JPEG format is supported).
  packOpts.desiredDynamicRange = image.PackingDynamicRange.AUTO;
  ```
3. Encapsulate a function that accepts an imageSource or pixelMap. Use [packToData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-imagepacker#packtodata13) to encode the image into an ArrayBuffer, or [packToFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-imagepacker#packtofile11) to encode the image into a file.
  Before encoding, obtain an imageSource or pixelMap first. For details, see [Using ImageSource to Decode Images](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-decoding).
  - Define copyData to obtain the encoded file stream for subsequent saving as an image or decoding for display.
    ```
    let copyData: ArrayBuffer = new ArrayBuffer(0);
    ```
  - Encode a pixelMap to an ArrayBuffer.
    ```
    async function packToDataFromPixelMap(pixelMap : image.PixelMap) {
      const imagePackerApi = image.createImagePacker();
      // The default value of quality is 0, and a value no lower than 80 is recommended. In this example, quality is uniformly set to 90 to balance image quality and file size.
      let packOpts : image.PackingOption = { format: 'image/jpeg', quality: 90 };
      // If the resource itself is HDR and the device supports HDR encoding, the content is encoded as HDR (the resource must be HDR, the device must support HDR encoding, and the JPEG format is supported).
      packOpts.desiredDynamicRange = image.PackingDynamicRange.AUTO;
      try{
        let data = await imagePackerApi.packToData(pixelMap, packOpts);
        // data is the file stream obtained from encoding. Write it to a file to save an image.
        copyData = new ArrayBuffer(0);
        copyData = data;
      } catch (error) {
        console.error('Failed to pack the pixelMap to data. And the error is: ' + error);
      }
    }
    ```
  - Encode an imageSource to an ArrayBuffer.
    ```
    async function packToDataFromImageSource(imageSource : image.ImageSource) {
      const imagePackerApi = image.createImagePacker();
      // The default value of quality is 0. It is recommended to set it to no less than 80. In this example, it is uniformly set to 90 to balance image quality and file size.
      let packOpts : image.PackingOption = { format: 'image/jpeg', quality: 90 };
      try {
        let data = await imagePackerApi.packToData(imageSource, packOpts);
        // data is the file stream obtained from encoding. Write it to a file to save an image.
        copyData = new ArrayBuffer(0);
        copyData = data;
      } catch (error) {
        console.error('Failed to pack the imageSource to data. And the error is: ' + error);
      }
    }
    ```
  - Encode a pixelMap to a file.
    ```
    async function packToFileFromPixelMap(context : Context, pixelMap : image.PixelMap) {
      const imagePackerApi = image.createImagePacker();
      // The default value of quality is 0, and a value no lower than 80 is recommended. In this example, it is uniformly set to 90 to balance image quality and file size.
      let packOpts : image.PackingOption = { format: 'image/jpeg', quality: 90 };
      const path : string = context.cacheDir + '/pixel_map.jpg';
      let file: fileIo.File | undefined = undefined;
      try {
        file = fileIo.openSync(path, fileIo.OpenMode.CREATE | fileIo.OpenMode.READ_WRITE);
        await imagePackerApi.packToFile(pixelMap, file.fd, packOpts);
      } catch (error) {
        console.error('Failed to pack the pixelMap to file. And the error is: ' + error);
      } finally {
        if (file) {
          fileIo.closeSync(file.fd);
        }
      }
    }
    ```
  - Encode an imageSource to a file.
    ```
    async function packToFileFromImageSource(context : Context, imageSource : image.ImageSource) {
      const imagePackerApi = image.createImagePacker();
      // The default value of quality is 0, and a value no lower than 80 is recommended. In this example, quality is uniformly set to 90 to balance image quality and file size.
      let packOpts : image.PackingOption = { format: 'image/jpeg', quality: 90 };
      const filePath : string = context.cacheDir + '/image_source.jpg';
      let file: fileIo.File | undefined = undefined;
      try {
        file = fileIo.openSync(filePath, fileIo.OpenMode.CREATE | fileIo.OpenMode.READ_WRITE);
        await imagePackerApi.packToFile(imageSource, file.fd, packOpts);
      } catch (error) {
        console.error('Failed to pack the imageSource to file. And the error is: ' + error);
      } finally {
        if (file) {
          fileIo.closeSync(file.fd);
        }
      }
    }
    ```
4. Save the image to the gallery.

After encoding the image to an ArrayBuffer or file, you can use the relevant APIs of [Media Library Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-overview) to [save media library resources](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-savebutton) to the gallery.

#### Sample Code

- Image Compression
