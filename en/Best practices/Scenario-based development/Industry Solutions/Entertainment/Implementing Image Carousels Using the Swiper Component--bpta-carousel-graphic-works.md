---
title: "Implementing Image Carousels Using the Swiper Component"
source: https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-carousel-graphic-works
fileName: bpta-carousel-graphic-works
lang: en
section: "Best practices > Scenario-based development > Industry Solutions > Entertainment"
updated: "2026-11-23 13:52:42"
---
# Implementing Image Carousels Using the Swiper Component

#### Overview

Image carousels are widely used in various apps and websites, playing a significant role in information display and user interaction. They not only maximize content presentation within limited screen space but also effectively communicate key messages to users. In app or website development, carousels can prioritize important content while deferring secondary information, allowing users to control their browsing pace. The swipe interaction also delivers a sense of discovery, thereby enhancing the user experience.

This topic demonstrates how to implement different carousel effects using the **Swiper** component in the following two scenarios:

[Using Swiper to Implement an Image-Text Portfolio](#section1461474222812): The **Swiper** component is used for an image-text portfolio that consists of images and text to dynamically display images in a carousel effect.

[Implementing a Multi-Layer Overlapping Carousel Effect](#section45251227153219): The overlapping carousel effect (visual stacking of multiple carousel layers) can create a unique visual hierarchy and interactive experience.

#### Using Swiper to Implement an Image-Text Portfolio

#### When to Use

For short video apps, it is common to display portfolios made up of images and text. These portfolios usually consist of multiple images and support both automatic carousel and manual switching.

1. In automatic carousel mode, images switch to the next one automatically at set intervals, with a bottom progress bar indicating the display duration for each image.
2. In manual switching mode, the bottom progress bar updates accordingly, changing its state to incomplete or complete as the images are swiped.

The effect is demonstrated in the figure below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/4VwdFr3CTwad9-KI9LUwcg/en-us_image_0000002824005649.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=E87AC9BF7B6E53A51A20E56279DDECF33E5BE8A977F0B5BC08B6BECFE09A483D)

#### How to Implement

An image-text carousel can be implemented using the **Swiper** component along with a custom indicator. Since the default indicator of the **Swiper** component cannot be customized, a separate implementation is required.

Use the [Swiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper) component to implement the image area. After passing image data to the **Swiper** component, set its attributes to implement automatic image carousel.

1. Set the loop attribute to control whether to enable loop playback. The default value is true. When loop is set to true, the first page automatically switches to the next one, and the last page loops back to the first one. When it is set to false, loop playback is disabled.
2. Set the autoPlay attribute to control whether to enable automatic playback for child component switching. The default value is false. When autoPlay is set to true, automatic playback is enabled.
3. Set the interval attribute to specify the playback interval between child components. The default value is 3000, in milliseconds.
4. Set the indicator attribute to false to disable the built-in pagination indicator styling of the Swiper component.

The bottom pagination indicator (progress bar) has three states: incomplete, complete, and advancing.

1. To implement the progress bar layout, you can use the stack layout (Stack) together with the Row container.
2. To achieve the effect that the progress bar slowly advances to match the image display duration, you can add a property animation to the Row container and set the duration to match the image playback time.
3. To switch the indicator state, you can compare currentIndex of the current image with the index of the indicator. If currentIndex is greater than index, set the indicator to the complete state. Otherwise, set it to the incomplete state. To achieve the switch between these two states, you can set the background color of the pagination indicators to Color.White or Color.Grey.

#### How to Develop

1. Set the [loop](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper#loop), [autoPlay](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper#autoplay), [interval](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper#interval), and [indicator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper#indicator) properties for the **Swiper** component. Without any swipe gestures, the images will cycle automatically and switch to the next one every 3 seconds.
  ```
  Swiper(this.swiperController) {
    LazyForEach(this.data, (item: PhotoData, index: number) => {
      Image($r(`app.media.` + item.id))
        .width(this.foldStatus === 2 ? '100%' : '70%')
        .height('100%')
    }, (item: PhotoData) => JSON.stringify(item))
  }
  .autoPlay(true)
  //.autoPlay(this.slide ? false : true)
  .loop(this.slide ? false : true)
  .interval(3000)
  .indicator(false)
  ```
  The figure below shows the effect.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/ra2HniD9QDehhqXhrNJKPg/en-us_image_0000002795565616.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=37F4B85529F2A1C824158D1581537E9DA1292218B0645D6A36EE434C1CBFFF06)
2. Create a custom pagination indicator component **progressComponent**. In the code, **this.progressData** is an array of images, **this.currentIndex** is the index of the currently played image in the array, and **index** is the index of the image matching the pagination indicator in the array. When **this.currentIndex** is greater than **index**, the progress bars of all images ranging from index 0 to **index** in the image array are all complete.
  ```
  @Builder
  progressComponent() {
    Row({ space: 5 }) {
      ForEach(this.progressData, (item: PhotoData, index: number) => {
        Stack({ alignContent: Alignment.Start }) {
          // Use the cascading component to stack progress bars of different styles together
          // ...
          Row()
            .zIndex(1)
            .width(this.currentIndex === index ? '100%' : '0')
            .height(2)
            .borderRadius(2)
            .backgroundColor(Color.White)
            // Add a growth animation to the progress bar
            .animation({
              duration: this.currentIndex === index ? this.duration : 0,
              curve: Curve.Linear,
              iterations: 1,
              playMode: PlayMode.Normal
            })
          // ...
        }
        .layoutWeight(1)
      }, (item: PhotoData) => JSON.stringify(item))
    }
    .width('100%')
    .height(50)
  }
  ```
  The figure below shows the effect.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/tGevuC7JQE-zQEtMmCEYSA/en-us_image_0000002824005651.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=8858874C94450F7D81F79E58C913E9D0FD7F5E6641130ED0864F0DA423F15885)
