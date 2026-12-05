---
title: "textSearchImage (Searching for Images by Text)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/core-vision-text-search-image-api
fileName: core-vision-text-search-image-api
lang: en
section: "Guides and API references > API references > AI > Core Vision Kit > ArkTS API"
updated: "2026-12-02 11:53:36"
---
# textSearchImage (Searching for Images by Text)

Text-based image search provides the capability of searching for images based on text descriptions. By entering text keywords, you can search for matching images in the inserted image library and obtain the image sandbox path, scope, and similarity information.

**Since:** 26.0.0

#### Modules to Import

```
import { textSearchImage } from '@kit.CoreVisionKit';
```

#### ImageObject

Image information object returned after the search is complete, including the image sandbox path, image scope, and similarity (comparison between the image and the search text).

**System capability**: SystemCapability.AI.Vision.VisionBase

**Model restriction**: This API can be used only in the stage model.

**Since:** 26.0.0

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| imagePath | string | Yes | No | Sandbox path of the image. |
| scope | string | Yes | No | Image scope. |
| similarity | number | Yes | No | Similarity between the image and the related text. The value ranges from –1 to 1. A larger value indicates a higher similarity. |

#### textSearchImage.init

init(): Promise<boolean>

Initializes the analyzer service for searching images by text. This API uses a promise to return the result.

**System capability**: SystemCapability.AI.Vision.VisionBase

**Model restriction**: This API can be used only in the stage model.

**Since:** 26.0.0

**Returns:**

| Type | Description |
| --- | --- |
| Promise<boolean> | Promise used to return the result. The value **true** indicates that the initialization is successful, and **false** indicates that the initialization fails. |

**Error codes**

For details about the error codes, please refer to [Core Vision Kit Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-core-vision).

| ID | Error Message |
| --- | --- |
| 1013100002 | Service abnormal. |

**Example**

```
import { textSearchImage } from '@kit.CoreVisionKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

async function initTextSearchImage() {
  try {
    const initResult = await textSearchImage.init();
    hilog.info(0x0000, 'textSearchImageSample', `Text search image initialization result:${initResult}`);
    if (initResult) {
      hilog.info(0x0000, 'textSearchImageSample', 'Text search image initialized successfully');
    } else {
      hilog.error(0x0000, 'textSearchImageSample', 'Failed to initialize text search image');
    }
  } catch (error) {
    hilog.error(0x0000, 'textSearchImageSample', `Init failed. Code: ${error.code}, message: ${error.message}`);
  }
}

@Entry
@Component
struct Page {

  build() {
    Column(){
      Button('initTextSearchImage').onClick(() => {
        void initTextSearchImage();
      })
    }
  }
}
```

#### textSearchImage.insertImage

insertImage(imagePath: string, scope: string): Promise<boolean>

Inserts image features into the database. This API uses a promise to return the result.

**System capability**: SystemCapability.AI.Vision.VisionBase

**Model restriction**: This API can be used only in the stage model.

