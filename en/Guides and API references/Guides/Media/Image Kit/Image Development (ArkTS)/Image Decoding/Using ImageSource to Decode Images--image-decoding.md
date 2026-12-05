---
title: "Using ImageSource to Decode Images"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-decoding
fileName: image-decoding
lang: en
section: "Guides and API references > Guides > Media > Image Kit > Image Development (ArkTS) > Image Decoding"
updated: "2026-12-02 11:47:54"
---
# Using ImageSource to Decode Images

When an application needs to read image content, display an image, or process an image by scaling or cropping it, you can use [ImageSource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-imagesource) to decode the image. An application can create an ImageSource instance by using the image path in the application sandbox, a file descriptor, or a buffer, and decode the image into a PixelMap.

The decoded PixelMap can be used for image display, image processing, editing, and other scenarios. You can also set the image size, decoding region, and output pixel format during decoding to meet different service requirements.

#### Supported Image Formats for Decoding

The following image file formats are supported: JPEG, PNG, GIF, WebP, BMP, SVG, ICO, DNG, HEIC, TIFF23+, HEIFS23+, and WBMP23+.

AVIF and AVIS are supported since API version 26.0.0.

The decoding capabilities of some formats depend on device hardware. Before calling the decoding APIs, you are advised to call [image.getImageSourceSupportedFormats](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-f#imagegetimagesourcesupportedformats20) to dynamically query the decoding capabilities of the current device.

Since API version 22, preview images embedded in CR2, CR3, ARW, NEF, RAF, NRW, ORF, RW2, PEF, and SRW images captured by professional cameras can be decoded. The preview images are usually in JPEG format. This decoding capability is independent of the device type.

#### Setting the Output Pixel Format for Decoding

The pixel format for image decoding refers to the data storage format used after an image is decoded into a PixelMap. When you use [createPixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-imagesource#createpixelmap7) or [createPixelMapUsingAllocator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-imagesource#createpixelmapusingallocator15) to decode an image, you can set desiredPixelFormat in [DecodingOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-i#decodingoptions7) to specify the expected output pixel format [PixelMapFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-e#pixelmapformat7).

Different pixel formats vary in memory usage, transparency support, and subsequent display and image processing scenarios. Set desiredPixelFormat when your application needs to control the decoded image data format.

The actually supported format combinations depend on the input image format, image characteristics, dynamic range, and device capabilities. After decoding is complete, you can call [getImageInfoSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap#getimageinfosync12) to obtain ImageInfo.pixelFormat and check the actual output pixel format.

The following table lists the target pixel formats (desiredPixelFormat) supported by different image formats.

| Input image format | Supported target pixel formats |
| --- | --- |
| JPEG, BMP, DNG, HEIC, WBMP, HEIFS, AVIF, AVIS | RGB_565, RGBA_8888, BGRA_8888, NV21, NV12, ASTC_4x4 |
| PNG, GIF, WebP, ICO | RGB_565 (for images without an alpha channel), RGBA_8888, BGRA_8888, NV21, NV12, ASTC_4x4 |
| TIFF, SVG | RGBA_8888, BGRA_8888, ASTC_4x4 |

- If desiredPixelFormat is set to UNKNOWN, the default output pixel format is RGBA_8888.
- For PNG, GIF, ICO, and WebP images, if desiredPixelFormat is set to RGB_565, only images without an alpha channel can be decoded. Decoding fails for images with an alpha channel.
- The ARGB_8888 and RGBA_F16 pixel formats are not supported for decoding. For JPEG, BMP, DNG, HEIC, WBMP, HEIFS, AVIF, AVIS, PNG, GIF, WebP, and ICO images, if desiredPixelFormat is set to ARGB_8888 or RGBA_F16, the output pixel format is RGBA_8888.
- When both desiredPixelFormat and desiredDynamicRange are set, the former specifies the expected output pixel format, and the latter specifies the dynamic range after decoding. To meet SDR or HDR decoding requirements, the actual output pixel format of the PixelMap may be different from desiredPixelFormat. You are advised to call [getImageInfoSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap#getimageinfosync12) to obtain ImageInfo.pixelFormat and check the actual output pixel format.

#### How to Develop

For details about the APIs related to image decoding, see [ImageSource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-imagesource).

1. Import the image module.
  ```
  // Import the required modules.
  import { image } from '@kit.ImageKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { common } from '@kit.AbilityKit';
  import { fileIo } from '@kit.CoreFileKit';
  import { resourceManager } from '@kit.LocalizationKit';
  ```
2. (Optional) Query device decoding capabilities.
  The decoding capabilities of some image formats depend on device hardware. Before decoding an image, you can query the list of decoding formats supported by the device:
  ```
  // Obtain the list of decoding formats supported by the current device.
  export function getSupportedFormats(): string[] {
    let formats = image.getImageSourceSupportedFormats();
    console.info('Supported formats: ' + formats);
    return formats;
  }
  
  // Check whether decoding is supported for the specified format.
  export function isFormatSupported(format: string): boolean {
    let formats = image.getImageSourceSupportedFormats();
    return formats.includes(format);
  }
  ```
3. Obtain an image.
  - Method 1: Directly obtain the image through the sandbox path. This method applies only to images in the application sandbox path. For details about how to obtain the sandbox path, see [Obtaining Application File Paths](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/application-context-stage#obtaining-application-file-paths). For details about the application sandbox and how to push files to the application sandbox directory, see [File Management](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-sandbox-directory).
    ```
    function getFilePath(context: Context, fileName: string): string {
      const filePath: string = context.cacheDir + '/' + fileName;
      return filePath;
    }
    ```
  - Method 2: Obtain the file descriptor of the image through the sandbox path. For details, see [@ohos.file.fs (File Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs). To use this method, you must import the @kit.CoreFileKit module first.
    ```
    function getFileFd(context: Context, fileName: string): number | undefined {
      try {
        const filePath: string = context.cacheDir + '/' + fileName;
        const file: fileIo.File = fileIo.openSync(filePath, fileIo.OpenMode.READ_ONLY);
        const fd: number = file?.fd;
        return fd;
      } catch (err) {
        console.error(`Failed to get the fileFd with error: ${err}.`);
        return undefined;
      }
    }
    ```
  - Method 3: Obtain the array buffer of the resource file through the resource manager. For details, see [getRawFileContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resource-manager#getrawfilecontent9-1). To use this method, you must import the @kit.LocalizationKit module first.
    ```
    async function getFileBuffer(context: Context, fileName: string): Promise<ArrayBuffer | undefined> {
      try {
        const resourceMgr: resourceManager.ResourceManager = context.resourceManager;
        // Obtain the resource file content. The Uint8Array is returned.
        const fileData: Uint8Array = await resourceMgr.getRawFileContent(fileName);
        console.info('Successfully get the RawFileContent.');
        // Convert the array to an ArrayBuffer and return the ArrayBuffer.
        const buffer: ArrayBuffer = fileData.buffer.slice(0);
        return buffer;
      } catch (error) {
        console.error(`Failed to get the RawFileContent with error: ${error}.`);
        return undefined;
      }
    }
    ```
  - Method 4: Obtain the raw file descriptor of the resource file through the resource manager. For details, see [getRawFd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resource-manager#getrawfd9-1). To use this method, you must import the @kit.LocalizationKit module first.
    ```
    async function getRawFd(context: Context, fileName: string): Promise<resourceManager.RawFileDescriptor | undefined> {
      try {
        const resourceMgr: resourceManager.ResourceManager = context.resourceManager;
        const rawFileDescriptor: resourceManager.RawFileDescriptor = await resourceMgr.getRawFd(fileName);
        console.info('Successfully get the RawFileDescriptor.');
        return rawFileDescriptor;
      } catch (error) {
        console.error(`Failed to get the RawFileDescriptor with error: ${error}.`);
        return undefined;
      }
    }
    ```
4. Create an ImageSource instance.
  - Method 1: Create an ImageSource instance using the sandbox path. The sandbox path can be obtained by using method 1 in step 3.
    ```
    // path indicates the obtained sandbox path.
    const imageSource : image.ImageSource = image.createImageSource(filePath);
    ```
  - Method 2: Create an ImageSource instance using the file descriptor. The file descriptor can be obtained by using method 2 in step 3.
    ```
    // fd is the obtained file descriptor.
    const imageSource: image.ImageSource = image.createImageSource(fd);
    ```
  - Method 3: Create an ImageSource instance using an array buffer. The array buffer can be obtained by using method 3 in step 3.
    ```
    const imageSource: image.ImageSource = image.createImageSource(buffer);
    ```
  - Method 4: Create an ImageSource instance using the raw file descriptor of the resource file. The raw file descriptor can be obtained by using method 4 in step 3.
    ```
    const imageSource: image.ImageSource = image.createImageSource(rawFileDescriptor);
    ```
5. Set **DecodingOptions** and decode the image to obtain a PixelMap.
  Carry out decoding after the setting.
  ```
  async createPixelMap(imageSource: image.ImageSource | undefined): Promise<image.PixelMap | undefined> {
    if (!imageSource) {
      console.error('imageSource is undefined.');
      return undefined;
    }
    // Set the decoding options.
    let decodingOptions: image.DecodingOptions = {
      editable: true,
      desiredPixelFormat: image.PixelMapFormat.RGBA_8888,
      // If AUTO is passed in, decoding is performed based on the image format and device capabilities. If the image is an HDR resource and the device supports HDR decoding, an HDR PixelMap is obtained after decoding.
      desiredDynamicRange: image.DecodingDynamicRange.AUTO,
    };
  
    try {
      // Generate a PixelMap and return it.
      const pixelMap = await imageSource.createPixelMap(decodingOptions);
      if (pixelMap) {
        console.info('Create PixelMap successfully.');
        // Check whether the PixelMap is the HDR content.
        let imageInfo = await pixelMap.getImageInfo();
        console.info(`Create PixelMap successfully with imageInfo.isHdr: ${imageInfo.isHdr}.`);
        return pixelMap;
      } else {
        console.error('Create PixelMap failed.');
        return undefined;
      }
    } catch (error) {
      console.error(`Failed to create PixelMap: ${error}.`);
      return undefined;
    }
  }
  ```
  After the decoding is complete and the PixelMap is obtained, you can perform subsequent [image processing](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/image-transformation).
6. Release the PixelMap and ImageSource instances.
  Ensure that the asynchronous operations of the PixelMap and ImageSource instances have finished executing. After these variables are no longer needed, you can manually call the APIs below to release them.
  ```
  async release_imageSource() {
    try {
      await this.imageSource?.release();
    } catch (error) {
      console.error(`Failed to release ImageSource: ${error}.`);
    } finally {
      this.imageSource = undefined;
    }
  }
  ```
  1. When to release the ImageSource instance: After successfully executing createPixelMap and obtaining the PixelMap instance, if you are certain that no other APIs of ImageSource will be used, you can manually release the ImageSource instance. Since the PixelMap instance obtained from decoding is independent, releasing the ImageSource instance will not make the PixelMap instance unusable.
  2. When to release the PixelMap instance: If you are using the **Image** component for displaying images, there is no need to manually release the PixelMap instance, as the Image component will automatically manage the PixelMap instance passed to it. If your application handles the PixelMap instance on its own, you are advised to manually release the PixelMap instance of the old page during page transitions or when the application switches to the background. In scenarios where memory resources are tight, you are advised to release the PixelMap instances of all invisible pages except the current one.

#### Advanced Topics

- Memory-optimized decoding: Uses DMA memory and YUV pixel formats to reduce memory usage and improve decoding performance. For details, see Allocating Memory for Image Decoding (ArkTS).
- Region decoding: Decodes a specified region of an image. This is applicable to partial viewing and crop preview of large images. For details, see Image Region Decoding and Downsampling (ArkTS).
- Downsampling decoding: Scales an image to the target size during decoding, avoiding the performance overhead of scaling after decoding. This is applicable to thumbnail generation. For details, see Image Region Decoding and Downsampling (ArkTS).
- Multi-image object decoding: Decodes a Picture object that contains a main image and auxiliary images. This is applicable to HDR image and HEIF professional format processing. For details, see Using ImageSource to Decode Pictures.

#### Sample Code

- Obtaining and Saving an Image
- Adding a Watermark
