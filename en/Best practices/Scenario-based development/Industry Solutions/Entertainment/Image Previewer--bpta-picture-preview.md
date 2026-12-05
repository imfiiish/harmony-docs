---
title: "Image Previewer"
source: https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-picture-preview
fileName: bpta-picture-preview
lang: en
section: "Best practices > Scenario-based development > Industry Solutions > Entertainment"
updated: "2026-11-23 13:52:42"
---
# Image Previewer

#### Overview

The image previewer development is usually involved when you develop an application. In many everyday applications, the image previewer is a key component for improving user experience. It allows users to preview images before uploading, sharing, or editing them to ensure that the image quality and effect meet expectations. This section will delve into several complex scenarios in the implementation of image previewers, specifically including: how to make images interact with gestures, how to calculate and reasonably limit the boundaries of images, and how to resolve conflicts between the **Swiper** component and swipe gestures.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/Mg5pwFmYQRiU67gBXAsPhQ/en-us_image_0000002795404650.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=6CB17769E534E6A639352FDFD4036A8E81476F4EE92BC47901089F57CA3080FE)

#### Implementation Principles

#### Scenario

The image previewer supports the following basic gestures:

1. Pinch gesture for scaling images
2. Double-tap gesture for switching between the thumbnail mode and full-size mode
3. Swipe left and right gestures for browsing images in full-size mode
4. Tap or swipe gesture on the image indicator for updating the main image

The image is scaled by using the matrix transformation function **matrix4**, and the image is translated by using the **translate** attribute.

#### Key Technologies

The image viewing function of the image previewer is mainly implemented in full-size mode, and the interaction operations are relatively complex. The following briefly describes a manner of processing and calculating basic gestures in full-size mode.

**Principles of gesture-based interaction**

The gesture-based interaction is subdivided into gesture-based translation and gesture-based scaling.

In gesture-based translation, no matter how users swipe on the screen, the touch point maintains a constant relative position on the image. In gesture-based scaling, as the image scales according to the users' gesture, the center point of the gesture remains fixed relative to the screen coordinates and also maintains a constant relative position on the image. As shown in the following figure, the blue, orange, and gray areas represent the screen, the initial image, and the enlarged image, respectively.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/EvFSDJloSBSuKHA4DfdLNQ/en-us_image_0000002823964645.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=2F4BF5B04131539A815558F77DB813B06EC4BFA999B1F0ADA43ED0074240AC70)

Assume that the current image position is <lastScale, offsetX, offsetY>, the original width and height of the component are <w, h>, the scaling value is scale, the center point percentage for scaling is <centerX, centerY>, the offset is <offX, offY>, and the calculated end position is <scale', offsetX', offsetY'>.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/-beCr1hmSmSPibEwnzQzFg/en-us_image_0000002795404654.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=0BC28F0A654D4F83862D55BC7C478A03F731BA3B2A070848831D0C5F7DE6F065)

Assume that no offset occurs during scaling. As shown in the preceding figures, the blue rectangular represents the component when the interaction starts, and the orange rectangular represents the component when the interaction ends. If the scaling center is in the center of the image (Figure 1), the final offset of the component does not change. If the scaling center is on the leftmost edge (Figure 3), during scaling up, the center of the entire component shifts to the right. Therefore, the final position of the image can be calculated. Question marks in Figure 2 and Figure 3 represent the offsets of the image, and the orange dot in the figures represents the center point of an image scaling operation. In the following formula, 0.5 indicates the percentage position of the image center, that is, 50% = 0.5.

- scale' = Scaling value at the end of the previous gesture × Scaling value of the current image.
  = lastScale × scale
- offsetX' = Offset caused by translation + Offset caused by the scaling center not in the image center
  = (offsetX + offX) + (0.5 – centerX) × Difference of the component sizes
  = (offsetX + offX) + (0.5 – centerX) × (w × lastScale – w × lastScale × scale)
  = (offsetX + offX) + (0.5 – centerX) × w × (scale – 1) × lastScale
  = (offsetX + offX) + (0.5 – centerX) × w × (1 – scale) × lastScale
