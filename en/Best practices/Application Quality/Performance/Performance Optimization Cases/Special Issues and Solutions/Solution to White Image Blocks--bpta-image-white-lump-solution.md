---
title: "Solution to White Image Blocks"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-image-white-lump-solution
fileName: bpta-image-white-lump-solution
lang: en
section: "Best practices > Application Quality > Performance  > Performance Optimization Cases > Special Issues and Solutions"
updated: "2026-11-23 13:53:02"
---
# Solution to White Image Blocks

#### Overview

The loading of an online image using the **Image** component can be divided into four key phases: component creation, image resource download, image decoding, and final refresh and display. If the image resource to load is too large, the component needs to wait until the download and decoding are complete before refreshing the UI. The download phase takes a long time (especially in scenarios with network fluctuations or large files). As a result, the image is displayed as a blank or light-color placeholder before it can be completely rendered. This phenomenon is called "white image block." It not only affects visual experience but also may degrade user experience in app performance.

To reduce the occurrence of white blocks, you can use the preload and cache mechanism.

- Preload: Before the component is created (for example, when the parent page is initialized), cache the online image in advance through @ohos.file.fs (file management).
- Cache reuse: When the Image component is loaded, the system checks whether the app sandbox has cached data. If yes, the cached data is directly read. If no, a network request is initiated. For non-first requests, this mechanism can prevent repeated downloads, shortening the duration of white blocks.

**Figure 1**Comparison between the two methods of loading online images 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/fVNXROxyRcSSO-Ze3Io0iA/en-us_image_0000002795405518.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=F3EC5582F10B0DEBFE9A7720FC3BA524D4D3168BE151D5D85594B3EF7CAE3B45)

1. When using the Image component to load large online images, it is recommended that you use an HTTP tool to preload the images in advance. For details, see [Using HTTP for Network Access](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/http-request).

2. After preloading, you can determine how to process data based on the service requirements. For example, you can convert the preloaded **ArrayBuffer** to a base64 string, pre-cache data to the app sandbox, directly convert images to **PixelMap** ones, or pass the converted data to the **Image** component.

If a large online image needs to be loaded on a child page, you can preload the image data to the app sandbox on the parent page. When the child component is loaded, the data is read from the sandbox to reduce the duration of white blocks.

#### Scenario Case

When the **Navigation** component is used, a child page component is usually imported to the home page to implement component redirection through a button. If a large online image needs to be displayed on the child page and there is no placeholder, a white block may occur in the child **Image** component for a long time after the button is clicked.

This document will describe how to use the app sandbox to pre-cache data to reduce the duration of white image blocks.

#### Before Optimization: Using the Image Component to Directly Load the Network Address

Use the **Image** component to directly load the network address.

```
@Builder
export function PageOneBuilder() {
  PageOne();
}

@Component
export struct PageOne {
  pageInfo: NavPathStack = new NavPathStack();
  @State name: string = 'pageOne';
  @LocalStorageLink('imageData') imageData: PixelMap | undefined = undefined;

  build() {
    NavDestination() {
      Row() {
        // Positive example: At this time, the Image has obtained the network image that has been loaded in advance,
        // reducing the time for white blocks to appear.
        Image(this.imageData)
          .objectFit(ImageFit.Cover)
          .width('100%')
          .height('100%')
      }
      .width('100%')
      .height('100%')
      .justifyContent(FlexAlign.Center)
    }
    .title(this.name)
  }
}
```

- When using Image to directly load an online image, you can use the .alt() method to create a placeholder before the image is successfully loaded. This avoids long-time white blocks and optimizes user experience.

- The ohos.permission.INTERNET permission is required for using online images. For details about how to request the permission, see Declaring Permissions.

#### After Optimization: Using Preloading

To display a large online image on the child page **PageOne**, you need to initiate a network request in advance using **aboutToAppear()** of the parent component. Check if the image file exists (no more network requests if the image file has been downloaded). Then, store the image data to the app sandbox. When you tap the button on the parent page to redirect to the child page **PageOne**, the request is triggered to read the decoded online image cached in the app sandbox and store the image. The **imageData** variable decorated by [@LocalStorageLink](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-localstorage#localstoragelink) is then passed to the child **Image** component to refresh data and display the image.

**Figure 2**Processing the online image flexibly using preloading to reduce the duration of white blocks

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/hk3Qk6mxQ-WHsnwEptNc6A/en-us_image_0000002823965507.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=5244C60C83AF87F417308F7F5F1A6A4B6C8B3A7454B855217C5F07877F36F42B)

