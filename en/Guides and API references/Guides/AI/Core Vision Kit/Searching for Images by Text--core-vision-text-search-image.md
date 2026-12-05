---
title: "Searching for Images by Text"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/core-vision-text-search-image
fileName: core-vision-text-search-image
lang: en
section: "Guides and API references > Guides > AI > Core Vision Kit"
updated: "2026-12-02 11:46:39"
---
# Searching for Images by Text

#### Use Cases

Text-based image search provides the capability of searching for images based on text semantics. Users can enter text semantics to search for matching images in the image library. This service is applicable to scenarios such as image search, album management, and content recommendation.

The following figure shows an example.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/jnkM_4shRBu1_jpyFZMoHg/en-us_image_0000002828550637.png?HW-CC-KV=V1&HW-CC-Date=20261205T130509Z&HW-CC-Expire=31536000000&HW-CC-Sign=ABA03AFA490AAFBDBD2D1EFE1858E4D3D1FCCA857427CA87EAFE0DF390E69D9F)

#### Development Procedure

1. Import the tools and dependencies related to text-based image search to the project.
  ```
  import { textSearchImage } from '@kit.CoreVisionKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Call [textSearchImage.init()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/core-vision-text-search-image-api#textsearchimageinit) in **aboutToAppear** to initialize the analyzer service for search images by text, and call [textSearchImage.release()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/core-vision-text-search-image-api#textsearchimagerelease) in **aboutToDisappear** to release resources.
  ```
  async aboutToAppear(): Promise<void> {
    const initResult = await textSearchImage.init();
    hilog.info(0x0000, 'textSearchImageSample', `Text search image initialization result:${initResult}`);
  }
  
  async aboutToDisappear(): Promise<void> {
    await textSearchImage.release();
    hilog.info(0x0000, 'textSearchImageSample', 'Text search image released successfully');
  }
  ```
3. Call the [textSearchImage.insertImage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/core-vision-text-search-image-api#textsearchimageinsertimage) method to insert the image features into the database.
  ```
  async insertImageToDatabase(imagePath: string, scope: string): Promise<void> {
    try {
      const result = await textSearchImage.insertImage(imagePath, scope);
      hilog.info(0x0000, 'textSearchImageSample', `Insert image result: ${result}`);
    } catch (error) {
      const err = error as BusinessError;
      hilog.error(0x0000, 'textSearchImageSample', `Insert image failed. Code: ${err.code}, message: ${err.message}`);
    }
  }
  ```
4. Call the [textSearchImage.search](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/core-vision-text-search-image-api#textsearchimagesearch) method to obtain the matching images.
  ```
  async searchImages(query: string, scope: string, topKey: number = 100): Promise<void> {
    try {
      const results = await textSearchImage.search(query, scope, topKey);
      hilog.info(0x0000, 'textSearchImageSample', `Search results count: ${results.length}`);
      results.forEach((imageObject, index) => {
        hilog.info(0x0000, 'textSearchImageSample', `Result ${index}: imagePath=${imageObject.imagePath}, similarity=${imageObject.similarity}`);
      });
    } catch (error) {
      const err = error as BusinessError;
      hilog.error(0x0000, 'textSearchImageSample', `Search failed. Code: ${err.code}, message: ${err.message}`);
    }
  }
  ```
5. Call the [textSearchImage.deleteImage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/core-vision-text-search-image-api#textsearchimagedeleteimage) method to delete a specified image from the database.
  ```
  async deleteImageFromDatabase(imagePath: string, scope: string): Promise<void> {
    try {
      const result = await textSearchImage.deleteImage(imagePath, scope);
      hilog.info(0x0000, 'textSearchImageSample', `Delete image result: ${result}`);
    } catch (error) {
      const err = error as BusinessError;
      hilog.error(0x0000, 'textSearchImageSample', `Delete image failed. Code: ${err.code}, message: ${err.message}`);
    }
  }
  ```
6. Call the [textSearchImage.clearData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/core-vision-text-search-image-api#textsearchimagecleardata) method to clear all data from the database.
  ```
  async clearAllData(): Promise<void> {
    try {
      const result = await textSearchImage.clearData();
      hilog.info(0x0000, 'textSearchImageSample', `Clear data result: ${result}`);
    } catch (error) {
      const err = error as BusinessError;
      hilog.error(0x0000, 'textSearchImageSample', `Clear data failed. Code: ${err.code}, message: ${err.message}`);
    }
  }
  ```

#### Development Example

#### Index.ets

```
import { textSearchImage } from '@kit.CoreVisionKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct Index {
  @State searchQuery: string = '';
  @State scope: string = 'default_scope';
  @State resultMessage: string = '';

  async aboutToAppear(): Promise<void> {
    const initResult = await textSearchImage.init();
    hilog.info(0x0000, 'textSearchImageSample', `Text search image initialization result:${initResult}`);
  }

  async aboutToDisappear(): Promise<void> {
    await textSearchImage.release();
    hilog.info(0x0000, 'textSearchImageSample', 'Text search image released successfully');
  }

  build() {
    Column() {
      Text('Text Search Image Sample')
        .fontSize(24)
        .margin(10)

      TextInput({ placeholder: 'Enter image path' })
        .width('80%')
        .margin(10)
        .onChange((value: string) => {
          this.searchQuery = value;
        })

      TextInput({ placeholder: 'Enter scope' })
        .width('80%')
        .margin(10)
        .onChange((value: string) => {
          this.scope = value;
        })

      Button('Insert Image')
        .type(ButtonType.Capsule)
        .fontColor(Color.White)
        .alignSelf(ItemAlign.Center)
        .width('80%')
        .margin(10)
        .onClick(() => {
          void this.insertImageToDatabase();
        })

      Button('Search Images')
        .type(ButtonType.Capsule)
        .fontColor(Color.White)
        .alignSelf(ItemAlign.Center)
        .width('80%')
        .margin(10)
        .onClick(() => {
          void this.searchImages();
        })

      Button('Delete Image')
        .type(ButtonType.Capsule)
        .fontColor(Color.White)
        .alignSelf(ItemAlign.Center)
        .width('80%')
        .margin(10)
        .onClick(() => {
          void this.deleteImageFromDatabase();
        })

      Button('Clear All Data')
        .type(ButtonType.Capsule)
        .fontColor(Color.White)
        .alignSelf(ItemAlign.Center)
        .width('80%')
        .margin(10)
        .onClick(() => {
          void this.clearAllData();
        })

      Text(this.resultMessage)
        .copyOption(CopyOptions.LocalDevice)
        .margin(10)
    }
    .width('100%')
    .height('100%')
    .justifyContent(FlexAlign.Center)
  }

  private async insertImageToDatabase(): Promise<void> {
    try {
      const result = await textSearchImage.insertImage(this.searchQuery, this.scope);
      this.resultMessage = `Insert image result: ${result}`;
      hilog.info(0x0000, 'textSearchImageSample', `Insert image result: ${result}`);
    } catch (error) {
      const err = error as BusinessError;
      this.resultMessage = `Insert image failed. Code: ${err.code}, message: ${err.message}`;
      hilog.error(0x0000, 'textSearchImageSample', `Insert image failed. Code: ${err.code}, message: ${err.message}`);
    }
  }

  private async searchImages(): Promise<void> {
    try {
      const results = await textSearchImage.search(this.searchQuery, this.scope, 100);
      this.resultMessage = `Search results count: ${results.length}`;
      hilog.info(0x0000, 'textSearchImageSample', `Search results count: ${results.length}`);
      results.forEach((imageObject, index) => {
        hilog.info(0x0000, 'textSearchImageSample', `Result ${index}: imagePath=${imageObject.imagePath}, similarity=${imageObject.similarity}`);
      });
    } catch (error) {
      const err = error as BusinessError;
      this.resultMessage = `Search failed. Code: ${err.code}, message: ${err.message}`;
      hilog.error(0x0000, 'textSearchImageSample', `Search failed. Code: ${err.code}, message: ${err.message}`);
    }
  }

  private async deleteImageFromDatabase(): Promise<void> {
    try {
      const result = await textSearchImage.deleteImage(this.searchQuery, this.scope);
      this.resultMessage = `Delete image result: ${result}`;
      hilog.info(0x0000, 'textSearchImageSample', `Delete image result: ${result}`);
    } catch (error) {
      const err = error as BusinessError;
      this.resultMessage = `Delete image failed. Code: ${err.code}, message: ${err.message}`;
      hilog.error(0x0000, 'textSearchImageSample', `Delete image failed. Code: ${err.code}, message: ${err.message}`);
    }
  }

  private async clearAllData(): Promise<void> {
    try {
      const result = await textSearchImage.clearData();
      this.resultMessage = `Clear data result: ${result}`;
      hilog.info(0x0000, 'textSearchImageSample', `Clear data result: ${result}`);
    } catch (error) {
      const err = error as BusinessError;
      this.resultMessage = `Clear data failed. Code: ${err.code}, message: ${err.message}`;
      hilog.error(0x0000, 'textSearchImageSample', `Clear data failed. Code: ${err.code}, message: ${err.message}`);
    }
  }
}
```