- offsetY' = Offset caused by translation + Offset caused by the scaling center not in the image center
  = (offsetY + offY) + (0.5 – centerY) × h × (1 – scale) × lastScale
  Calculate the scaling center percentage position <centerX, centerY>. As shown in the following figure, the orange part indicates the device screen. The coordinates (x, y) of the touch point are relative to the upper left corner of the screen (assuming that the component is displayed in full screen).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/q3yDb1kMTECatVkvq6z3IQ/en-us_image_0000002824004629.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=D2DA2329FC15BE31B9E5015D628ACD9ECADBE0D87FD9E872371227EBD3925689)
- centerX = (x – imgX)/imgWidth
  = (Coordinate of the touch point x – Coordinate of the upper left corner of the image in the X direction)/Image width
  = (Coordinate of the touch point x – ((Component screen width – Width of the current image)/2 + Last offset of the image in the X direction))/Image width
- centerY = ( y – imgY)/imgHeight
  = (Coordinate of the touch point y – Coordinate of the upper left corner of the image in the Y direction)/Image height
  = (Coordinate of the touch point y – ((Component screen height – Height of the current image)/2 + Last offset of the image in the Y direction))/Image height

**Principle of boundary restriction**

Boundary calculation involves two aspects: calculating the current image display boundaries and determining the offset range.

- Calculating the current image display boundaries helps determine the image's position relative to the display area, checking whether the image's edges are aligned with the display area's boundaries. If they are aligned, further dragging in that direction should be disabled.
- During translation or scaling, it's essential to restrict the offset to prevent the image from being moved out of the display area or leaving black borders around the image after the gesture ends. In principle, the range of offset (in both x and y directions) is fixed for a given scale. Therefore, during gesture interaction, only offsetRange need to be calculated based on the current scale (using the boundary as the result if it exceeds the boundary).

Assume that the display areas in the following two figures are black-boxed areas, and the current scale factor is **curScale**.

When the offset in the X direction reaches its maximum value, the X coordinate of the top edge of the image is 0.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/BPXvASbxSjuG4U0jimyz3Q/en-us_image_0000002824004627.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=F6FBB055DCAF32C984424F0E39D9031E91B9A52E6ACC989A4B6862F55A4B33A8)

When the minimum value is reached, the right edge of the image aligns with the right edge of the display area.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/66/v3/XL7kCyvGSf-yZVQ74_rPDQ/en-us_image_0000002795564594.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=E270381A185AF35852A934EF4E0908C1DF66A5C0769F53BE1FF0C7FDBF2CB10B)

```
// Calculate the actual display size of the scaled image.
let scaledImageWidth = this.imageWidth * this.curScale;
let scaledImageHeight = this.imageHeight * this.curScale;

// Calculation of X-axis boundaries
if (scaledImageWidth > this.componentWidth) {
  // If the width of the picture exceeds the width of the screen, you can move it left and right.
  let maxXOffset = (scaledImageWidth - this.componentWidth) / 2;
  this.maxOffsetX = maxXOffset;
  this.minOffsetX = -maxXOffset;
} else {
  // The width of the image does not exceed the width of the screen. It should be centered and no X-axis offset is allowed.
  this.maxOffsetX = 0;
  this.minOffsetX = 0;
}
```

The same applies to the Y direction. The maximum and minimum values are as follows:

```
// Calculate the actual display size of the scaled image.
let scaledImageWidth = this.imageWidth * this.curScale;
let scaledImageHeight = this.imageHeight * this.curScale;

// ...

// Y-axis boundary calculation
if (scaledImageHeight > this.componentHeight) {
  // If the image height exceeds the screen height, it can be scrolled up and down.
  let maxYOffset = (scaledImageHeight - this.componentHeight) / 2;
  this.maxOffsetY = maxYOffset;
  this.minOffsetY = -maxYOffset;
} else {
  // The height of the image does not exceed the height of the screen. It should be centered and no Y-axis offset is allowed.
  this.maxOffsetY = 0;
  this.minOffsetY = 0;
}
```

#### How to Use

#### Implementation of Gesture-based Interaction

The gesture-based interaction can be subdivided into gesture-based translation and gesture-based scaling. The following describes the two categories.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/a5UTESOmTZeEjeupTxuKXA/en-us_image_0000002795564592.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=40D6407E530AE45685337C579A90E2E00D12FB325DBCAD2D519F30DBBD5752BB)

