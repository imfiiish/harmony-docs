---
title: "Image Editing Using PixelMap and Canvas"
source: https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-pixelmap-canvas-image-editing
fileName: bpta-pixelmap-canvas-image-editing
lang: en
section: "Best practices > Scenario-based development > Industry Solutions > Photo & Video"
updated: "2026-11-23 13:52:33"
---
# Image Editing Using PixelMap and Canvas

#### Overview

[Canvas](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-canvas) is a core component in the ArkUI framework for custom drawing. It provides flexible drawing capabilities and supports the drawing of basic shapes, text, images, and complex graphic transformations.

This document describes how to use [PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) and Canvas to edit images, such as obtaining image information, clipping, scaling, offsetting, rotating, flipping, setting transparency, reading and writing pixel data, and adding watermarks.

The following table describes the related scenarios and key technologies.

| Description | Scenario | Key Technology |
| --- | --- | --- |
| Image translation | Adjust the image position horizontally or vertically for fine-tuning the composition. | Use Canvas.[drawImage()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-common-method#drawimage-1) and the image offset to redraw the image on the canvas for translation. |
| Image watermark adding | Add watermark text to an image. You can customize the watermark text, font size, transparency, angle, and whether to repeat the watermark. This is used for copyright protection or brand identification. | Use the [OffscreenCanvas](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-offscreencanvas) object to draw the original image with a watermark. Combine the watermark text width, watermark coordinates, watermark transparency, watermark rotation, and cyclic watermark drawing to export the composite PixelMap and update the preview. |
| For details about other scenarios, see the [function description](https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-pixelmap-image-editing#table032535983016) in "Image Editing Using PixelMap". |  |  |

This document describes how to implement the following image editing features:

- Image Information Display
- Image Clipping by Aspect Ratio
- Image Translation
- Image Rotation
- Image Flipping
- Image Scaling in Proportion
- Image Brightness Adjustment
- Image Transparency Adjustment
- Image Saturation Adjustment
- Image Black-and-White Filter Adding
- Image Highlight Filter Adding
- Image Inversion Filter Adding
- Image Blur Filter Adding
- Image Watermark Editing

#### Image Information Display

#### When to Use

Obtain image information and display it on the page. The following figure shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/3A1FStQ3S_uDejAYikLboA/en-us_image_0000002824004037.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=540E1710C9B48E2CC7E3496C001624D14B46562203BD6530EEA5C8CE9F9E82C8)

#### How to Implement

For details about the implementation principles, see [How to Implement](https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-pixelmap-image-editing#section1261510595272) in section "Image Information Display" of "Image Editing Using PixelMap".

#### How to Develop

For details about the development procedure, see [How to Develop](https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-pixelmap-image-editing#section19815184162818) in section "Image Information Display" of "Image Editing Using PixelMap".

#### Image Clipping by Aspect Ratio

#### When to Use

Clip an image by aspect ratio, such as 1:1, 4:3, or 16:9. The following figure shows the implementation effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/7kID5qJ1S2O41AlvjvarUw/en-us_image_0000002824004033.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=80E0E4ECA8BEE844B0B49E35C9AD75666407BD03A8A92774250F83CAEB46D70C)

#### How to Implement

For details about the implementation principles, see [How to Implement](https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-pixelmap-image-editing#section65881029132712) in section "Image Clipping by Aspect Ratio" of "Image Editing Using PixelMap".

#### How to Develop

For details about the development procedure, see [How to Develop](https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-pixelmap-image-editing#section185153402718) in section "Image Clipping by Aspect Ratio" of "Image Editing Using PixelMap".

#### Image Translation

#### When to Use

You can use a slider to adjust the image position horizontally or vertically. The following figure shows the implementation effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/9FVOa8VYSRaC1yys-cTm7w/en-us_image_0000002823964051.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=62FEE272E718A07EEACE3D14834CE3DD6B40974B3FD92016B97CC7F7E0A0B34B)

#### How to Implement

Use a slider to control the horizontal or vertical offset, add the offset to the drawing coordinates of the image on the canvas, and trigger canvas redrawing to implement the image translation effect.

#### How to Develop

1. In the onChange() event of the Slider component, call the sliderChange() method to convert the slider value into a pixel offset.
  ```
  sliderChange(value: number, mode: SliderChangeMode) {
    // Only start when the slider drag is completed to avoid frequent calculations.
    if ((mode === SliderChangeMode.End) && (value !== this.currentTranslateData[this.currentTranslateIndex])) {
      // Reset offset when entering translation mode for the first time.
      if (this.isInitTranslateValue) {
        this.translateX = 0;
        this.translateY = 0;
      }
      // Save current slider value.
      this.currentTranslateData[this.currentTranslateIndex] = Math.round(value);
      if (this.currentTranslateIndex === 0) {
        // Lateral offset: offset = (display width of image + starting x-coordinate of image) * (slider value / 1000).
        this.translateX = (this.displaySize.width + this.displaySize.x) * (value / 1000);
      } else if (this.currentTranslateIndex === 1) {
        // Vertical offset: offset = image display height * (slider value / 1000).
        this.translateY = this.displaySize.height * (value / 1000);
      }
      // Trigger canvas redraw.
      this.flushPixelMapChange();
      this.isInitTranslateValue = false;
    }
  }
  ```
  ```
  flushPixelMapChange() {
    setTimeout(() => {
      this.drawImageOnCanvas();
    }, this.refreshRate);
  }
  ```
2. When drawing an image in the drawImageOnCanvas() method, add the translation offset to the final coordinates.
  ```
  // Canvas drawing
  drawImageOnCanvas() {
    // ...
  
    try {
      // Clear the canvas.
      this.canvasRenderingContext.clearRect(0, 0, this.containerWidth, this.containerHeight);
  
      this.previewPixelMap?.getImageInfo().then((info) => {
        this.imageWidth = info.size.width; // Update to actual width after rotation.
        this.imageHeight = info.size.height; // Update to actual height after rotation.
  
        this.displaySize = this.calculateImageDisplaySize();
  
        if (this.displaySize.width > 0 && this.displaySize.height > 0) {
          // Overlay offset: base position + canvas offset + translation offset.
          const finalX = this.displaySize.x + this.canvasOffsetX + this.translateX;
          const finalY = this.displaySize.y + this.canvasOffsetY + this.translateY;
          // Redraw image.
          this.canvasRenderingContext.drawImage(
            this.previewPixelMap,
            finalX,
            finalY,
            this.displaySize.width,
            this.displaySize.height
          );
          this.savePixelMap = this.canvasRenderingContext.getPixelMap(0, 0, this.containerWidth, this.containerHeight);
        }
      });
    } catch (error) {
      hilog.error(DOMAIN, TAG, '%{public}s, %{public}s', 'Canvas drawing failed:', JSON.stringify(error));
    }
  }
  ```

#### Image Rotation

#### When to Use

Tap the image rotation button to change the image display orientation. The following figure shows the implementation effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/TrObjVRCRqikObbtlzvy1A/en-us_image_0000002795563996.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=6D2D34851CFBDE8001FD802E7BC3267E379D08A9DA5532C415BE4D3C58C8C83D)

#### How to Implement

1. Use the rotateSync() method to rotate the PixelMap 90° counterclockwise (-90°). After the rotation, the width and height of the PixelMap are exchanged, and the pixel data is rearranged.
2. The rotation causes the aspect ratio of the image to be reversed. The size and position of the image displayed in the center of the canvas are recalculated. The calculateImageDisplaySize() method is used to exchange the reference width and height to ensure that the rotated image still correctly adapts to the canvas.

#### How to Develop

1. Define the clonePixelMap() method to clone the PixelMap to avoid directly modifying the original data.
  Use
  getImageInfoSync()
  to obtain the image pixel information, use
  readPixelsToBufferSync()
  to read the image pixel data of the PixelMap based on the pixel format of the PixelMap and write the data to the buffer, and use
  createPixelMapSync()
  to create a PixelMap object based on the image decoding parameters.
  ```
  clonePixelMap(pixelMap: PixelMap, desiredPixelFormat?: image.PixelMapFormat): PixelMap {
    try {
      // Obtain image pixel information.
      const imageInfo = pixelMap.getImageInfoSync();
      const buffer = new ArrayBuffer(pixelMap.getPixelBytesNumber());
      const options: image.InitializationOptions = {
        srcPixelFormat: imageInfo.pixelFormat,
        pixelFormat: desiredPixelFormat ?? imageInfo.pixelFormat,
        size: imageInfo.size,
      };
      // Read pixel information and write to buffer.
      pixelMap.readPixelsToBufferSync(buffer);
      return image.createPixelMapSync(buffer, options); // Create pixelMap.
    } catch (err) {
      hilog.error(0xFF00, TAG, '%{public}s', 'have errors', `${JSON.stringify(err)}`);
      return pixelMap;
    }
  }
  ```
2. In getStartEditPixelMap(), copy the PixelMap object based on the editing mode using clonePixelMap() and return the copied object.
  ```
  getStartEditPixelMap(mode: EditType): PixelMap {
    if (this.editMode !== mode) {
      this.editMode = mode;
      this.startEditPixelMap = this.finalEditPixelMap;
    }
    let target: PixelMap | undefined;
    switch (mode) {
      case EditType.CROP:
        target = this.startEditPixelMap;
        break;
      case EditType.MIRROR:
        target = this.finalEditPixelMap;
        break;
      case EditType.ROTATION:
        target = this.finalEditPixelMap;
        break;
      case EditType.FILTER:
        target = this.startEditPixelMap;
        break;
      case EditType.ADJUST:
        target = this.startEditPixelMap;
        break;
      case EditType.TRANSLATION:
        target = this.finalEditPixelMap;
        break;
      case EditType.SCALE:
        target = this.startEditPixelMap;
        break;
      case EditType.WATER:
        target = this.startEditPixelMap;
        break;
      default:
        target = this.finalEditPixelMap;
        break;
    }
    // Clone pixelMap.
    return this.clonePixelMap(target!);
  }
  ```
3. Define the rotateImage() method in the PixelMapManager class. Call getStartEditPixelMap() to obtain the PixelMap object used for editing, and call rotateSync() to pass -90 to rotate the image 90° counterclockwise each time the image is tapped, and update the preview.
  ```
  rotateImage() {
    // Obtain the cloned baseline pixel image.
    const px = this.getStartEditPixelMap(EditType.ROTATION);
    try {
      px.rotateSync(CommonConstants.ANTI_CLOCK); // Perform rotation.
    } catch (error) {
      Logger.error(TAG, `there is a error in rotateSync process with ${error?.code}`);
    }
    this.notifyPreviewUpdate(px); // Update Preview.
    this.finalEditPixelMap = px; // Save edited pixelMap.
  }
  ```
4. After rotation, the width and height of the pixel are exchanged. Set isRotate in calculateImageDisplaySize() to process the rotation change.
  - When isRotate is set to true, the width and height of the last display size are exchanged without recalculating based on the aspect ratio.
  - When isRotate is set to false, the size is calculated based on the aspect ratio of the image and the aspect ratio of the container.
  ```
  calculateImageDisplaySize(): ImageDisplaySize {
    // ...
  
    const containerRatio = this.containerWidth / this.containerHeight;
    const imageRatio = this.imageWidth / this.imageHeight;
    const zoomFactor = this.currentZoom / 100; // Scaling factor: 0.8~1.2.
  
    let baseDisplayWidth: number;
    let baseDisplayHeight: number;
    if (this.currentEditMode === 0 && this.isRotate) {
      // Swap the width and height of the previous display size as the reference during rotation.
      baseDisplayWidth = this.displaySize!.height;
      baseDisplayHeight = this.displaySize!.width;
    } else {
      // Calculate the adaptation size based on aspect ratio.
      if (imageRatio > containerRatio) {
        // Width map: adapt according to container width.
        baseDisplayWidth = this.containerWidth;
        baseDisplayHeight = this.containerWidth / imageRatio;
      } else {
        // Height map: adapt according to container height.
        baseDisplayHeight = this.containerHeight;
        baseDisplayWidth = this.containerHeight * imageRatio;
      }
    }
    // Apply scaling factor.
    const displayWidth = baseDisplayWidth * zoomFactor; // base width * scaling factor
    const displayHeight = baseDisplayHeight * zoomFactor; // base width * scaling factor
    // Center offset.
    const x = (this.containerWidth - displayWidth) / 2;
    const y = (this.containerHeight - displayHeight) / 2;
    this.isRotate = false;
    return {
      x,
      y,
      width: displayWidth,
      height: displayHeight
    };
  }
  ```
5. In the page tap event, call rotateImage() of PixelMapManager to rotate the image. Use the flushPixelMapChange() method to execute drawImageOnCanvas() to redraw the rotated image.
  ```
  rotateImage() {
    this.isRotate = true;
    this.pixelMapManager?.rotateImage();
    this.flushPixelMapChange();
  }
  ```
  ```
  // Clear the canvas.
  this.canvasRenderingContext.clearRect(0, 0, this.containerWidth, this.containerHeight);
  
  this.previewPixelMap?.getImageInfo().then((info) => {
    this.imageWidth = info.size.width; // Update to actual width after rotation.
    this.imageHeight = info.size.height; // Update to actual height after rotation.
  
    this.displaySize = this.calculateImageDisplaySize();
  
    if (this.displaySize.width > 0 && this.displaySize.height > 0) {
      // Overlay offset: base position + canvas offset + translation offset.
      const finalX = this.displaySize.x + this.canvasOffsetX + this.translateX;
      const finalY = this.displaySize.y + this.canvasOffsetY + this.translateY;
      // Redraw image.
      this.canvasRenderingContext.drawImage(
        this.previewPixelMap,
        finalX,
        finalY,
        this.displaySize.width,
        this.displaySize.height
      );
      this.savePixelMap = this.canvasRenderingContext.getPixelMap(0, 0, this.containerWidth, this.containerHeight);
    }
  });
  ```

#### Image Flipping

#### When to Use

Tap the flip button to flip the image horizontally. The following figure shows the implementation effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/Y6X2mmU_TVSIfduUMWcKmA/en-us_image_0000002823964053.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=F09A06F86D1A034E09FBDE8099BF141A4A027544CDF63A3404FC7A4A32716D00)

#### How to Implement

Use the [flip()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap#flip9-1) method to flip the image based on the input condition.

- horizontal: whether to flip the image horizontally. true to flip the image horizontally, false otherwise.
- vertical: whether to flip the image vertically. true to flip the image vertically, false otherwise.

#### How to Develop

1. Define mirrorImage() in the PixelMapManager class, call the flip() method to flip the image, and update the preview.
  ```
  mirrorImage(mirrorType: MirrorType) {
    // Obtain the cloned baseline pixel image.
    const px = this.getStartEditPixelMap(EditType.MIRROR);
    if (mirrorType === MirrorType.CLOCKWISE) {
      try {
        px.flip(true, false); // Perform flip.
      } catch (error) {
        Logger.error(TAG, `there is a error in flip process with ${error?.code}`);
      }
    }
    this.notifyPreviewUpdate(px); // Update Preview.
    this.finalEditPixelMap = px; // Save edited pixelMap.
  }
  ```
2. In the page tap event, call mirrorImage() of PixelMapManager to flip the image. Call flushPixelMapChange() to execute drawImageOnCanvas() to trigger canvas redrawing, implementing the image flipping effect.
  ```
  mirrorImage() {
    this.pixelMapManager?.mirrorImage(MirrorType.CLOCKWISE);
    this.flushPixelMapChange(); // Canvas redraw.
  }
  ```

#### Image Scaling in Proportion

#### When to Use

You can use a slider to scale an image up or down proportionally. The following figure shows the implementation effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/KdrKTe4jQuq_gjhFos8urw/en-us_image_0000002823964047.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=705C234B6019521289E360754AC96A0921266BBC0F89ECB8A13CD8B4DCFFD95A)

#### How to Implement

1. Use the scale() method to scale the image based on the input width and height scaling factors.
2. After the scaling, the size of the PixelMap changes. In the calculateImageDisplaySize() method, the display size of the image on the canvas are recalculated based on the scaling factor.

#### How to Develop

1. Define editImageScale() in the PixelMapManager class and call the scale() method to scale the image based on the input scaling factor.
  ```
  async editImageScale(scale: number) {
    // Obtain the cloned baseline pixel image.
    const px = this.getStartEditPixelMap(EditType.SCALE);
    await px.scale(scale, scale); // Scale proportionally.
    this.notifyPreviewUpdate(px); // Update Preview.
  }
  ```
2. Recalculate the size in calculateImageDisplaySize() based on the scaling factor.
  - zoomFactor = 1.0 (100%): Display size = Basic size. The image is completely displayed in the center.
  - zoomFactor = 1.2 (120%): Display size = Basic size x 1.2. The image is scaled up and exceeds the canvas, and the surrounding area is clipped.
  - zoomFactor = 0.8 (80%): Display size = Basic size x 0.8. The image is scaled down, and black borders are left around it.
  ```
  calculateImageDisplaySize(): ImageDisplaySize {
    // ...
  
    const containerRatio = this.containerWidth / this.containerHeight;
    const imageRatio = this.imageWidth / this.imageHeight;
    const zoomFactor = this.currentZoom / 100; // Scaling factor: 0.8~1.2.
  
    let baseDisplayWidth: number;
    let baseDisplayHeight: number;
    if (this.currentEditMode === 0 && this.isRotate) {
      // Swap the width and height of the previous display size as the reference during rotation.
      baseDisplayWidth = this.displaySize!.height;
      baseDisplayHeight = this.displaySize!.width;
    } else {
      // Calculate the adaptation size based on aspect ratio.
      if (imageRatio > containerRatio) {
        // Width map: adapt according to container width.
        baseDisplayWidth = this.containerWidth;
        baseDisplayHeight = this.containerWidth / imageRatio;
      } else {
        // Height map: adapt according to container height.
        baseDisplayHeight = this.containerHeight;
        baseDisplayWidth = this.containerHeight * imageRatio;
      }
    }
    // Apply scaling factor.
    const displayWidth = baseDisplayWidth * zoomFactor; // base width * scaling factor
    const displayHeight = baseDisplayHeight * zoomFactor; // base width * scaling factor
    // Center offset.
    const x = (this.containerWidth - displayWidth) / 2;
    const y = (this.containerHeight - displayHeight) / 2;
    this.isRotate = false;
    return {
      x,
      y,
      width: displayWidth,
      height: displayHeight
    };
  }
  ```
3. When dragging the slider, call the sliderZoomChange() method. After the dragging ends and the value changes, the value is divided by 100 to obtain the scaling factor, which is then passed to editImageScale() for pixel-level scaling. Use the flushPixelMapChange() method to execute drawImageOnCanvas() to redraw the image and display the scaling effect.
  ```
  async sliderZoomChange(value: number, mode: SliderChangeMode) {
    if ((mode === SliderChangeMode.End) && (value !== this.currentZoom)) {
      let zoom = value / 100;
      await this.pixelMapManager?.editImageScale(zoom);
      this.currentZoom = value;
      this.flushPixelMapChange();
    }
  }
  ```

#### Image Brightness Adjustment

#### When to Use

Drag the slider to adjust the image brightness. The following figure shows the implementation effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/61rr73ZjTPW7h5N_uWy1Zw/en-us_image_0000002824004041.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=919C8890BF5E6A614CE0A6C6B91C619F5FFAA48BB3D617DC56CC0F039DCFFCFD)