1. Initiate a network request in advance using aboutToAppear() of the parent component, and tap the button on the parent page to redirect to the child page PageOne. The request is triggered to read the decoded online image cached in the app sandbox and store the image. getPixMap() is called only when the button is tapped for the first time, preventing the image file from being read repeatedly from the sandbox.
  ```
  import { fileIo } from '@kit.CoreFileKit';
  import { image } from '@kit.ImageKit';
  import { common } from '@kit.AbilityKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { httpRequest } from '../utils/NetRequest';
  
  // Obtain the path of the application file
  const uiContext: UIContext | undefined = AppStorage.get('uiContext');
  let context: common.UIAbilityContext = uiContext?.getHostContext() as common.UIAbilityContext;
  let filesDir: string = context.filesDir;
  let fileUrl: string = filesDir + '/xxx.png'; // The image's network address suffix needs to be replaced by the real url.
  let para: Record<string, PixelMap | undefined> = { 'imageData': undefined };
  let localStorage: LocalStorage = new LocalStorage(para);
  const TAG: string = '[GetPixMapFunc]';
  
  @Entry(localStorage)
  @Component
  struct MainPage {
    @State childNavStack: NavPathStack = new NavPathStack();
    @StorageProp('topRectHeight') topRectHeight: number = 0;
    @LocalStorageLink('imageData') imageData: PixelMap | undefined = undefined;
  
    async getPixMap(): Promise<void> { // Read files from the application sandbox
      try {
        let file: fileIo.File =
          fileIo.openSync(fileUrl, fileIo.OpenMode.READ_WRITE); // Open the file in a synchronous manner
        const imageSource = image.createImageSource(file.fd);
        const options: image.InitializationOptions = {
          'alphaType': 0, // transparency
          'editable': false, // Editable or not
          'pixelFormat': 3, // Pixel format
          'scaleMode': 1, // Abbreviated value
          'size': { height: 100, width: 100 }
        };
        fileIo.close(file).catch((error: BusinessError) => {
          hilog.error(0x0000, TAG, `File close error! errCode = ${error.code}, errMessage = ${error.message}.`);
        });
        this.imageData = await imageSource.createPixelMap(options);
        imageSource.release();
      } catch (error) {
        let err = error as BusinessError;
        hilog.error(0x0000, TAG,
          `Resource loading error, file or does not exist! errCode = ${err.code}, errMessage = ${err.message}.`);
      }
    }
  
    aboutToAppear(): void {
      httpRequest(); // Initiate a network request ahead of the parent component
    }
  
    aboutToDisappear(): void {
      this.imageData?.release();
      this.imageData = undefined;
    }
  
    build() {
      Navigation(this.childNavStack) {
        Column() {
          Button('push Path to pageOne', { stateEffect: true, type: ButtonType.Capsule })
            .width('80%')
            .height(40)
            .margin({ bottom: '36vp' })
            .onClick(() => {
              // Do not call getPixMap() repeatedly except for the first click to avoid reading files from the sandbox with each click.
              if (!localStorage.get('imageData')) {
                this.getPixMap();
              }
              this.childNavStack.pushPath({ name: 'pageOne' });
            })
        }
        .width('100%')
        .height('100%')
        .justifyContent(FlexAlign.End)
      }
      .backgroundColor(Color.Transparent)
      .padding({
        top: this.getUIContext().px2vp(this.topRectHeight)
      })
      .title('ParentNavigation')
    }
  }
  ```
2. Define httpRequest() in NetRequest.ets and call fileIo.access() to check whether the file exists. If the file exists, the request will not be sent and is written into the sandbox.
  ```
  import { http } from '@kit.NetworkKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { fileIo } from '@kit.CoreFileKit';
  import { common } from '@kit.AbilityKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  
  // Obtain the path of the application file
  const uiContext: UIContext | undefined = AppStorage.get('uiContext');
  let context: common.UIAbilityContext = uiContext?.getHostContext() as common.UIAbilityContext;
  let filesDir: string = context.filesDir;
  let fileUrl: string = filesDir + '/xxx.png'; // The image's network address suffix needs to be replaced by the real url.
  
  export async function httpRequest(): Promise<void> {
    fileIo.access(fileUrl, fileIo.AccessModeType.READ).then((res) => { // Check whether files exist
      if (!res) { // If the address does not exist in the sandbox, request the network image resource
        http.createHttp()
        // Please fill in a specific network image address here.
        // If you fill in the real address, you need to replace the global fileUrl with the real address suffix.
          .request('https://example.com/xxx.png',
            (error: BusinessError, data: http.HttpResponse) => {
              if (error) {
                // If the download fails, no subsequent logic is executed
                return;
              }
              // Processing data returned by network requests
              if (http.ResponseCode.OK === data.responseCode) {
                const imageData: ArrayBuffer = data.result as ArrayBuffer;
                // Save the image to the app sandbox
                readWriteFileWithStream(imageData);
              }
            }
          )
      }
    }).catch((error: BusinessError) => {
      hilog.error(0x0000, '[PreHttpRequest]',
        `file does not exist. errCode = ${error.code}, errMessage = ${error.message}.`);
    }
    )
  }
  
  // Write to the sandbox
  async function readWriteFileWithStream(imageData: ArrayBuffer): Promise<void> {
    try {
      let outputStream: fileIo.Stream = fileIo.createStreamSync(fileUrl, 'w+');
      await outputStream.write(imageData);
      outputStream.closeSync();
    } catch (error) {
      let err = error as BusinessError;
      hilog.error(0x0000, '[PreHttpRequest]', `write file failed. errCode = ${err.code}, errMessage = ${err.message}.`);
    }
  }
  ```
