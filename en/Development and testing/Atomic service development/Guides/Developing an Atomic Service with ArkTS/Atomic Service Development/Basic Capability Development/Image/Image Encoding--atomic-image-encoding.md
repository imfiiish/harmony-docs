---
title: "Image Encoding"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-image-encoding
fileName: atomic-image-encoding
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Basic Capability Development > Image"
updated: "2026-11-19 02:50:19"
---
# Image Encoding

Image encoding refers to the process of encoding a pixel map into an archived image in different formats (only in JPEG, WebP, and PNG currently) for subsequent processing, such as storage and transmission.

#### How to Develop

1. Create an **ImagePacker** object.
  ```
  // Import the required module.
  import image from '@ohos.multimedia.image';
  const imagePackerApi = image.createImagePacker();
  ```
2. Set the encoding output stream and encoding parameters.
  **format** indicates the image encoding format, and **quality** indicates the image quality. The value ranges from 0 to 100, and the value 100 indicates the optimal quality.
  ```
  let packOpts : image.PackingOption = { format:"image/jpeg", quality:98 };
  ```
3. Create a **PixelMap** object or an **ImageSource** object.
4. Encode the image and save the encoded image.
  Method 1: Use **PixelMap** for encoding.
  ```
  import {BusinessError} from '@ohos.base'
  imagePackerApi.packToData(pixelMap, packOpts).then( (data : ArrayBuffer) => {
      // data is the file stream obtained after packing. You can write the file and save it to obtain an image.
  }).catch((error : BusinessError) => {
      console.error('Failed to pack the image. And the error is: ' + error);
  })
  ```
  Method 2: Use **ImageSource** for encoding.
  ```
  import {BusinessError} from '@ohos.base'
  imagePackerApi.packToData(imageSource, packOpts).then( (data : ArrayBuffer) => {
      // data is the file stream obtained after packing. You can write the file and save it to obtain an image.
  }).catch((error : BusinessError) => {
      console.error('Failed to pack the image. And the error is: ' + error);
  });
  ```