#### How to Implement

The overall brightness of the image is changed by linearly scaling the RGB components of each pixel.

The corresponding formulas are as follows:

R_new = R_original x factor

G_new = G_original x factor

B_new = B_original x factor factor = Current adjustment value/100

Principle description:

- When factor > 1, the RGB values increase, and the image becomes brighter.
- When factor < 1, the RGB values decrease, and the image becomes darker.
- When factor = 1, the original brightness is retained.

#### How to Develop

1. Define execColorInfo() to receive the pixel buffer, previous value, current value, and adjustment type, calculate the adjusted RGB values, ensure that the values are within the range of 0 to 255, and return the processed buffer.
  ```
  export function execColorInfo(bufferArray: ArrayBuffer, last: number, cur: number, hsvIndex: number) {
    // ...
  
    try {
      const pixelData = new Uint8ClampedArray(bufferArray);
      const adjustedData = new Uint8ClampedArray(pixelData.length);
      const bytesPerPixel = 4;
      const factor = cur / 100; // Adjustment factor
      for (let i = 0; i < pixelData.length; i += bytesPerPixel) {
        // Reserve the alpha channel
        adjustedData[i + 3] = pixelData[i + 3];
        // Skip the pixels that are completely transparent
        if (pixelData[i + 3] < 1) {
          continue;
        }
        if (hsvIndex === AdjustType.BRIGHTNESS) {
          // Calculate adjusted RGB values (keep relative proportions)
          let r = pixelData[i] * factor;
          let g = pixelData[i + 1] * factor;
          let b = pixelData[i + 2] * factor;
  
          // Ensure the value is in the valid range (0-255)
          adjustedData[i] = Math.max(0, Math.min(255, Math.round(r)));
          adjustedData[i + 1] = Math.max(0, Math.min(255, Math.round(g)));
          adjustedData[i + 2] = Math.max(0, Math.min(255, Math.round(b)));
        }
        // ...
      }
      return adjustedData.buffer;
    } catch (error) {
      hilog.error(DOMAIN, TAG, '%{public}s', 'error', `${JSON.stringify(error)}`);
      return null;
    }
  }
  ```
