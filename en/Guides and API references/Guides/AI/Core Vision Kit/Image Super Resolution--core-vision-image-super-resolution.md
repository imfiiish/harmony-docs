---
title: "Image Super Resolution"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/core-vision-image-super-resolution
fileName: core-vision-image-super-resolution
lang: en
section: "Guides and API references > Guides > AI > Core Vision Kit"
updated: "2026-12-02 11:46:38"
---
# Image Super Resolution

#### Use Cases

Since version 26.0.0, super-resolution reconstruction is supported for input low-resolution images to make the images clearer. It is applicable to scenarios such as image quality improvement and old photo restoration.

The following figure shows an example.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/Bq_p3KzdQJGLWTV4mOF3vw/en-us_image_0000002800110744.png?HW-CC-KV=V1&HW-CC-Date=20261205T130509Z&HW-CC-Expire=31536000000&HW-CC-Sign=9FBF526683F7043764676739B87C19F022A84C7D584834D7710CFA530112973D)

#### Development Procedure

1. Add the classes related to image super-resolution to the project.
  ```
  import { imageSuperResolution, visionBase } from '@kit.CoreVisionKit'
  import { image } from '@kit.ImageKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { fileIo } from '@kit.CoreFileKit';
  import { photoAccessHelper } from '@kit.MediaLibraryKit';
  ```