3. In the Swiper code in step 1, uncomment **.autoPlay(this.slide ?** **false : true)** and comment out **.autoPlay(true)**. When a swipe-to-switch gesture is performed, automatic carousel and loop playback should be disabled. In this case, you need to add the [onGestureSwipe](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper#ongestureswipe10) event to the **Swiper** component to determine whether the page slides with gestures. **slide** is a Boolean value that determines whether the page slides with gestures. Its default value is **false**. If it set to **true**, the page slides with gestures. When a swipe-to-switch gesture is performed, **autoPlay** and **loop** are set to **false**, that is, automatic carousel and loop playback are disabled. To maintain automatic loop carousel after a manual image switch, delete the slide-related code snippet.
  ```
  Swiper(this.swiperController) {
    // ...
  }
  // ...
  .onGestureSwipe((index: number, extraInfo: SwiperAnimationEvent) => {
    this.slide = true;
  })
  ```
  The figure below shows the effect.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/18/v3/-IUssw0bREOwLySEV6isCg/en-us_image_0000002795405678.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=4CFDC0653E94FDFEFBFD5C431BA92D79B3677B270DDA5846430D9E8C817A6100)
4. Adapt to foldable screens. In the **aboutToAppear** lifecycle function, obtain whether the device is foldable and its folding state, then set the width and height of **Swiper** based on the device type and folding state. Bind the change callback event. When the page changes, the callback is triggered to update the folding state in real time.
  ```
  aboutToAppear(): void {
    try {
      this.isFoldable = display.isFoldable();
      // Get the foldable screen status
      let foldStatus: display.FoldStatus = display.getFoldStatus();
      if (this.isFoldable) {
        this.foldStatus = foldStatus;
        let callback: Callback<number> = () => {
          let data: display.FoldStatus = display.getFoldStatus();
          this.foldStatus = data;
        }
        // Monitor the changes in the unfolded status of the foldable screen
        display.on('change', callback);
      }
    } catch (error) {
      let err = error as BusinessError;
      hilog.error(0x0000, 'ImageSwitch', `getFoldStatus failed. code=${err.code}, message=${err.message}`);
    }
    let list: PhotoData[] = [];
    for (let i = 1; i <= 7; i++) {
      let newPhotoData = new PhotoData();
      newPhotoData.id = i;
      list.push(newPhotoData);
    }
    this.progressData = list;
    this.data = new DataSource(list);
  
    // ...
  }
  ```
  If **foldStatus** is **2**, the device is folded.

#### Implementing a Multi-Layer Overlapping Carousel Effect

#### When to Use

The overlay effect in image carousels, achieved through visual stacking or interactive content animation, can significantly enhance information richness and immersive user experience. While carousel images typically cycle sequentially, an overlapping display, where the currently shown image overlays the previous one, can provide users with a smoother and more seamless transition experience.

The figure below shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/ml--B3c7Qt-A6KiO6Q9WFA/en-us_image_0000002795405676.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C4254DE98C0A2AD346724D9305791979CD0A189636DBE90D56C7BF048D22B6C)