2. Use the worker thread to receive a message from the main thread, call execColorInfo() to process the message, and return the result.
  ```
  let workerPort: ThreadWorkerGlobalScope = worker.workerPort;
  
  /**
   * Defines the event handler to be called when the worker thread receives a message sent by the host thread.
   * The event handler is executed in the worker thread.
   *
   * @param e message data
   */
  workerPort.onmessage = function (event: MessageEvents) {
    let bufferArray = event.data.buf;
    let last = event.data.last;
    let cur = event.data.cur;
    let adjustType = event.data.adjustType;
    let buffer = execColorInfo(bufferArray, last, cur, adjustType);
    workerPort.postMessage(buffer); // Return processed buffer.
  };
  ```
3. Implement the adjustment entry in PixelMapManager.
  1. Define the processAdjustWorker() method to obtain the pixel buffer and send it to the worker child thread.
    ```
    private processAdjustWorker(value: number, buffer: ArrayBuffer, adjustType: AdjustType): Promise<ArrayBuffer> {
      return new Promise((resolve) => {
        const message = new MessageItem(buffer, CommonConstants.SLIDER_MAX, value, adjustType);
        try {
          this.adjustWorker.postMessage(message);
        } catch (error) {
          hilog.error(0xFF00, TAG, '%{public}s', 'have errors', `${JSON.stringify(error)}`);
        }
        this.adjustWorker.onmessage = (event: MessageEvents) => {
          resolve(event.data);
        };
      });
    }
    ```
  2. Define the adjustImage() method, call processAdjustWorker() and pass the current brightness slider value, pixel buffer, and adjustment type (brightness), and write the processed buffer back to the PixelMap.
    ```
    async adjustImage(currentAdjustData: number[]) {
      // Obtain the cloned baseline pixel image.
      const px = this.getStartEditPixelMap(EditType.ADJUST);
      let buffer = new ArrayBuffer(px.getPixelBytesNumber());
      await px.readPixelsToBuffer(buffer); // Read the pixel data of pixelMap image.
      if (!buffer) {
        return;
      }
      if (currentAdjustData[AdjustType.BRIGHTNESS] !== CommonConstants.SLIDER_MAX) {
        try {
          buffer =
            await this.processAdjustWorker(currentAdjustData[AdjustType.BRIGHTNESS], buffer, AdjustType.BRIGHTNESS);
          // Write the brightness processed buffer back to pixelMap.
          px.writeBufferToPixelsSync(buffer);
        } catch (err) {
          hilog.error(0xFF00, TAG, '%{public}s', 'have errors', `${JSON.stringify(err)}`);
        }
      }
      // ...
      this.finalEditPixelMap = px;  // Save edited pixelMap.
      this.notifyPreviewUpdate(px); // Update Preview.
    }
    ```
