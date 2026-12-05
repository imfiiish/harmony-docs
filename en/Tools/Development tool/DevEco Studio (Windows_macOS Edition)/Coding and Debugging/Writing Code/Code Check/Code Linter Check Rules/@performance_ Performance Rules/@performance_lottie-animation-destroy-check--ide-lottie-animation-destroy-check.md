---
title: "@performance/lottie-animation-destroy-check"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-lottie-animation-destroy-check
fileName: ide-lottie-animation-destroy-check
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @performance: Performance Rules"
updated: "2026-12-03 06:51:59"
---
# @performance/lottie-animation-destroy-check

Destroy Lottie animations correctly.

After an animation is loaded to the memory using Lottie (typically through **lottie.loadAnimation**), it is important to destroy it when it has finished executing, to reduce resource wastage and the impact on performance. Specifically, at an appropriate time (for example, **onDisAppear**, **onPageHide**, or **aboutToDisappear**), call the **destroy** method of **animationItem** to destroy a single animation or call the **lottie.destroy()** method to destroy all animations on the current page.

In memory optimization scenarios, modify the code according to this rule whenever possible.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@performance/lottie-animation-destroy-check": "suggestion",
  }
}
```

#### Options

This rule is not configurable.

#### Example 1 of Correct Code

```
import lottie from '@ohos/lottie';   // Ensure that the @ohos/lottie dependency is installed before import.
import { AnimationItem } from '@ohos/lottie';    // Ensure that the @ohos/lottie dependency is installed before import.

const FRAME_START: number = 60;
const FRAME_END: number = 120;

@Entry
@Component
struct LottieAnimation1 {
  private politeChickyController: CanvasRenderingContext2D = new CanvasRenderingContext2D();
  private politeChicky: string = 'politeChicky';
  private politeChickyPath: string = 'media/politeChicky.json';
  private animateItem?: AnimationItem;

  build() {
    Canvas(this.politeChickyController)
      .width(160)
      .height(160)
      .borderRadius(3)
      .onReady(() => {
        this.animateItem = lottie.loadAnimation({
          container: this.politeChickyController,
          renderer: 'canvas',
          loop: true,
          autoplay: true,
          name: this.politeChicky,
          path: this.politeChickyPath,
          initialSegment: [FRAME_START, FRAME_END]
        })
      })
      .onDisAppear(() => {
        this.animateItem?.destroy();// Only one animation is loaded. You can use the destroy method of animateItem.
      })
  }
}
```

#### Example 2 of Correct Code

```
import lottie from '@ohos/lottie';
import { AnimationItem } from '@ohos/lottie';

// Starting frame of the animation.
const FRAME_START: number = 60; 
// End frame of the animation.
const FRAME_END: number = 120; 

@Entry
@Component
struct LottieAnimation2 {
  private politeChickyController: CanvasRenderingContext2D = new CanvasRenderingContext2D();
// Animation name.
  private politeChicky: string = 'politeChicky'; 
  // Path of the animation resource file in the HAP file. The resource file must be in JSON format.
  private politeChickyPath: string = 'media/politeChicky.json'; 
  private animateItem: AnimationItem | null = null;

  build() {
    Canvas(this.politeChickyController)
      .width(160)
      .height(160)
      .borderRadius(3)
      .onReady(() => {
        this.animateItem = lottie.loadAnimation({
          container: this.politeChickyController,
          renderer: 'canvas',
          loop: true,
          autoplay: true,
          name: 'anim_name1',
          path: this.politeChickyPath,
          initialSegment: [FRAME_START, FRAME_END]
        })
      })
      .onClick(() => {
        this.animateItem = lottie.loadAnimation({
          container: this.politeChickyController,
          renderer: 'canvas',
          loop: true,
          autoplay: true,
          name: 'anim_name2',
          path: this.politeChickyPath,
          initialSegment: [FRAME_START, FRAME_END]
        })
      })
  }

  onPageHide(): void {
    lottie.destroy();
  }
}
```

#### Example 1 of Incorrect Code

```
import lottie from '@ohos/lottie';
import { AnimationItem } from '@ohos/lottie';

const FRAME_START: number = 60;
const FRAME_END: number = 120;

@Entry
@Component
struct LottieAnimation1 {
  private politeChickyController: CanvasRenderingContext2D = new CanvasRenderingContext2D();
  private politeChicky: string = 'politeChicky';
  private politeChickyPath: string = 'media/politeChicky.json';
  private animateItem?: AnimationItem;

