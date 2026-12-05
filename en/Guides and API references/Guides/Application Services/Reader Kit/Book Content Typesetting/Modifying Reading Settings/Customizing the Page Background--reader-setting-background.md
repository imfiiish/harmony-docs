---
title: "Customizing the Page Background"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/reader-setting-background
fileName: reader-setting-background
lang: en
section: "Guides and API references > Guides > Application Services > Reader Kit > Book Content Typesetting > Modifying Reading Settings"
updated: "2026-12-02 11:49:32"
---
# Customizing the Page Background

You can implement real-time background color and image change for reading content on your app through the **themeColor** and **themeBgImg** attributes of [ReaderSetting](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/reader-read-core#readersetting), respectively.

Changing the page background color may involve compatibility between the font color and dark mode. For example, if the background is set to white but the system is in dark mode, the white font color will cause the text to be invisible.

Custom page background images can be stored in either of the following directories:

- **resources/rawfile** in the project directory
- [App sandbox directory](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-sandbox-directory)

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/NNMZKzCZQGO6Azzg33n5lw/en-us_image_0000002800110620.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=5AF3687354BA8B79D0916F29FF630C7F3F94ED278254D73087D8A8891A50430A)

#### API Description

This function involves three APIs. See the following table for detailed API information.

| API | Description |
| --- | --- |
| [setPageConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/reader-read-core#setpageconfig)(pageConfig: ReaderSetting): void | Sets or modifies page typesetting attributes. |
| [on('resourceRequest')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/reader-read-core#onresourcerequest) | Registers a resource request callback. If a custom background or font is set, the typesetting engine uses this API to obtain the resource **ArrayBuffer**. |
| [off('resourceRequest')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/reader-read-core#offresourcerequest) | Deregisters a resource request callback. This API can be called when a page is destroyed. |

#### Preparations

- Before customizing the page background, ensure that you have [built a reader](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/reader-read-page).
- You have prepared background image files and stored them in the correct directory.

#### Development Procedure

1. Import required modules.
  ```
  import { fileIo as fs } from '@kit.CoreFileKit';
  import { common } from '@kit.AbilityKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Set the background color. If a background image is set, the background color is used to draw the back theme color in simulated page turning. If no background image is set, the background color is also used to render the background color of the reading page.
  ```
  this.readerSetting.themeColor = '#FFFFFF';
  this.readerSetting.themeBgImg = '';
  // If a light background color is set, disable the dark mode.
  this.readerSetting.nightMode = false;
  // Adjust the font color for a light background color.
  this.readerSetting.fontColor = '#000000';
  ```
3. Set the background image. You also need to set a theme color similar to the background image for the rendering of the back theme color in simulated page turning.
  ```
  this.readerSetting.themeBgImg = 'dark_sky_first.jpg';
  this.readerSetting.themeColor = '#000000';
  // If a dark background image is set, enable the dark mode.
  this.readerSetting.nightMode = true;
  // Adjust the font color for a dark background image.
  this.readerSetting.fontColor = '#FFFFFF';
  ```
4. Call the **setPageConfig** API of **ReaderComponentController** to re-render the UI.
  ```
  this.readerComponentController.setPageConfig(this.readerSetting);
  ```
5. Register the resource request API of the typesetting engine and return the corresponding background image.
  Upon detecting custom background image usage, the typesetting engine requests the image through the API. Your app needs to determine whether it is a background image request based on the returned file path. If yes, the app returns **ArrayBuffer** based on the background image file path.
  ```
  aboutToAppear(): void {
    // Register a resource request callback.
    this.readerComponentController.on('resourceRequest', this.resourceRequest);
  }
  
  aboutToDisappear(): void {
    // Deregister the resource request callback.
    this.readerComponentController.off('resourceRequest', this.resourceRequest);
  }
  
  /**
   * Resource request callback.
   */
  private resourceRequest: bookParser.CallbackRes<string, ArrayBuffer> = (filePath: string): ArrayBuffer => {
    hilog.info(0x0000, 'ReaderLog', 'resourceRequest : filePath = ' + filePath);
    if (filePath.length === 0) {
      return new ArrayBuffer(0);
    }
    try {
      let context = this.getUIContext().getHostContext() as common.UIAbilityContext;
      // Obtain the background image file as a Uint8Array from the resources/rawfile directory.
      let value: Uint8Array = context.resourceManager.getRawFileContentSync(filePath);
      hilog.info(0x0000, 'ReaderLog', 'resourceRequest : get other resource succeeded ');
      return value.buffer as ArrayBuffer;
    } catch (error) {
      let code = (error as BusinessError).code;
      let message = (error as BusinessError).message;
      hilog.error(0x0000, 'ReaderLog',
        `resourceRequest : get other resource failed, error code: ${code}, message: ${message}.`);
    }
    // If the background image file data fails to be obtained from the resources/rawfile directory, obtain it from the sandbox directory.
    return this.loadFileFromPath(filePath);
  }
  
  private loadFileFromPath(filePath: string): ArrayBuffer {
    let file: fs.File | null = null;
    try {
      let stats = fs.statSync(filePath);
      file = fs.openSync(filePath, fs.OpenMode.READ_ONLY);
      let buffer = new ArrayBuffer(stats.size);
      fs.readSync(file.fd, buffer);
      return buffer;
    } catch (error) {
      let code = (error as BusinessError).code;
      let message = (error as BusinessError).message;
      hilog.error(0x0000, 'ReaderLog',
        `loadFileFromPath : get file failed, error code: ${code}, message: ${message}.`);
      return new ArrayBuffer(0);
    } finally {
      if (file) {
        fs.closeSync(file);
      }
     }
   }
  ```