#### How to Implement

The [stack layout](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-stack-layout) can be used to achieve image overlay; image switching can be implemented with swipe gestures; and corresponding switching animations can be added via **animateTo**. These are achieved by adding the following properties to the images:

- zIndex: sets the stacking order of components. The larger the zIndex value, the higher the display level, that is, components with a larger zIndex will overlay on top of those with a smaller zIndex.
- visibility: controls the display or hiding of an image. If the value is Visibility.Hidden, the image is hidden but participates in layout and occupies space. If the value is Visibility.Visible, the image is displayed. If the value is Visibility.None, the image is hidden but does not participate in layout and does not occupy space.
- scale: controls image scaling. You can set the scaling ratio of the X, Y, and Z axes separately. The default value is 1.

#### How to Develop

1. Use the **Stack** component to stack images and set the **zIndex**, **visibility**, and **scale** properties.
  ```
  Stack({ alignContent: Alignment.Start }) {
    ForEach(this.data, (item: string, index: number) => {
      Column() {
        Text(item)
          .fontSize(30)
          .fontColor(Color.Blue)
      }
      .zIndex(this.zIndexArray[index])
      .visibility(this.visibleArray[index])
      .opacity(this.opacityArray[index])
      .backgroundColor(Color.Pink)
      .width(this.sizeArray[index].width)
      .height(this.sizeArray[index].height)
      .offset({ x: this.offsetXArray[index], y: 0 })
      .scale(this.scaleArray[index])
    }, (item: string, index: number) => `${item}index`)
  }
  .onAppear(() => { // It is called only once after mounting
    this.isAppear = true;
  })
  ```
2. Listen for left and right swipe gestures on the **Stack** container, and execute the image animation switch within the gesture callback.
  ```
  .gesture(
    PanGesture(this.panOption)
      .onActionStart((event: GestureEvent) => {
        clearInterval(timerId); // Stop looping playback
        this.isStart = false;
        this.visibleArray[this.currentIndexArray[3]] = Visibility.Visible;
      })
      .onActionUpdate((event: GestureEvent) => {
        if (!event) {
          return;
        }
        let distanceScl: number = 0;
        let index0 = this.currentIndexArray[PageIndex.FIRSTPAGE];
        // The animation effect of the top card
        this.offsetXArray[index0] = event.offsetX;
        if (this.offsetXArray[index0] < 0) { // Left
          distanceScl = this.offsetXArray[index0] > -OFFSET_DISTANCE_4_FADE_THREHOLD ?
            1.0 + this.offsetXArray[index0] / OFFSET_DISTANCE_4_FADE_THREHOLD : 0;
        } else { // right
          distanceScl = this.offsetXArray[index0] < OFFSET_DISTANCE_4_FADE_THREHOLD ?
            1.0 - this.offsetXArray[index0] / OFFSET_DISTANCE_4_FADE_THREHOLD : 0;
        }
  
        // The animation effect of the second-layer card
        let index1 = this.currentIndexArray[PageIndex.SCENDPAGE];
        this.changeSubPageWhenUpdate(index1, PageIndex.SCENDPAGE, distanceScl, true, true);
  
        // The animation effect of three layers of cards
        let index2 = this.currentIndexArray[PageIndex.THRIDPAGE];
        this.changeSubPageWhenUpdate(index1, PageIndex.THRIDPAGE, distanceScl, true, true);
  
        // The animation effect of four layers of cards
        let index3 = this.currentIndexArray[PageIndex.FOURTHPAGE];
        this.changeSubPageWhenUpdate(index1, PageIndex.FOURTHPAGE, distanceScl, false, true);
      })
      .onActionEnd((event: GestureEvent) => { // Lift your finger
        if (!event) {
          return;
        }
        this.getUIContext().animateTo({
          duration: 200,
          curve: Curve.Linear,
          onFinish: () => { // After the animation effect ends, assign status values to each card to ensure that every component is in the correct state
            // Within the range that triggers the switch page
            if (Math.abs(this.offsetXArray[this.currentIndexArray[PageIndex.FIRSTPAGE]]) <
              OFFSET_DISTANCE_4_SWICH_THREHOLD) {
              this.visibleArray[this.currentIndexArray[PageIndex.FIRSTPAGE]] = Visibility.Visible;
              this.visibleArray[this.currentIndexArray[PageIndex.FOURTHPAGE]] = Visibility.None;
            } else { // Update the status outside the range that triggers the switch page
              this.changePagePropertyWhenFinished();
            }
          }
        }, () => {
          if (this.offsetXArray[this.currentIndexArray[PageIndex.FIRSTPAGE]] > OFFSET_DISTANCE_4_SWICH_THREHOLD ||
            event.velocityX > SWITCH_PAGE_VELOCITY_THREHOLD) { // Fade out of the page to the right
            this.changePageWhenEnd(OFFSET_DISTANCE_4_FADE_THREHOLD, true, true);
          } else if (this.offsetXArray[this.currentIndexArray[PageIndex.FIRSTPAGE]] <
            -OFFSET_DISTANCE_4_SWICH_THREHOLD || event.velocityX < -SWITCH_PAGE_VELOCITY_THREHOLD) { // Fade out of the page to the left
            this.changePageWhenEnd(OFFSET_DISTANCE_4_FADE_THREHOLD, true, false);
          } else {
            this.changePageWhenEnd(0, false, true); // Return
          }
        })
      })
  )
  ```