4. Define the sliderChange() method and execute adjustImage(). Call sliderChange() in the onChange() event of the Slider component. This event is triggered when the user lifts their fingers, preventing frequent calculations and allowing for brightness adjustment.
  ```
  async sliderChange(value: number, mode: SliderChangeMode) {
    if ((mode === SliderChangeMode.End) && (value !== this.currentAdjustData[this.currentAdjustType])) {
      const roundedValue = Math.round(value);
      this.currentAdjustData[this.currentAdjustType] = roundedValue;
      this.paramValues[this.currentAdjustType] = roundedValue;
      this.deviceListDialogController.open(); // Display loading pop-up window.
      await this.pixelMapManager?.adjustImage(this.paramValues);
      this.deviceListDialogController.close(); // Close pop-up window.
      this.flushPixelMapChange();
    }
  }
  ```

#### Image Transparency Adjustment

#### When to Use

Drag the slider to adjust the image transparency. The following figure shows the implementation effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0f/v3/oWug_mDSRT25dajRhDcNPw/en-us_image_0000002795404064.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=04E78D5C488E7ADAE793FA8D870ECB0043E87032114566BC92BEC4A6FF790CE4)

#### How to Implement

For details about the implementation principles, see [How to Implement](https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-pixelmap-image-editing#section995644621711) in section "Image Transparency Adjustment" of "Image Editing Using PixelMap".

#### How to Develop

For details about the development procedure, see [How to Develop](https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-pixelmap-image-editing#section1682132314184) in section "Image Transparency Adjustment" of "Image Editing Using PixelMap".

#### Image Saturation Adjustment

#### When to Use

Drag the slider to adjust the image saturation. The following figure shows the implementation effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/5Arqpym9Tdi8GGdJESHxgw/en-us_image_0000002824004035.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=A640CA2846700205DD793A7D9493658B95E03985E6268B5906D053D54C72D540)

#### How to Implement

Adjust the distance between a pixel and its grayscale value to change the color saturation.

The corresponding formulas are as follows:

1. Calculate the pixel luminance:
  luminance = 0.2126 x r + 0.7152 x g + 0.0722 x b
2. Adjust the RGB components (factor = Current value of the slider/100):
  adjustedR = luminance + (r - luminance) x factor
  adjustedG = luminance + (g - luminance) x factor
  adjustedB = luminance + (b - luminance) x factor

Principle description:

Luminance coefficients: 0.2126, 0.7152, and 0.0722 are the ITU-R BT.709 luminance conversion coefficients.

- When factor > 1, the color deviates further from the grayscale value, and the saturation increases.
- When factor < 1, the color approaches the grayscale value, and the saturation decreases.
- When factor = 0, all colors equal the luminance value, and the image becomes a grayscale image.

#### How to Develop

1. In execColorInfo(), extract the RGB values of the image, normalize them, adjust the saturation to approach or deviate from the grayscale value, and write the adjusted values back to the buffer within the range of 0 to 255.
  ```
  export function execColorInfo(bufferArray: ArrayBuffer, last: number, cur: number, hsvIndex: number) {
    // ...
  
    try {
      const pixelData = new Uint8ClampedArray(bufferArray);
      const adjustedData = new Uint8ClampedArray(pixelData.length);
      const bytesPerPixel = 4;
      const factor = cur / 100; // Adjustment factor
      for (let i = 0; i < pixelData.length; i += bytesPerPixel) {
        // Reserve the alpha channel
        adjustedData[i + 3] = pixelData[i + 3];
        // Skip the pixels that are completely transparent
        if (pixelData[i + 3] < 1) {
          continue;
        }
        // ...
        if (hsvIndex === AdjustType.SATURATION) {
          // Extract the RGB value and normalize it
          const r = pixelData[i] / 255;
          const g = pixelData[i + 1] / 255;
          const b = pixelData[i + 2] / 255;
  
          // Calculate the grayscale value
          const luminance = 0.2126 * r + 0.7152 * g + 0.0722 * b;
  
          // Adjust saturation: move closer or further away from the grayscale value
          const adjustedR = luminance + (r - luminance) * factor;
          const adjustedG = luminance + (g - luminance) * factor;
          const adjustedB = luminance + (b - luminance) * factor;
  
          // Convert back to the 0-255 range and write to the buffer
          adjustedData[i] = Math.max(0, Math.min(255, Math.round(adjustedR * 255)));
          adjustedData[i + 1] = Math.max(0, Math.min(255, Math.round(adjustedG * 255)));
          adjustedData[i + 2] = Math.max(0, Math.min(255, Math.round(adjustedB * 255)));
        }
      }
      return adjustedData.buffer;
    } catch (error) {
      hilog.error(DOMAIN, TAG, '%{public}s', 'error', `${JSON.stringify(error)}`);
      return null;
    }
  }
  ```
2. Create a worker thread to receive a message from the main thread, call execColorInfo() to process the message, and return the result. For details about worker instance initialization and communication with the main thread, see the development procedure for image brightness adjustment.
3. In adjustImage(), call processAdjustWorker() to pass the processed buffer to writeBufferToPixelsSync() and write the buffer to the PixelMap.
  ```
  async adjustImage(currentAdjustData: number[]) {
    // Obtain the cloned baseline pixel image.
    const px = this.getStartEditPixelMap(EditType.ADJUST);
    let buffer = new ArrayBuffer(px.getPixelBytesNumber());
    await px.readPixelsToBuffer(buffer); // Read the pixel data of pixelMap image.
    if (!buffer) {
      return;
    }
    // ...
    if (currentAdjustData[AdjustType.SATURATION] !== CommonConstants.SLIDER_MAX) {
      try {
        buffer =
          await this.processAdjustWorker(currentAdjustData[AdjustType.SATURATION], buffer, AdjustType.SATURATION);
        px.writeBufferToPixelsSync(buffer);
      } catch (err) {
        hilog.error(0xFF00, TAG, '%{public}s', 'have errors', `${JSON.stringify(err)}`);
      }
    }
    // ...
    this.finalEditPixelMap = px;  // Save edited pixelMap.
    this.notifyPreviewUpdate(px); // Update Preview.
  }
  ```
4. Call sliderChange() in the onChange() event of the Slider component to adjust the saturation. For details, see step 4 in the development procedure for image brightness adjustment.

#### Image Black-and-White Filter Adding

#### When to Use

Select the black-and-white filter to display the image in black-and-white effect. The following figure shows the implementation effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/5NlxMB_YRoKPX7FawYQM-A/en-us_image_0000002824004031.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=E63D942EBC9475F0BC0F8339175ECEAB81594125E0098C673F863CA71D731980)

