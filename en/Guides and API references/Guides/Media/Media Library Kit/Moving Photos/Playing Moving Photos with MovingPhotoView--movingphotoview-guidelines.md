---
title: "Playing Moving Photos with MovingPhotoView"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/movingphotoview-guidelines
fileName: movingphotoview-guidelines
lang: en
section: "Guides and API references > Guides > Media > Media Library Kit > Moving Photos"
updated: "2026-12-02 11:47:37"
---
# Playing Moving Photos with MovingPhotoView

The system provides the **MovingPhotoView** component, which can be used to play moving photos in social networking and gallery applications.

#### Constraints

The restrictions on using the **MovingPhotoView** component are as follows:

- Currently, live properties cannot be set.
- Currently, the ArkUI [expandSafeArea](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-expand-safe-area#expandsafearea) cannot be set.
- When this component is long pressed to trigger playback, the component area is zoomed in to 1.1 times.
- This component uses [AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer) to play moving photos. A maximum of three AVPlayers can be used at the same time. Otherwise, frame freezing may occur.

#### How to Develop

1. Import modules.
  - MovingPhotoViewAttribute is essential for configuring the MovingPhotoView component. In API version 21 and earlier, you must manually import MovingPhotoViewAttribute after importing the MovingPhotoView component. Otherwise, a compilation error is reported. However, starting from API version 22, the compilation toolchain automatically imports MovingPhotoViewAttribute when it detects the MovingPhotoView component, so manual import is no longer necessary.
  - After MovingPhotoViewAttribute is imported, DevEco Studio displays it as grayed out, but this does not affect its usage.
  API version 21 and earlier:
  ```
  //import { MovingPhotoView, MovingPhotoViewController, MovingPhotoViewAttribute } from '@kit.MediaLibraryKit';
  ```
  API version 22 and later:
  ```
  import { MovingPhotoView, MovingPhotoViewController } from '@kit.MediaLibraryKit';
  ```
2. Obtain a [MovingPhoto](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-movingphoto) object.
  Use the **photoAccessHelper** APIs to create or obtain a moving photo object. The **MovingPhotoView** receives only the constructed moving photo object.
  For details about how to create and obtain a moving photo object, see [Accessing and Managing Moving Photo Assets](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-movingphoto).
  ```
  @State src: photoAccessHelper.MovingPhoto | undefined = undefined
  ```
3. Create a [MovingPhotoViewController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-multimedia-movingphotoview#movingphotoviewcontroller) to control the playback status (such as playing or stopping) of the moving photo.
  ```
  controller: MovingPhotoViewController = new MovingPhotoViewController();
  ```
4. Create a MovingPhotoView instance.
  The values in the following sample code are only examples. For details about the value range of each parameter, see [@ohos.multimedia.movingphotoview](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-multimedia-movingphotoview).
  ```
  // For API version 21 and earlier, import as follows: import { photoAccessHelper, MovingPhotoView, MovingPhotoViewController, MovingPhotoViewAttribute } from '@kit.MediaLibraryKit';
  // For API version 22 and later, import as follows:
  // import { photoAccessHelper, MovingPhotoView, MovingPhotoViewController } from '@kit.MediaLibraryKit';
  
  @Entry
  @Component
  struct Index {
    @State src: photoAccessHelper.MovingPhoto | undefined = undefined
    // ...
    @State isMuted: boolean = false
    controller: MovingPhotoViewController = new MovingPhotoViewController();
  
    // ...
  
    build() {
      Column() {
        // ...
  
        MovingPhotoView({
          movingPhoto: this.src,
          controller: this.controller
        })
          // Whether to play muted. Controlled by a button here. The default value is false, meaning unmuted playback.
          .muted(this.isMuted)
          // Video display mode. The default value is Cover.
          .objectFit(ImageFit.Cover)
          // Triggered when playback starts.
          .onStart(() => {
            console.info('onStart');
          })
          // Triggered when playback ends.
          .onFinish(() => {
            console.info('onFinish');
          })
          // Triggered when playback stops.
          .onStop(() => {
            console.info('onStop')
          })
          // Triggered when an error occurs.
          .onError(() => {
            console.error('onError');
          })
        // ...
   
        Row() {
          // Button: Start playback.
          Button('PLAY')
            .onClick(() => {
              this.controller.startPlayback()
            })
            .margin(5)
          // Button: Stop playback.
          Button('STOP')
            .onClick(() => {
              this.controller.stopPlayback()
            })
            .margin(5)
          // ...
        }
        .alignItems(VerticalAlign.Center)
        .justifyContent(FlexAlign.Center)
        .height('15%')
      }
      // ...
    }
  }
  ```

#### Effect

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/HniVZ9zfSz2pC6yhKtihGg/en-us_image_0000002800270044.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130451Z&HW-CC-Expire=31536000000&HW-CC-Sign=BF870AE221A9EEAA95E51BB7B86CB2FF66D4BC00CB5B1234BCDFAEE1018FB647)