1. Responding to translation gestures: Use the PanGesture API to implement the swipe gesture control. To implement the single-finger pan effect, set fingers to 1. After the image is dragged, the offsets (event.offsetX and event.offsetY) of the image can be obtained.
  ```
  // Slide picture
  // Swiping left and right under the default size should switch images
  PanGesture({ fingers: 1, distance: this.isDisableSwipe ? 3 : 50 })
    .onActionUpdate((event: GestureEvent) => {
      this.isDisableSwipe = this.imageModel.panGestureUpdate(event);
    })
    .onActionEnd(() => {
      this.imageModel.gestureEnd();
    }),
  ```
2. Image translation: In the onScale() method, the new positions of the image (after dragging) in the X-axis and Y-axis directions are calculated, which are curOffsetX and curOffsetY, respectively. These values indicate the position of the image after the gesture-based translation.
  ```
  // Pan gestures callback during movement.
  panGestureUpdate(event: GestureEvent): boolean {
    this.onScale(event.scale, event.offsetX, event.offsetY);
    this.pictureBoundaryRestriction();
    return this.isDisableSwipe;
  }
  
  // ...
  
  // Calculates the offset X and offset Y of the current picture and the scaling value of the current picture.
  onScale(scale: number, offX: number, offY: number): void {
    // ...
    if (this.curScale < this.maxScale) {
      this.curOffsetY =
        (this.lastOffsetY + offY) + (0.5 - this.centerY) * this.imageHeight * (1 - scale) * this.lastScale;
      this.curOffsetX =
        (this.lastOffsetX + offX) + (0.5 - this.centerX) * this.imageWidth * (1 - scale) * this.lastScale;
    }
    // When the image is in the process of moving, it has not reached the boundary point.
    this.isArriveBoundary = false;
    // If the image has not reached the boundary, do not allow the image to be switched.
    if (!this.isArriveBoundary) {
      this.isDisableSwipe = true;
    }
  }
  ```
3. Responding to scaling gestures: Use the PinchGesture API with the fingers parameter set to 2. When the pinch gesture is successfully recognized, trigger the onActionStart() callback in a timely manner. During this process, calculate the current center percentage of the image. The onActionUpdate() callback is triggered during finger movement. It calculates the current scaling value of the image and the offsets in the X and Y directions, and updates the image position in real time.
  ```
  // Two-finger scaling
  PinchGesture({ fingers: 2, distance: 1 })
    .onActionStart((event: GestureEvent) => {
      this.imageModel.pinchGestureStart(event);
      if (this.isOverlay) {
        this.isOverlay = false;
      }
    })
    .onActionUpdate((event: GestureEvent) => {
      this.isDisableSwipe = this.imageModel.pinchGestureUpdate(event);
    })
    .onActionEnd(() => {
      this.imageModel.pinchGestureEnd();
    }),
  ```