  build() {
    Canvas(this.politeChickyController)
      .width(160)
      .height(160)
      .backgroundColor(Color.Gray)
      .borderRadius(3)
      .onReady(() => {
        // Alert
        this.animateItem = lottie.loadAnimation({
          container: this.politeChickyController,
          renderer: 'canvas',
          loop: true,
          autoplay: true,
          name: this.politeChicky,
          path: this.politeChickyPath,
          initialSegment: [FRAME_START, FRAME_END]
        })
      })
  }
}
```

#### Example 2 of Incorrect Code

```
import lottie from '@ohos/lottie';
import { AnimationItem } from '@ohos/lottie';

// Starting frame of the animation.
const FRAME_START: number = 60; 
// End frame of the animation.
const FRAME_END: number = 120; 

// loadAnimation is called multiple times, but the animation is destroyed once in onDisAppear.
@Entry
@Component
struct LottieAnimation4 {
  private politeChickyController: CanvasRenderingContext2D = new CanvasRenderingContext2D();
// Animation name.
  private politeChicky: string = 'politeChicky'; 
  // Path of the animation resource file in the HAP file. The resource file must be in JSON format.
  private politeChickyPath: string = 'media/politeChicky.json'; 
  private animateItem: AnimationItem | null = null;
  // Initialize the number of playback times.
  @State times: number = 0; 

  build() {
    Stack({ alignContent: Alignment.TopStart }) {
      // Animation.
      Canvas(this.politeChickyController)
        .width(160)
        .height(160)
        .backgroundColor(Color.Gray)
        .borderRadius(3)
        .onReady(() => {
          this.animateItem = lottie.loadAnimation({
            container: this.politeChickyController,
            renderer: 'canvas',
            loop: true,
            autoplay: true,
            name: this.politeChicky,
            path: this.politeChickyPath,
            initialSegment: [FRAME_START, FRAME_END]
          })
        })
        .onClick(() => {
          this.animateItem = lottie.loadAnimation({
            container: this.politeChickyController,
            renderer: 'canvas',
            loop: true,
            autoplay: true,
            name: this.politeChicky,
            path: this.politeChickyPath,
            initialSegment: [FRAME_START, FRAME_END]
          })
          this.times++;
        })
        .onDisAppear(()=> {
          // Report the animateItem here with a different description. If the animation name cannot be found, use lottie.destroy() instead.
          this.animateItem?.destroy();
        })
      // Text for responding to the animation.
      Text('text')
        .fontSize(16)
        .margin(10)
        .fontColor(Color.White)
    }.margin({ top: 20 })
  }
}
```

#### Example 3 of Incorrect Code

```
import lottie from '@ohos/lottie';
import { AnimationItem } from '@ohos/lottie';

// Starting frame of the animation.
const FRAME_START: number = 60; 
// End frame of the animation.
const FRAME_END: number = 120; 

// If the destroy method is called but not all animations are destroyed, an error is reported.
@Entry
@Component
struct LottieAnimation5 {
  private politeChickyController: CanvasRenderingContext2D = new CanvasRenderingContext2D();
// Animation name.
  private politeChicky: string = 'politeChicky'; 
  // Path of the animation resource file in the HAP file. The resource file must be in JSON format.
  private politeChickyPath: string = 'media/politeChicky.json'; 
  private animateItem: AnimationItem | null = null;

  build() {
    Canvas(this.politeChickyController)
      .width(160)
      .height(160)
      .backgroundColor(Color.Gray)
      .borderRadius(3)
      .onReady(() => {
        this.animateItem = lottie.loadAnimation({
          container: this.politeChickyController,
          renderer: 'canvas',
          loop: true,
          autoplay: true,
          name: 'anim_name1',
          path: this.politeChickyPath,
          initialSegment: [FRAME_START, FRAME_END]
        })
      })
      .onClick(()=> {
        this.animateItem = lottie.loadAnimation({
          container: this.politeChickyController,
          renderer: 'canvas',
          loop: true,
          autoplay: true,
          name: 'anim_name2',
          path: this.politeChickyPath,
          initialSegment: [FRAME_START, FRAME_END]
        })
      })
      .onDisAppear(()=>{
        // Only one animation is destroyed.
        lottie.destroy('anim_name2');
      })
  }
}
```

#### Rule Set

```
plugin:@performance/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
