---
title: "@performance/hp-arkui-suggest-use-effectkit-blur"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hp-arkui-suggest-use-effectkit-blur
fileName: ide-hp-arkui-suggest-use-effectkit-blur
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @performance: Performance Rules"
updated: "2026-12-03 06:51:59"
---
# @performance/hp-arkui-suggest-use-effectkit-blur

Use effectKit.createEffect to create a blur effect.

In common frame loss scenarios, modify the code according to this rule whenever possible.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@performance/hp-arkui-suggest-use-effectkit-blur": "suggestion",
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
// Import the image module.
import image from '@ohos.multimedia.image';
// Import the effectKit module.
import effectKit from '@ohos.effectKit';

@Entry
@Component
struct MyComponent {
  // Set whether to show the full-screen modal page. Used for static blur.
  @State isShowStaticBlur: boolean = false;
  // PixelMap instance
  @State pixelMap: image.PixelMap | undefined = undefined;
  // ImageSource instance
  imgSource: image.ImageSource | undefined = undefined;

  // Static blur
  async staticBlur() {
    // Obtain the resourceManager object.
    let resourceMgr = this.getUIContext()?.getHostContext()?.resourceManager;
    // Obtain the images in the rawfile directory.
    const fileData = await resourceMgr?.getRawFileContent('startIcon.png');
    // Create an instance.
    let buffer = fileData?.buffer.slice(0);
    if (buffer) {
      // Create an ImageSource instance.
      this.imgSource = image.createImageSource(buffer);
    }
    // Image initialization options.
    let opts: image.InitializationOptions = {
      // Whether the image is editable.
      editable: true,
      // Pixel format. 3: RGBA_8888
      pixelFormat: 3,
      // Image size.
      size: {
        height: 4,
        width: 6
      }
    };
    // Create a PixelMap instance.
    await this.imgSource?.createPixelMap(opts).then((pixelMap: image.PixelMap) => {
      // Blur radius.
      const blurRadius = 1;
      // Create a Filter instance.
      let headFilter = effectKit.createEffect(pixelMap);
      if (headFilter != null) {
        // Set static blur. Add the blur effect to the filter linked list.
        headFilter.blur(blurRadius);
        // Obtain image.PixelMap of the source image to which the filter linked list is added.
        headFilter.getEffectPixelMap().then((pixelMap: image.PixelMap) => {
          this.pixelMap = pixelMap;
        });
      }
    })
  }

  // Set a static blurred modal page for the image.
  @Builder
  staticBlurBuilder() {
    Stack() {
      Image(this.pixelMap)
        .width('100%')
        .height('100%')
        .objectFit(ImageFit.Fill)
      Button('close')
        .fontSize(20)
        .onClick(() => {
          this.isShowStaticBlur = false;
        })
    }
    .width('100%')
    .height('100%')
  }

  build() {
    Column({ space: 10 }) {
      Button('Static Blur')
        .onClick(() => {
          this.isShowStaticBlur = true;
          // Set static blur.
          this.staticBlur();
        })
        .bindContentCover(this.isShowStaticBlur, this.staticBlurBuilder(), {
          // Modal transition type. DEFAULT indicates slide-up and slide-down animation.
          modalTransition: ModalTransition.DEFAULT
        })
    }
    .width('100%')
    .height('100%')
    .justifyContent(FlexAlign.Center)
  }
}
```

#### Example of Incorrect Code

```
@Entry
@Component
struct MyComponent {
  build() {
    Column({ space: 10 }) {
      // Blur the image without using effectKit.createEffect.
      Text('Image blur').fontSize(15).fontColor(0xCCCCCC).width('90%')
      Image('resources/base/media/sss001.jpg')
        .blur(1)
        .border({ width: 1 })
        .borderStyle(BorderStyle.Dashed)
        .aspectRatio(1)
        .width('90%')
        .height(40)

      // Blur the background using effectKit.createEffect.
      Text('backdropBlur').fontSize(15).fontColor(0xCCCCCC).width('90%')
      Text()
        .width('90%')
        .height(40)
        .fontSize(16)
        .backdropBlur(3)
        .backgroundImage('/pages/attrs/image/image.jpg')
        .backgroundImageSize({ width: 1200, height: 160 })
    }.width('100%').margin({ top: 5 })
  }
}
```

#### Rule Set

```
plugin:@performance/recommended
plugin:@performance/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