4. Calculating the percentage position of the image scaling center: Upon successful recognition of the two-finger pinch gesture, the onActionStart() function is triggered. This function calculates the percentage position of the image scaling center this.center, which is used to determine the offset produced during image scaling (if the scaling center is not at the image's center). Below introduces the method for calculating the percentage position of the image scaling center.
  - cX = Math.max((centerX - imgX) / imgDisplayWidth, 0)
    = Math.max((centerX - ((this.componentWidth - ( (this.imageWidth * this.lastScale))) / 2 + this.lastOffsetX)) / (this.imageWidth * this.lastScale), 0)
    = Math.max((X-axis coordinate of the pinch gesture center – ((Component screen width – (Image width × Last scaling value of the image))/2 + Last offset of the image in the X direction))/(Image width × Last scaling value of the image), 0)
  - cY = Math.max((centerY – imgY)/imgDisplayHeight, 0);
    = Math.max((centerY – ((this.componentHeight – (this.imageHeight × this.lastScale)) / 2 + this.lastOffsetY))/(this.imageHeight * this.lastScale), 0)
    = Math.max((Y-axis coordinate of the pinch gesture center – ((Component screen height – (Image height × Last scaling value of the image))/2 + Last offset of the image in the Y direction))/(Image height × Last scaling value of the image), 0)
    ```
    // Calculates the percentage position of the current zoom center relative to the picture
    evaluateCenter(centerX: number, centerY: number): [number, number] {
      let imgDisplayWidth = this.imageWidth * this.lastScale;
      let imgDisplayHeight = this.imageHeight * this.lastScale;
      let imgX = (this.componentWidth - imgDisplayWidth) / 2 + this.lastOffsetX;
      let imgY = (this.componentHeight - imgDisplayHeight) / 2 + this.lastOffsetY;
      let cX = Math.max((centerX - imgX) / imgDisplayWidth, 0);
      let cY = Math.max((centerY - imgY) / imgDisplayHeight, 0);
      return [cX, cY];
    }
    
    // ...
    
    // Pinch gesture recognition successful callback.
    pinchGestureStart(event: GestureEvent): void {
      this.center = this.evaluateCenter(event.pinchCenterX, event.pinchCenterY);
      this.centerX = 1 - this.center[0];
      this.centerY = 1 - this.center[1];
      AppStorage.setOrCreate('isImgDefaultSize', false);
    }
    ```
5. Image scaling: When a pinch gesture triggers a movement operation, call the custom onScale() method to calculate the current scaling value of the image and the horizontal offset curOffsetX and vertical offset curOffsetY caused by the two-finger pinch gesture, and then call matrix4.identity().scale() to scale the image.
  ```
  // General picture scaling value method.
  pictureScaling(scale: number): void {
    this.matrix = matrix4.identity().scale({
      x: scale,
      y: scale
    }).copy();
  }
  
  // ...
  
  // Pinch gestures callback during a move.
  pinchGestureUpdate(event: GestureEvent): boolean {
    this.onScale(event.scale, event.offsetX, event.offsetY);
    this.pictureScaling(this.curScale);
    if (this.curScale > this.defaultScaleValue) {
      this.isDisableSwipe = true;
    }
    this.pictureBoundaryRestriction();
    return this.isDisableSwipe;
  }
  
  // ...
  
  // Calculates the offset X and offset Y of the current picture and the scaling value of the current picture.
  onScale(scale: number, offX: number, offY: number): void {
    if (this.lastScale * scale > this.maxScale) {
      this.curScale = this.maxScale;
    } else if (this.lastScale * scale < this.minScale) {
      this.curScale = this.minScale;
    } else {
      this.curScale = this.lastScale * scale;
    }
    if (this.lastScale * scale === this.maxScale) {
      this.curScale -= 0.001;
    }
    this.evaluateOffsetRange();
    if (this.curScale < this.maxScale) {
      this.curOffsetY =
        (this.lastOffsetY + offY) + (0.5 - this.centerY) * this.imageHeight * (1 - scale) * this.lastScale;
      this.curOffsetX =
        (this.lastOffsetX + offX) + (0.5 - this.centerX) * this.imageWidth * (1 - scale) * this.lastScale;
    }
    // When the image is in the process of moving, it has not reached the boundary point.
    this.isArriveBoundary = false;
    // If the image has not reached the boundary, do not allow the image to be switched.
    if (!this.isArriveBoundary) {
      this.isDisableSwipe = true;
    }
  }
  ```

#### Implementation of Boundary Restriction

1. Image boundary restriction involves the calculation of current display boundaries and the offset range of the image.
  Call the custom **initCurrentImageInfo()** method to calculate the current width (**this.imageModel.imageWidth**) and height (**this.imageModel.imageHeight**) of the image.
  ```
  /**
   * Set information about the current image: uri, whRatio, pixelMap, defaultSize, maxScaleValue
   * Obtain the Image information in advance for the size setting of
   * the image component and subsequent related calculations
   */
  initCurrentImageInfo(): void {
    try {
      let img = this.context.resourceManager.getMediaContentSync(this.imageData?.id);
      let imageSource = image.createImageSource(img.buffer.slice(0));
      imageSource.getImageInfo(0).then((data: image.ImageInfo) => {
        this.imageWHRatio = data.size.width / data.size.height;
        // Calculate scale ratios for both width and height to ensure image fits completely
        let widthRatio = this.imageModel.componentWidth / data.size.width;
        let heightRatio = this.imageModel.componentHeight / data.size.height;
        // Use the smaller ratio to ensure the image fits within the screen bounds
        let scaleRatio = Math.min(widthRatio, heightRatio);
        this.imageModel.imageWidth = data.size.width * scaleRatio;
        this.imageModel.imageHeight = data.size.height * scaleRatio;
      }).catch((err: BusinessError) => {
        hilog.error(0x0000, TAG, `[error][getImageInfo]${err.message}`);
      });
    } catch (err) {
      hilog.error(0x0000, TAG, `GetMediaContentSync failed. Cause code: ${err.code}, message: ${err.message}`);
    }
  }
  ```
  Call the custom **windowSize()** method to calculate the width (**this.componentWidth**) and height (**this.componentHeight**) of the current component.
  Then call the custom
  evaluateOffsetRange()
  method to calculate the boundary values (including maximum horizontal offset
  this.maxOffsetX
  , minimum horizontal offset
  this.minOffsetX
  , maximum vertical offset
  this.maxOffsetY
  , and minimum vertical offset
  this.minOffsetY
  ) of the image in four directions after the image is scaled.
  ```
  // Get window size.
  windowSize(): void {
    window.getLastWindow(context).then((window: window.Window) => {
      try {
        this.componentWidth = uiContext!.px2vp(window.getWindowProperties().windowRect.width);
        this.componentHeight = uiContext!.px2vp(window.getWindowProperties().windowRect.height);
      } catch (err) {
        hilog.error(DOMAIN, TAG, FORMAT,
          `GetWindowProperties failed. Cause code: ${err.code}, message: ${err.message}`);
      }
    }).catch((err: BusinessError) => {
      hilog.error(DOMAIN, TAG, FORMAT, `GetLastWindow failed. Cause code: ${err.code}, message: ${err.message}`);
    });
  }
  
  // ...
  
  // Calculate the range of the picture boundary.
  evaluateOffsetRange(): void {
    // Calculate the actual display size of the scaled image.
    let scaledImageWidth = this.imageWidth * this.curScale;
    let scaledImageHeight = this.imageHeight * this.curScale;
  
    // Calculation of X-axis boundaries
    if (scaledImageWidth > this.componentWidth) {
      // If the width of the picture exceeds the width of the screen, you can move it left and right.
      let maxXOffset = (scaledImageWidth - this.componentWidth) / 2;
      this.maxOffsetX = maxXOffset;
      this.minOffsetX = -maxXOffset;
    } else {
      // The width of the image does not exceed the width of the screen. It should be centered and no X-axis offset is allowed.
      this.maxOffsetX = 0;
      this.minOffsetX = 0;
    }
  
    // Y-axis boundary calculation
    if (scaledImageHeight > this.componentHeight) {
      // If the image height exceeds the screen height, it can be scrolled up and down.
      let maxYOffset = (scaledImageHeight - this.componentHeight) / 2;
      this.maxOffsetY = maxYOffset;
      this.minOffsetY = -maxYOffset;
    } else {
      // The height of the image does not exceed the height of the screen. It should be centered and no Y-axis offset is allowed.
      this.maxOffsetY = 0;
      this.minOffsetY = 0;
    }
  }
  ```
2. When a user swipes on or scales an image, the restrictBound() method is triggered once the boundary is reached. If the image reaches the top boundary, the current offset in the Y direction this.curOffsetY is immediately set to the value of this.maxOffsetY, thereby implementing effective boundary restriction. The same logic applies to the other three directions. When the image reaches the bottom, left, or right boundary, the offset is adjusted accordingly to ensure that the image is always within the specified range.
  When an image reaches the left or right boundary, **this.isDisableSwipe** is set to **false**. In this case, the **Swiper** component activates the swipe-to-switch feature to allow users to switch between images.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/Ejs6TAKNR1asd8WycyPQZA/en-us_image_0000002823964647.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=3F9701F1981708C4DC8640D6B14423D6A34644B28F707158199F188C7D77C918)
  ```
  // Picture Boundary Restriction
  pictureBoundaryRestriction(): void {
    // X-axis boundary restriction
    if (this.curOffsetX > this.maxOffsetX) {
      this.curOffsetX = this.maxOffsetX;
      this.isDisableSwipe = false;
      this.isArriveBoundary = true;
    } else if (this.curOffsetX < this.minOffsetX) {
      this.curOffsetX = this.minOffsetX;
      this.isDisableSwipe = false;
      this.isArriveBoundary = true;
    }
    // Y-axis boundary limit
    if (this.curOffsetY > this.maxOffsetY) {
      this.curOffsetY = this.maxOffsetY;
    } else if (this.curOffsetY < this.minOffsetY) {
      this.curOffsetY = this.minOffsetY;
    }
    // When the image cannot fill the entire screen, force it to be centered.
    let scaledImageWidth = this.imageWidth * this.curScale;
    let scaledImageHeight = this.imageHeight * this.curScale;
    if (scaledImageWidth <= this.componentWidth) {
      // The width of the image does not exceed the screen. Force the X-axis to be centered.
      this.curOffsetX = 0;
    }
    if (scaledImageHeight <= this.componentHeight) {
      // The height of the image does not exceed the screen, and the Y-axis is forced to be centered.
      this.curOffsetY = 0;
    }
  }
  ```

