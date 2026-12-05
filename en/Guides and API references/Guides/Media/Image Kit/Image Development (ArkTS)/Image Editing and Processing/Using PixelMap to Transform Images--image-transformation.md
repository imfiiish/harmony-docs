---
title: "Using PixelMap to Transform Images"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-transformation
fileName: image-transformation
lang: en
section: "Guides and API references > Guides > Media > Image Kit > Image Development (ArkTS) > Image Editing and Processing"
updated: "2026-12-02 11:47:54"
---
# Using PixelMap to Transform Images

Image processing refers to a series of operations performed on the PixelMap, such as obtaining image information, cropping, scaling, translating, rotating, flipping, setting opacity, and reading and writing pixel data. These operations can be classified into image transformation and [PixelMap operation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-pixelmap-operation). This topic describes the image transformation operations that you can perform.

#### How to Develop

For details about the APIs related to image transformation, see [Interface (PixelMap)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap).

1. Complete [image decoding](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-decoding) and obtain a PixelMap object.
2. Obtain image information.
  ```
  // Obtain the image size.
  await this.pixelMap.getImageInfo().then((info: image.ImageInfo) => {
    this.imageInfo = info;
    Logger.info('Image width: ', info.size.width.toString());
    Logger.info('Image height: ', info.size.height.toString());
  }).catch((err: BusinessError) => {
    Logger.error('Failed to obtain the image pixel map information. The error is: ', String(err));
  });
  ```
3. Perform image transformation.
  Original image:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/7YttKMDBRgCQe4hcSPqgMw/en-us_image_0000002800270006.jpeg?HW-CC-KV=V1&HW-CC-Date=20261205T130449Z&HW-CC-Expire=31536000000&HW-CC-Sign=7EA3D04E18CA57790D513FC627407C7979A294798F149E4D85BDB4B70F35A990)
  - Crop the image.
    ```
    const imageInfo = this.pixelMap.getImageInfoSync();
    const cropWidth = Math.min(400, imageInfo.size.width); // Prevent the crop area from exceeding the bounds when the original image width is less than 400.
    const cropHeight = Math.min(400, imageInfo.size.height); // Prevent the crop area from exceeding the bounds when the original image height is less than 400.
    // x: x-axis coordinate of the start point for cropping (0).
    // y: y-axis coordinate of the start point for cropping (0).
    // width: When the original image width is not less than 400, the crop width is 400, and the direction is from left to right (the cropped image width is 400).
    // height: When the original image height is not less than 400, the crop height is 400, and the direction is from top to bottom (the cropped image height is 400).
    this.pixelMap.crop({ x: 0, y: 0, size: { width: cropWidth, height: cropHeight } }).then(() => {
      // ...
    });
    ```
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/t-C90j3tSZKs2bhG_l69DQ/en-us_image_0000002800110070.jpeg?HW-CC-KV=V1&HW-CC-Date=20261205T130449Z&HW-CC-Expire=31536000000&HW-CC-Sign=00C21D27CC412AB0B06A1DF4BDFA2242797FD3EB94243CBFFFD5443E60099AE9)
  - Scale the image.
    ```
    // The width is 0.5 times the original.
    // The height is 0.5 times the original.
    this.pixelMap.scale(0.5, 0.5).then(() => {
      // ...
    });
    ```
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/frgWWvLcTRe6-kKtEDkbQA/en-us_image_0000002828549965.jpeg?HW-CC-KV=V1&HW-CC-Date=20261205T130449Z&HW-CC-Expire=31536000000&HW-CC-Sign=3698AB0332984A0841522FA393389ED15D5E640D5F5B2C6C250724E671C3E91B)
  - Translation
    ```
    // Translate rightward by 100 pixels and downward by 100 pixels.
    this.pixelMap.translate(100, 100).then(() => {
      // ...
    });
    ```
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/T2eh8v5CSmmXXqOtKpFZuw/en-us_image_0000002828669893.jpeg?HW-CC-KV=V1&HW-CC-Date=20261205T130449Z&HW-CC-Expire=31536000000&HW-CC-Sign=C6C0E0411760DFAE1756E8B7767DA507F35859D64856035492411D9A7AB347E6)
  - Rotate the image.
    ```
    // Rotate the image clockwise by 90°.
    this.pixelMap.rotate(90).then(() => {
      // ...
    });
    ```
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/K17a910qRSi2yCFEPiz06w/en-us_image_0000002800270008.jpeg?HW-CC-KV=V1&HW-CC-Date=20261205T130449Z&HW-CC-Expire=31536000000&HW-CC-Sign=8D52D107EB62EBB296031A8F01CCF60CAAEA8667AC10E2AE11130FDCBFCACB5C)
  - Flip the image.
    ```
    // Flip the image vertically.
    this.pixelMap.flip(false, true).then(() => {
      // ...
    });
    ```
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/Z4yV3cazR9aogAlLF8FZqQ/en-us_image_0000002800110072.jpeg?HW-CC-KV=V1&HW-CC-Date=20261205T130449Z&HW-CC-Expire=31536000000&HW-CC-Sign=DC828BDBF20F07D4E27EAC466376ABB95E12149F9CFA47B6CD18E4B5BD6D9ECA)
    ```
    // Flip the image horizontally.
    this.pixelMap.flip(true, false).then(() => {
      // ...
    });
    ```
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/E8kBCSCsSzma8ZlX4csP3A/en-us_image_0000002828549967.jpeg?HW-CC-KV=V1&HW-CC-Date=20261205T130449Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4D70EFC223D69B0C1116C20DCB70E91DCAFB6A368C790314F5592A707879774)
  - Set the opacity of the image.
    ```
    // Change the opacity of all pixels to 0.5.
    this.pixelMap.opacity(0.5).then(() => {
      // ...
    });
    ```
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/u5cUf1xbTpKcKLfdCpUiSQ/en-us_image_0000002828669895.png?HW-CC-KV=V1&HW-CC-Date=20261205T130449Z&HW-CC-Expire=31536000000&HW-CC-Sign=F572B7BF23F14E81F368E89CD92587E20E4DB03CCC4D6B212CABACBE584E4704)

#### Sample Code

- Puzzle