**Since:** 26.0.0

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| imagePath | string | Yes | Image sandbox path. The value can contain 1 to 128 characters, including letters, digits, and symbols. For details about the image size requirements, see [Constraints](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/core-vision-introduction#constraints). |
| scope | string | Yes | Image scope. The value can contain 1 to 32 characters, including letters and digits. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<boolean> | Promise object, which returns either **true** (insertion successful) or **false** (insertion failed). |

**Error codes**

For details about the error codes, please refer to [Core Vision Kit Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-core-vision).

| ID | Error Message |
| --- | --- |
| 1013100001 | Invalid image path. |
| 1013100002 | Service abnormal. |
| 1013100003 | The capability has been updated. Please use the function [clearData](#textsearchimagecleardata), and after completing it, use this function again. |

**Example**

```
import { textSearchImage } from '@kit.CoreVisionKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { common } from '@kit.AbilityKit';

async function insertImage(context: common.UIAbilityContext) {
  // Obtain the app-level sandbox path.
  const applicationContext = context.getApplicationContext();
  const filesDir = applicationContext.filesDir;
  
  // Ensure that the image file exists in the path.
  const imagePath = filesDir + '/haps/entry/files/image.jpg';
  const scope = 'default_scope';

  try {
    const result = await textSearchImage.insertImage(imagePath, scope);
    hilog.info(0x0000, 'textSearchImageSample', `Insert image result: ${result}`);
  } catch (error) {
    const err = error as BusinessError;
    hilog.error(0x0000, 'textSearchImageSample', `Insert image failed. Code: ${err.code}, message: ${err.message}`);
  }
}

@Entry
@Component
struct Page {
  build() {
    Column() {
      Button('insertImage')
        .onClick(() => {
          const context = getContext(this) as common.UIAbilityContext;
          void insertImage(context);
        })
    }
    .width('100%')
    .height('100%')
    .justifyContent(FlexAlign.Center)
  }
}
```

#### textSearchImage.search

search(query: string, scope: string, topKey?: number): Promise<Array<ImageObject>>

Returns a set of images that match the search criteria. This API uses a promise to return the result.

**System capability**: SystemCapability.AI.Vision.VisionBase

**Model restriction**: This API can be used only in the stage model.

**Since:** 26.0.0

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| query | string | Yes | Query word. The value is a string of 1 to 100 characters. It cannot contain only digits or letters. Chinese characters, digits, letters, and symbols are supported. |
| scope | string | Yes | Image scope. The value can contain 1 to 32 characters, including letters and digits. |
| topKey | number | No | Maximum number of returned images when the matching criteria are met. The default value is 100. An integer ranging from 0 to 100. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<Array<[ImageObject](#imageobject)>> | Promise used to return the list of matched images. |

**Error codes**

For details about the error codes, please refer to [Core Vision Kit Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-core-vision).

| ID | Error Message |
| --- | --- |
| 1013100002 | Service abnormal. |
| 1013100003 | The capability has been updated. Please use the function [clearData](#textsearchimagecleardata), and after completing it, use this function again. |

**Example**

```
import { textSearchImage } from '@kit.CoreVisionKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

async function searchImages() {
  const query = 'landscape';
  const scope = 'default_scope';
  const topKey = 100;
  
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

@Entry
@Component
struct Page {

  build() {
    Column(){
      Button('searchImages').onClick(() => {
        void searchImages();
      })
    }
  }
}
```

#### textSearchImage.deleteImage

deleteImage(imagePath: string, scope: string): Promise<boolean>

Removes an image from the database. This API uses a promise to return the result.

**System capability**: SystemCapability.AI.Vision.VisionBase

**Model restriction**: This API can be used only in the stage model.

**Since:** 26.0.0

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| imagePath | string | Yes | Image sandbox path. The value can contain 1 to 128 characters, including letters, digits, and symbols. |
| scope | string | Yes | Image scope. The value can contain 1 to 32 characters, including letters and digits. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<boolean> | Promise object, which returns either **true** (deletion successful) or **false** (deletion failed). |

**Error codes**

For details about the error codes, please refer to [Core Vision Kit Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-core-vision).

| ID | Error Message |
| --- | --- |
| 1013100002 | Service abnormal. |

**Example**

```
import { textSearchImage } from '@kit.CoreVisionKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { common } from '@kit.AbilityKit';

async function deleteImage(context: common.UIAbilityContext) {
  // Obtain the app-level sandbox path.
  const applicationContext = context.getApplicationContext();
  const filesDir = applicationContext.filesDir;

  // Ensure that the image file exists in the path.
  const imagePath = filesDir + '/haps/entry/files/image.jpg';
  const scope = 'default_scope';

  try {
    const result = await textSearchImage.deleteImage(imagePath, scope);
    hilog.info(0x0000, 'textSearchImageSample', `Delete image result: ${result}`);
  } catch (error) {
    const err = error as BusinessError;
    hilog.error(0x0000, 'textSearchImageSample', `Delete image failed. Code: ${err.code}, message: ${err.message}`);
  }
}

@Entry
@Component
struct Page {
  build() {
    Column() {
      Button('deleteImage').onClick(() => {
        const context = getContext(this) as common.UIAbilityContext;
        void deleteImage(context);
      })
    }
  }
}
```

#### textSearchImage.clearData

clearData(): Promise<boolean>

Clears all data in the database. You are advised to perform this operation after the model capability is updated. This API uses a promise to return the result.

**System capability**: SystemCapability.AI.Vision.VisionBase

**Model restriction**: This API can be used only in the stage model.

**Since:** 26.0.0

**Returns:**

| Type | Description |
| --- | --- |
| Promise<boolean> | Promise object, which returns either **true** (clearance successful) or **false** (clearance failed). |

**Error codes**

For details about the error codes, please refer to [Core Vision Kit Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-core-vision).

| ID | Error Message |
| --- | --- |
| 1013100002 | Service abnormal. |

**Example**

```
import { textSearchImage } from '@kit.CoreVisionKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

async function clearAllData() {
  try {
    const result = await textSearchImage.clearData();
    hilog.info(0x0000, 'textSearchImageSample', `Clear data result: ${result}`);
  } catch (error) {
    const err = error as BusinessError;
    hilog.error(0x0000, 'textSearchImageSample', `Clear data failed. Code: ${err.code}, message: ${err.message}`);
  }
}

@Entry
@Component
struct Page {

  build() {
    Column(){
      Button('clearAllData').onClick(() => {
        void clearAllData();
      })
    }
  }
}
```

#### textSearchImage.release

release(): Promise<boolean>

Releases the analyzer service for searching images by text. This API uses a promise to return the result.

**System capability**: SystemCapability.AI.Vision.VisionBase

**Model restriction**: This API can be used only in the stage model.

**Since:** 26.0.0

**Returns:**

| Type | Description |
| --- | --- |
| Promise<boolean> | Promise object, which returns either **true** (release successful) or **false** (release failed). |

**Error codes**

For details about the error codes, please refer to [Core Vision Kit Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-core-vision).

| ID | Error Message |
| --- | --- |
| 1013100002 | Service abnormal. |

**Example**

```
import { textSearchImage } from '@kit.CoreVisionKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

async function releaseTextSearchImage() {
  try {
    const result = await textSearchImage.release();
    hilog.info(0x0000, 'textSearchImageSample', `Release result: ${result}`);
  } catch (error) {
    const err = error as BusinessError;
    hilog.error(0x0000, 'textSearchImageSample', `Release failed. Code: ${err.code}, message: ${err.message}`);
  }
}

@Entry
@Component
struct Page {

  build() {
    Column(){
      Button('releaseTextSearchImage').onClick(() => {
        void releaseTextSearchImage();
      })
    }
  }
}
```