#### Solution to Conflicts Between the Swiper Component and Swipe Gestures

When the **Swiper** component and a **PanGesture** event work concurrently on the same component, the conflict occurs, causing the **Swiper** component to fail to switch images. The following describes how to resolve a conflict between the **Swiper** component and a swipe gesture.

- The Swiper component handles PanGesture events to enable swiping actions, allowing users to cycle through its child components. Setting disableSwipe to true will cancel the internal listening for the PanGesture event.

1. Set the disableSwipe attribute of the Swiper component to the variable this.isDisableSwipe, that is, disableSwipe(this.isDisableSwipe).
  When the image is in the default size or has reached the left or right boundary, set
  this.isDisableSwipe
  to
  false
  . When the image is in full-size mode and has not reached the left or right boundary, set
  this.isDisableSwipe
  to
  true
  .
  ```
  @Builder
  PhotoSwiper() {
    Swiper(this.homeSwipeController) {
      ForEach(this.ImgData, (img: Resource) => {
        ImageItemView({
          imageData: img,
          isOverlay: this.isOverlay
        })
          .width('100%')
          .height('100%')
      }, (img: Resource, index: number) => JSON.stringify(img) + index)
    }
    // ...
    .disableSwipe(this.isDisableSwipe)
    // ...
  ```