#### FAQs

#### How Do I Implement the Swipe-Left-to-Load-More Effect Using Swiper?

To achieve the swipe-left-to-load-more effect, listen for how much the swipe gesture exceeds the edge (after reaching it), and bind the target service logic to be triggered when the swipe distance surpasses a predefined threshold.

For example, in the **onGestureSwipe()** callback, you can determine the current index and offset, and populate new data once the offset exceeds the specified distance.

```
@Entry
@Component
struct MySwiper {
  private swiperController: SwiperController = new SwiperController();
  private ind: number = 1;
  @State list: number[] = [];

  aboutToAppear(): void {
    for (let i = 0; i <= 3; i++) {
      this.list.push(this.ind);
      this.ind += 1;
    }
  }

  build() {
    Column({ space: 5 }) {
      Swiper(this.swiperController) {
        ForEach(this.list, (item: string) => {
          Text(item.toString())
            .width('90%')
            .height(160)
            .backgroundColor(0xAFEEEE)
            .textAlign(TextAlign.Center)
            .fontSize(30)
        }, (item: string) => item)
      }
      .cachedCount(2)
      .index(1)
      .autoPlay(false)
      .interval(4000)
      .loop(false)
      .indicatorInteractive(true)
      .duration(1000)
      .itemSpace(0)
      .curve(Curve.Linear)
      .onGestureSwipe((index: number, extraInfo: SwiperAnimationEvent) => {
        if (index === this.list.length - 1) {
          if (extraInfo.currentOffset < -50) {
            this.getUIContext().getPromptAction().showToast({ message: '< -50' });
            for (let i = 4; i <= 6; i++) {
              this.list.push(this.ind);
              this.ind += 1;
            }
          }
        }
      })
    }
    .width('100%')
    .margin({ top: 5 })
  }
}
```

#### How Do I Resolve Gesture Conflicts in Nested Swiper Components?

The parent component can intervene in the gesture response behavior of child components. Gesture conflicts can be resolved through enhanced gesture interception capability. Specifically, perform the gesture judgment in the **onGestureRecognizerJudgeBegin()** callback to handle the corresponding service logic and avoid conflicts.

```
@Component
struct MySwiper {
  @State swiperIndex: number = 0;
  @State item: number = 0;

  build() {
    Swiper() {
      ForEach([0, 1, 2], (item2: number) => {
        Text(this.item.toString() + item2.toString())
          .width('100%')
          .height(160)
          .backgroundColor(0xAFEEEE)
          .textAlign(TextAlign.Center)
          .fontSize(30)
      })
    }
    .onGestureRecognizerJudgeBegin((event: BaseGestureEvent, current: GestureRecognizer) => {
      if (current.isBuiltIn() && current.getType() == GestureControl.GestureType.PAN_GESTURE) {
        let panEvent = event as PanGestureEvent;
        if (this.swiperIndex === 0) {
          if (panEvent.velocityX > 0) {
            return GestureJudgeResult.REJECT
          }
        } else if (this.swiperIndex === 2) {
          if (panEvent.velocityX < 0) {
            return GestureJudgeResult.REJECT
          }
        }
      }
      return GestureJudgeResult.CONTINUE;
    })
    .index($$this.swiperIndex)
  }
}
```

#### Sample Code

- Implementing the Carousel Layout Using the Swiper Component