2. Call [ImageSRAnalyzer.create()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/core-vision-image-super-resolution-api#imagesranalyzercreate) in **aboutToAppear** to create an image super-resolution analyzer instance, and call [ImageSRAnalyzer.destroy()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/core-vision-image-super-resolution-api#imagesranalyzerdestroy) in **aboutToDisappear** to release resources.
  ```
  private analyzer: imageSuperResolution.ImageSRAnalyzer | null = null;
  
  async aboutToAppear(): Promise<void> {
    this.analyzer = await imageSuperResolution.ImageSRAnalyzer.create();
    hilog.info(0x0000, 'ImageSRSample', 'ImageSRAnalyzer created');
  }
  
  async aboutToDisappear(): Promise<void> {
    if (this.analyzer) {
      await this.analyzer.destroy();
      hilog.info(0x0000, 'ImageSRSample', 'ImageSRAnalyzer released successfully');
    }
  }
  ```
3. Use **photoAccessHelper.PhotoViewPicker** to start the gallery to select an image, and use the fileIo and image modules to convert the URI to a [PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) to prepare input data for the super-resolution API.
  ```
  Button('Select image')
    .type(ButtonType.Capsule)
    .fontColor(Color.White)
    .alignSelf(ItemAlign.Center)
    .width('80%')
    .margin(10)
    .onClick(() => {
      // Bring up the gallery to obtain images.
      void this.selectImage();
    })
  ```
  The method for selecting and decoding images is implemented as follows:
  ```
  private async selectImage() {
    let uri = await this.openPhoto();
    if (!uri) {
      hilog.error(0x0000, 'ImageSRSample', 'Failed to get uri.');
      return;
    }
    this.loadImage(uri);
  }
  
  private async openPhoto(): Promise<string> {
    return new Promise<string>((resolve) => {
      let photoPicker: photoAccessHelper.PhotoViewPicker = new photoAccessHelper.PhotoViewPicker();
      photoPicker.select({
        MIMEType: photoAccessHelper.PhotoViewMIMETypes.IMAGE_TYPE,
        maxSelectNumber: 1
      }).then(res => {
        resolve(res.photoUris[0]);
      }).catch((err: BusinessError) => {
        hilog.error(0x0000, 'ImageSRSample', `Failed to get photo image uri.code: ${err.code}, message: ${err.message}`);
        resolve('');
      });
    });
  }
  
  private loadImage(name: string) {
    setTimeout(async () => {
      let imageSource: image.ImageSource | undefined = undefined;
      let fileSource = await fileIo.open(name, fileIo.OpenMode.READ_ONLY);
      imageSource = image.createImageSource(fileSource.fd);
      this.inputImage = await imageSource.createPixelMap();
      this.dataValues = '';
      await fileIo.close(fileSource);
    }, 100);
  }
  ```
4. Construct a [Request](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/core-vision-image-super-resolution-api#imagesranalyzerprocess) object, pass the pixel map of the image to be processed, call the [ImageSRAnalyzer.process](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/core-vision-image-super-resolution-api#imagesranalyzerprocess) method to obtain the super-resolution processing result, and display the result on the screen.
  ```
  Button ('Image Super-Resolution')
    .type(ButtonType.Capsule)
    .fontColor(Color.White)
    .alignSelf(ItemAlign.Center)
    .width('80%')
    .margin(10)
    .onClick(() => {
      if (!this.inputImage || !this.analyzer) {
        hilog.error(0x0000, 'ImageSRSample', 'Failed to process image super resolution.');
        return;
      }
      // Call the image super-resolution API.
      let imageData: visionBase.ImageData = {
        pixelMap: this.inputImage
      }
      let request: visionBase.Request = {
        inputData: imageData
      };
      request.inputData = imageData
      this.analyzer.process(request)
        .then((response: imageSuperResolution.ISPResponse) => {
          hilog.info(0x0000, 'ImageSRSample', 'Super resolution completed');
          this.outputImage = response.pixelMap;
        })
        .catch((error: BusinessError) => {
          hilog.error(0x0000, 'ImageSRSample', `Image super resolution failed. Code: ${error.code}, message: ${error.message}`);
          this.dataValues = `Error: ${error.message}`;
        });
    })
  ```

#### Development Example

#### Index.ets

```
import { imageSuperResolution, visionBase } from '@kit.CoreVisionKit'
import { image } from '@kit.ImageKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { fileIo } from '@kit.CoreFileKit';
import { photoAccessHelper } from '@kit.MediaLibraryKit';

@Entry
@Component
struct Index {
  @State inputImage: PixelMap | undefined = undefined;
  @State outputImage: PixelMap | undefined = undefined;
  @State dataValues: string = '';
  private analyzer: imageSuperResolution.ImageSRAnalyzer | null = null;

  async aboutToAppear(): Promise<void> {
    this.analyzer = await imageSuperResolution.ImageSRAnalyzer.create();
    hilog.info(0x0000, 'ImageSRSample', 'ImageSRAnalyzer created');
  }

  async aboutToDisappear(): Promise<void> {
    if (this.analyzer) {
      await this.analyzer.destroy();
      hilog.info(0x0000, 'ImageSRSample', 'ImageSRAnalyzer released successfully');
    }
  }

  build() {
    Column() {
      Text('Input Image')
        .fontSize(16)
        .margin(5)
      Image(this.inputImage)
        .objectFit(ImageFit.Fill)
        .height('25%')
      Text('Output Image')
        .fontSize(16)
        .margin(5)
      Image(this.outputImage)
        .objectFit(ImageFit.Fill)
        .height('25%')
      Text(this.dataValues)
        .copyOption(CopyOptions.LocalDevice)
        .height('10%')
        .margin(10)
        .width('60%')
      Button('Select image')
        .type(ButtonType.Capsule)
        .fontColor(Color.White)
        .alignSelf(ItemAlign.Center)
        .width('80%')
        .margin(10)
        .onClick(() => {
          // Start Gallery.
          void this.selectImage();
        })
      Button ('Image Super-Resolution')
        .type(ButtonType.Capsule)
        .fontColor(Color.White)
        .alignSelf(ItemAlign.Center)
        .width('80%')
        .margin(10)
        .onClick(() => {
          if (!this.inputImage || !this.analyzer) {
            hilog.error(0x0000, 'ImageSRSample', 'Failed to process image super resolution.');
            return;
          }
          // Call the image super-resolution API.
          let imageData: visionBase.ImageData = {
            pixelMap: this.inputImage
          }
          let request: visionBase.Request = {
            inputData: imageData
          };
          request.inputData = imageData
          this.analyzer.process(request)
            .then((response: imageSuperResolution.ISPResponse) => {
              hilog.info(0x0000, 'ImageSRSample', 'Super resolution completed');
              this.outputImage = response.pixelMap;
            })
            .catch((error: BusinessError) => {
              hilog.error(0x0000, 'ImageSRSample', `Image super resolution failed. Code: ${error.code}, message: ${error.message}`);
              this.dataValues = `Error: ${error.message}`;
            });
        })
    }
    .width('100%')
    .height('100%')
    .justifyContent(FlexAlign.Center)
  }

  private async selectImage() {
    let uri = await this.openPhoto();
    if (!uri) {
      hilog.error(0x0000, 'ImageSRSample', 'Failed to get uri.');
      return;
    }
    this.loadImage(uri);
  }

  private async openPhoto(): Promise<string> {
    return new Promise<string>((resolve) => {
      let photoPicker: photoAccessHelper.PhotoViewPicker = new photoAccessHelper.PhotoViewPicker();
      photoPicker.select({
        MIMEType: photoAccessHelper.PhotoViewMIMETypes.IMAGE_TYPE,
        maxSelectNumber: 1
      }).then(res => {
        resolve(res.photoUris[0]);
      }).catch((err: BusinessError) => {
        hilog.error(0x0000, 'ImageSRSample', `Failed to get photo image uri.code: ${err.code}, message: ${err.message}`);
        resolve('');
      });
    });
  }

  private loadImage(name: string) {
    setTimeout(async () => {
      let imageSource: image.ImageSource | undefined = undefined;
      let fileSource = await fileIo.open(name, fileIo.OpenMode.READ_ONLY);
      imageSource = image.createImageSource(fileSource.fd);
      this.inputImage = await imageSource.createPixelMap();
      this.dataValues = '';
      this.outputImage = undefined;
      await fileIo.close(fileSource);
    }, 100);
  }
}
```