2. Use the PanGesture API to implement swipe gesture control. The parameter distance needs to be dynamically set as a variable. Specifically, when this.isDisableSwipe is set to true, the Swiper component disables the swipe-to-switch feature. In this case, to ensure smoothness of the pan operation, distance needs to be set to a relatively small value. When this.isDisableSwipe is set to false, the Swiper component enables the swipe-to-switch feature. In this case, to make the Swiper component more sensitive to the swipe gesture, distance needs to be set to a relatively large value. In this way, a conflict between the Swiper component and the swipe gesture is resolved.
  ```
  PanGesture({ fingers: 1, distance: this.isDisableSwipe ? 3 : 50 })
  ```

#### FAQs

#### How Do I Resolve the Gesture Conflict When PanGesture Is Configured for the Child Image Component in the Swiper Component?

Dynamically assign a value to the **disableSwipe** attribute of the **Swiper** component. Specifically, when the image retains its default size or the image is enlarged and reaches the boundary, set **disableSwipe** to **false** to enable the swipe-to-switch feature of **Swiper**. When the image is enlarged and has not reached the boundary, set **disableSwipe** to **true** to disable the swipe-to-switch feature.

#### How Do I Keep an Enlarged Image Within the Display Area During Dragging?

This issue can be solved using the image boundary restriction, which involves the calculation of display boundaries of the current image and the offset range. Calculating the current image display boundaries helps determine the image's position relative to the display area, checking whether the image's edges are aligned with the display area's boundaries. If they are aligned, further dragging in that direction should be disabled. During translation or scaling, it's essential to restrict the offset to prevent the image from being moved out of the display area or leaving black borders around the image after the gesture ends. Only the offset range need to be calculated based on the current scale during gesture interaction (using the boundary as the result if it exceeds the boundary).

#### Sample Code

- Image Preview Based on ArkUI