#### How to Implement

Create a filter effecter using [effectKit.createEffect()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-effectkit#effectkitcreateeffect) and call the [grayscale()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-effectkit#grayscale) method to add the grayscale effect to the image.

#### How to Develop

1. Define the handleFilter() method in the PixelMapManager class, create a filter effect object using effectKit.createEffect(), and determine the method to call based on the passed type value to add the filter effect.
  If the value of
  type
  is
  FilterType.GRAYSCALE
  , call
  grayscale()
  to add the grayscale effect to the image.
  ```
  /**
   * Filter type
   */
  export enum FilterType {
    ORIGIN,
    GRAYSCALE,
    BRIGHTNESS,
    INVERT,
    BLUR,
  }
  ```
  ```
  async handleFilter(type: FilterType) {
    // Obtain the cloned baseline pixel image.
    let px: PixelMap = this.getStartEditPixelMap(EditType.FILTER);
    let filter = effectKit.createEffect(px); // Create filter object.
  
    switch (type) {
      case FilterType.GRAYSCALE:
        px = await filter.grayscale().getEffectPixelMap();
        break;
      // ...
      default:
        break;
    }
    this.notifyPreviewUpdate(px); // Update Preview.
    this.finalEditPixelMap = px; // Save edited pixelMap.
  }
  ```
2. In the tap event, call the handleFilter() method to add the filter effect to the image, and call the flushPixelMapChange() method to execute drawImageOnCanvas() to redraw the image and display the black-and-white filter effect.
  ```
  ForEach(this.filterData, (item: filterDataType, index) => {
    Column() {
      Image(this.filterThumbnails[index])
        // ...
  
      Text(item.title)
        // ...
    }
    .margin(2)
    .onClick(async () => {
      await this.pixelMapManager?.handleFilter(index);
      this.editState.currentFilterMode = index;
      this.flushPixelMapChange();
    })
  }, (item: string) => item)
  ```

#### Image Highlight Filter Adding

#### When to Use

Select the highlight filter to display the image in highlight effect. The following figure shows the implementation effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/RMp-Y3iKSS-Ltaf7J9v6DA/en-us_image_0000002795564002.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=71B63E6F742EC13D5878C76E446E56E755E904906C56EFA961CD86AD932B16A8)

