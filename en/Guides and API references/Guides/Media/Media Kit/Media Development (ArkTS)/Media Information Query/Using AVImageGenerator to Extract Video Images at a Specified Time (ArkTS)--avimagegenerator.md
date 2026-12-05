---
title: "Using AVImageGenerator to Extract Video Images at a Specified Time (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avimagegenerator
fileName: avimagegenerator
lang: en
section: "Guides and API references > Guides > Media > Media Kit > Media Development (ArkTS) > Media Information Query"
updated: "2026-12-02 11:48:01"
---
# Using AVImageGenerator to Extract Video Images at a Specified Time (ArkTS)

You can use the [AVImageGenerator](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/media-kit-intro#avimagegenerator) to obtain a thumbnail at a specified time from a local video resource. This topic describes the AVImageGenerator features using thumbnail extraction from a video resource as an example.

The full process of obtaining the video thumbnail includes creating an AVImageGenerator instance, setting resources, obtaining the thumbnail, and releasing the instance.

#### How to Develop

For details about the APIs, see [AVImageGenerator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avimagegenerator).

1. Use [createAVImageGenerator()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-f#mediacreateavimagegenerator12-1) to create an instance.
  ```
  // Create an AVImageGenerator instance.
  let avImageGenerator: media.AVImageGenerator = await media.createAVImageGenerator();
  ```
2. Set resources. Specifically, set the **fdSrc** property (indicating the file descriptor).
  Verify resource validity and set **fdSrc** based on the actual situation:
  - You can use **ResourceManager.getRawFd** to open a HAP resource file descriptor. For usage, refer to [getRawFd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resource-manager#getrawfd9) in the **ResourceManager** API.
  - You can also use the app sandbox path to access the corresponding resource (ensure that the resource file is available). For details, see [Obtaining Application File Paths](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/application-context-stage#obtaining-application-file-paths). For an introduction to the app sandbox and how to push files to it, see [Application Sandbox](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-sandbox-directory).
  - If different **AVImageGenerator** or [AVMetadataExtractor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avmetadataextractor) instances need to operate on the same resource, you must open the file descriptor multiple times. Do not share the same file descriptor.
  ```
  // Obtain the context of the ability to which the current component belongs and obtain the application file path through the context.
  let context = this.getUIContext().getHostContext() as common.UIAbilityContext;
  // Set fdSrc. H264_AAC.mp4 is a preset resource in the rawfile directory. Replace it with the actual one.
  avImageGenerator.fdSrc = await context.resourceManager.getRawFd('H264_AAC.mp4');
  ```
3. Obtain the thumbnail at the specified time. Specifically, call **fetchFrameByTime()** to obtain a PixelMap object, which can be used for image display.
  ```
  // Initialize input parameters.
  let timeUs = 0; // Timestamp in the video where the thumbnail should be captured.
  let queryOption = media.AVImageQueryOptions.AV_IMAGE_QUERY_NEXT_SYNC; // AV_IMAGE_QUERY_NEXT_SYNC means that the key frame at or after the specified timestamp is selected.
  // Parameters for the output thumbnail format.
  let param: media.PixelMapParams = {
    width : 300, // Width of the output thumbnail.
    height : 300 // Height of the output thumbnail.
  };
  
  // Obtain the thumbnail (promise mode).
  this.pixelMap = await avImageGenerator.fetchFrameByTime(timeUs, queryOption, param);
  ```
4. Call **release()** to release the AVImageGenerator instance.
  ```
  // Release the instance (promise mode).
  avImageGenerator.release();
  ```

#### Running the Sample Project

Refer to the sample project to obtain the video thumbnail at a specified time.

1. Create a project, download the [sample project](https://gitcode.com/openharmony/applications_app_samples/tree/master/code/DocsSample/Media/AVImageGenerator/AVImageGeneratorArkTS), and copy its resources to the corresponding directories.
  ```
  AVImageGeneratorArkTS
  entry/src/main/ets/
  └── pages
      └── Index.ets (Thumbnail retrieval UI)
  entry/src/main/resources/
  ├── base
  │   ├── element
  │   │   ├── color.json
  │   │   ├── float.json
  │   │   └── string.json
  │   └── media
  │
  └── rawfile
      └── H264_AAC.mp4 (Video resource)
  ```
2. Compile and run the project.