3. Pass the imageData variable decorated by @LocalStorageLink to the child Image component to refresh data and display the image.
  ```
  @Builder
  export function PageOneBuilder() {
    PageOne();
  }
  
  @Component
  export struct PageOne {
    pageInfo: NavPathStack = new NavPathStack();
    @State name: string = 'pageOne';
    @LocalStorageLink('imageData') imageData: PixelMap | undefined = undefined;
  
    build() {
      NavDestination() {
        Row() {
          // Positive example: At this time, the Image has obtained the network image that has been loaded in advance,
          // reducing the time for white blocks to appear.
          Image(this.imageData)
            .objectFit(ImageFit.Cover)
            .width('100%')
            .height('100%')
        }
        .width('100%')
        .height('100%')
        .justifyContent(FlexAlign.Center)
      }
      .title(this.name)
    }
  }
  ```

#### Performance Analysis

The following describes how to use trace to compare and analyze the performance before and after the optimization. You can use [DevEco Profiler](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-optimization-overview#section2012922312284) to capture trace diagrams and identify and analyze performance issues in your app.

[Before optimization]

The analysis starts when the button on the parent page is clicked, that is, **H:DispatchTouchEvent** of the trace, and ends when the first frame of the image rendering on the child page appears, that is, the first **Vsync** after the **H:CreateImagePixelMap** tag. The white block lasts 1.3s. From the time when **H:HttpRequestInner** starts to the time when **H:DownloadImageSuccess** ends, the network download takes 1.2s. When you use the **Image** component to directly load online images, it takes time to wait until the resources are loaded, which may cause a long-time white block.

**Figure 3**Directly loading an online image

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/EoVDeT2CRf6EbR7fueVrzw/en-us_image_0000002824005497.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=244C91A2C3F6CAF7E96AA0F8C83FBF4FD5824D3EF3FF6148919B4F5CAA8E821C)

[After optimization]

The analysis starts when the button on the parent page is clicked, that is, **H:DispatchTouchEvent** of the trace, and ends when the first frame of the image rendering on the child page appears, that is, the first **Vsync** after the **H:CreateImagePixelMap** tag. The white block lasts 32.6 ms. The **H:HttpRequestInner** tag takes 1.16s (time required for network download). It can be seen that preloading online images efficiently reduces the white block duration.

**Figure 4**Preloading an online image

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/I9ZnrgKMSZC2wHurfygKxQ/en-us_image_0000002795565456.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=44C9AD4BAF7B36DABAAF6A7537F90C606C80E4EC8D2837C9A40C4F770283B9B8)

The actual network download duration is affected by the network quality, and the overall difference between the network download duration before and after the optimization is within 1s. The provided performance values are for reference only.

#### Effect Comparison

| (Before optimization) Directly loading an online image | (After optimization) Preloading an online image |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/d4xjEeNAQv6B8J2Tsoo-pw/en-us_image_0000002795405522.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE6123BA106C233A84D48B76023CF6FAA153E1EBC4F63258B219945B83258643) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/T_AntHeWRRCeL2iDxLTVVw/en-us_image_0000002824005495.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=378A35B58D06A49C0FD6FB36FD8C23ACA06BC505F5E5FECE8DDC5ADEAB3CC369) |

#### Performance Comparison

The comparison data is as follows.

| Solution | White Block Duration (ms) | Description |
| --- | --- | --- |
| (Before optimization) Directly loading an online image | 1300 | Long |
| (After optimization) Preloading an online image | 32.6 | Short |

1. The test data is subject to the sample program. The obtained performance data varies with the device features and application scenarios. The provided values are for reference only.

2. This solution only moves the step of downloading and decoding online images ahead, which does not affect app data such as memory. You can manage the decoded PixelMap and implement image reuse and caching.

It can be seen that preloading online images, pre-processing network request, and reading cached data from the app sandbox reduce the duration of white image blocks, improving user experience.

#### Sample Code

- Solution for Image White Block Issue