#### How to Implement

For details about the implementation principles, see [How to Implement](https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-pixelmap-image-editing#section93811654111718) in section "Image Highlight Filter Adding" of "Image Editing Using PixelMap".

#### How to Develop

For details about the development procedure, see [How to Develop](https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-pixelmap-image-editing#section44851932151820) in section "Image Highlight Filter Adding" of "Image Editing Using PixelMap".

#### Image Inversion Filter Adding

#### When to Use

Select the inversion filter to display the image in inversion effect. The following figure shows the implementation effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/PgrdF0phSvieRrBLi9HWOQ/en-us_image_0000002795404054.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=66723E5789BCB92C4F27494CB279032C4785A42DC71F30417EE60EC2D040572D)

#### How to Implement

For details about the implementation principles, see [How to Implement](https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-pixelmap-image-editing#section13668105616177) in section "Image Inversion Filter Adding" of "Image Editing Using PixelMap".

#### How to Develop

For details about the development procedure, see [How to Develop](https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-pixelmap-image-editing#section762153411810) in section "Image Inversion Filter Adding" of "Image Editing Using PixelMap".

#### Image Blur Filter Adding

#### When to Use

Select the blur filter to display the image in blur effect. The following figure shows the implementation effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/M79YIwAgTbOGn3t2i6hN5A/en-us_image_0000002795563998.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=211A94944D2398C4160731D80DF9A1A401C1F0789C067CD16D71EA7CAC336313)

#### How to Implement

For details about the implementation principles, see [How to Implement](https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-pixelmap-image-editing#section111617598176) in section "Image Blur Filter Adding" of "Image Editing Using PixelMap".

#### How to Develop

For details about the development procedure, see [How to Develop](https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-pixelmap-image-editing#section24363011810) in section "Image Blur Filter Adding" of "Image Editing Using PixelMap".

#### Image Watermark Editing

#### When to Use

Tap the watermark editing button. In the displayed dialog box, enter the watermark content to add a watermark to the image. You can also adjust the position, size, transparency, rotation angle, and whether to repeat the watermark. The following figure shows the implementation effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/rwNKUQuETUKuec74bysieA/en-us_image_0000002795404060.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B93F443D1BAC8A937EEF51372E99DC81BD734A128C18B8DD96125038086E6F0)

#### How to Implement

Use [OffscreenCanvas](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-offscreencanvas) to draw the original image on the canvas, use [OffscreenCanvasRenderingContext2D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-offscreencanvasrenderingcontext2d) to set the watermark font, transparency, and rotation, use [fillText()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-common-method#filltext) to draw the watermark text, and then obtain the combined PixelMap to update the preview. Repeating a watermark is to cyclically draw a watermark on the canvas at a fixed interval.

#### How to Develop

1. Define the addTextWatermark() method in the PixelMapManager class to draw a single watermark.
  1. Call getImageInfo() to obtain the original size of the image, and call px2vp() to convert the px unit to the vp unit.
    ```
    // Obtain the cloned baseline pixel image.
    const px = this.getStartEditPixelMap(EditType.WATER);
    const imageInfo = await px.getImageInfo();
    const size = imageInfo.size;
    const imageWidth = uiContext.px2vp(size?.width);
    const imageHeight = uiContext.px2vp(size?.height);
    ```
  2. Use OffscreenCanvas to create an offscreen canvas, call getContext() to create an OffscreenCanvasRenderingContext2D object for the 2D rendering context, and use drawImage() to draw the original image on the canvas. Then, set the watermark font, fill color, and transparency.
    ```
    // Create offscreenCanvas.
    const offscreenCanvas = new OffscreenCanvas(imageWidth, imageHeight);
    // Get the drawing context of the offscreenCanvas component.
    const offscreenCanvasContext = offscreenCanvas.getContext('2d') as OffscreenCanvasRenderingContext2D;
    // Draw the original image on the canvas.
    offscreenCanvasContext.drawImage(pixelMap, 0, 0, imageWidth, imageHeight);
    // Set watermark text style.
    offscreenCanvasContext.font = `${uiContext.fp2px(config.fontSize)}px sans-serif`;
    offscreenCanvasContext.fillStyle = config.color;
    offscreenCanvasContext.globalAlpha = config.opacity;
    ```
  3. Measure the watermark text size using measureText() and call calculateWatermarkPosition() to calculate the watermark position.
    Check whether the watermark text is rotated using **rotation**.
    - If the watermark text is rotated: Save the current drawing context, move the coordinates to the center of the watermark text, rotate the coordinate axis clockwise, draw the watermark text using the watermark content as the origin, and restore the saved drawing context.
    - If the watermark text is not rotated: Draw the watermark text directly using fillText().
    ```
    // Measure text width and calculate watermark position.
    const textMetrics = offscreenCanvasContext.measureText(config.text);
    const textWidth = textMetrics.width;
    const textHeight = config.fontSize;
    
    const position = this.calculateWatermarkPosition(imageWidth, imageHeight, textWidth, textHeight, config.position);
    
    if (config.rotation && config.rotation !== 0) {
      offscreenCanvasContext.save();
      // Translate to the center of rotation.
      offscreenCanvasContext.translate(position.x + textWidth / 2, position.y + textHeight / 2);
      // rotate
      offscreenCanvasContext.rotate((config.rotation * Math.PI) / 180);
      offscreenCanvasContext.fillText(config.text, -textWidth / 2, textHeight / 4);
      offscreenCanvasContext.restore();
    } else {
      // No rotation, draw directly.
      offscreenCanvasContext.fillText(config.text, position.x, position.y + textHeight);
    }
    ```
  4. Obtain the drawn PixelMap from the canvas using the getPixelMap() method, update the preview, and save the PixelMap.
    ```
    const watermarkedPixelMap = offscreenCanvasContext.getPixelMap(0, 0, imageWidth, imageHeight);
    Logger.info(TAG, 'Watermark added successfully');
    this.notifyPreviewUpdate(watermarkedPixelMap);
    this.finalEditPixelMap = watermarkedPixelMap;
    ```
2. When drawing repeated watermarks, use actualSpacing in addRepeatedWatermark() to control the spacing between watermark contents, and use a double-layer for loop to tile the watermarks.
  ```
  const defaultSpacing: SpacingConfig = { x: 200, y: 150 };
  const actualSpacing = spacing || defaultSpacing;
  // ...
  for (let x = 0; x < imageWidth; x += actualSpacing.x) {
    for (let y = 0; y < imageHeight; y += actualSpacing.y) {
      if (config.rotation && config.rotation !== 0) {
        context.save();
        context.translate(x + textWidth / 2, y + textHeight / 2);
        context.rotate((config.rotation * Math.PI) / 180);
        context.fillText(config.text, -textWidth / 2, textHeight / 4);
        context.restore();
      } else {
        context.fillText(config.text, x, y + textHeight);
      }
    }
  }
  ```
3. In the tap event, call the addWatermark() method to define the watermark configuration object config. Determine whether to call the corresponding method based on the isRepeated variable, and pass the config object and PixelMap. Use the flushPixelMapChange() method to execute drawImageOnCanvas() and draw the updated PixelMap to the canvas, thereby adding the watermark to the image.
  ```
  // Add watermark
  private async addWatermark() {
    if (!this.previewPixelMap || this.watermarkText.trim() === '') {
      return;
    }
    try {
      const config: WatermarkConfig = {
        text: this.watermarkText,
        position: this.currentPosition,
        fontSize: this.fontSize,
        color: this.watermarkColor,
        opacity: this.watermarkOpacity,
        rotation: this.rotation
      };
  
      if (this.isRepeated) {
        // Add duplicate watermark.
        this.pixelMapManager?.addRepeatedWatermark(this.previewPixelMap, config);
      } else {
        // Add single watermark.
        this.pixelMapManager?.addTextWatermark(this.previewPixelMap, config);
      }
  
      this.flushPixelMapChange();
      this.hasWatermark = true;
    } catch (error) {
      hilog.error(DOMAIN, TAG, '%{public}s, %{public}s', 'Adding watermark failed:', JSON.stringify(error));
    }
  }
  ```

#### Sample Code

- Image Editing Using PixelMap and Canvas
