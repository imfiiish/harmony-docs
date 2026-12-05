---
title: "Long Screenshot"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-long-screenshot
fileName: arkts-long-screenshot
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > UI Scene-based Capabilities"
updated: "2026-12-02 11:50:45"
---
# Long Screenshot

#### Overview

In mobile applications, the standard screenshot method only captures the content currently displayed on the screen, which is inconvenient for long pages or documents that extend beyond the visible area. When users need to share or save lengthy content, such as chat histories, web articles, or event posters, they often have to take multiple screenshots to ensure completeness. To address this issue, this section will introduce the long screenshot feature which allows users to capture the entire page with a single tap, making it easier to share and save information.

The long screenshot feature applies to UI components that support scrolling, such as the **List**, **Scroll**, and **Web** components. This topic uses the **List** component as an example to describe how to implement the long screenshot function. The long screenshot function is implemented by using the [Scroller](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scroller) controller and the getComponentSnapshot().[get()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-componentsnapshot#get12-1) method of the UIContext.

#### How to Implement

The **List** component can simulate user scrolling behavior, use the **getComponentSnapshot().get()** method to capture images at different positions, and combine these images to obtain a long screenshot. The **List** component uses the APIs related to [Scroller](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scroller) to control the scrolling of the component.

The principle of long screenshot stitching is as follows: After each scroll, the newly visible content is cropped and appended to the previous screenshot. This process is repeated sequentially.

**Figure 1** Principle of long screenshot stitching

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/04/v3/zmZpEi5iQHenE43K_qZtQA/en-us_image_0000002800269370.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=BD516849A994391DDA74C364E8A1C67292E9FFD2887FF9F3BE015D2AD439B4BA)

The process is as follows:

**Figure 2** Process of scrolling a long screenshot

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/myUYST41RPSjM2Sy5aktsQ/en-us_image_0000002800109436.png?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=E57490A4D57DBA1C809FA8FD41D078081C018F766720EF7B132BC02D3612AF7F)

During long screenshot stitching, all screenshots are temporarily cached in the memory. In scenarios with unlimited scrolling or a large amount of data, the height of a single screenshot must be limited to prevent high memory usage from affecting application performance.

#### Implementing Long Screenshot for Scrollable Components

The scrollable components such as **List**, **Scroll**, **Grid**, and **WaterFlow** use **Scroller** to control the scrolling. This section uses the **List** component as an example to describe how to implement the long screenshot feature of the scrollable components. The following describes two common long screenshot scenarios: one-tap screenshot and scrolling screenshot.

#### One-Tap Screenshot

**Description**

One-tap screenshot captures the component data from the top to the bottom. During the process, users will not see the page scroll. This solution is generally used in scenarios where screenshots are shared and a small amount of data is stored.

**Implementation Effect**

Tap **One-Tap Screenshot** to generate a long screenshot of the entire list.

**Development Process**

1. Bind a scrolling controller to **List** and add a listener.
  1. Bind the [Scroller](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#scroller) controller to the **List** component to control its scrolling behavior, and bind a customized ID to the **List** component.
  2. Use the [onDidScroll()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-scroll#ondidscroll12) method to monitor and obtain the scrolling offset in real time to ensure the accuracy of the screenshot stitching position.
  3. In addition, use the [onAreaChange()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-component-area-change-event#onareachange) event to obtain the dimensions of the **List** component and to accurately calculate the size of the screenshot area.
    ```
    @ComponentV2
    export struct ScrollSnapshot {
      @Local sizeInfo: WindowSizeInfo =
        AppStorageV2.connect(WindowSizeInfo, 'windowSizeInfo', () => new WindowSizeInfo()) ?? new WindowSizeInfo();
      // Mask image that covers the component during the screenshot process.
      @Local componentMaskImage: PixelMap | undefined = undefined;
      // Whether to tap to stop scrolling.
      @Local isEnableScroll: boolean = true;
      // Whether to display the preview window.
      @Local isShowPreview: boolean = false;
      // Stitched long screenshot.
      @Local mergedImage: PixelMap | undefined = undefined;
      // Scroller.
      private scroller: Scroller = new Scroller();
      private listComponentWidth: number = 0;
      private listComponentHeight: number = 0;
      // Current offset of the List component.
      private curYOffset: number = 0;
      private scrollHeight: number = 0;
      // ...
      build() {
        // ...
            Stack() {
              // ...
              List({
                space: 12,
                scroller: this.scroller
              })
              // ...
              .id(LIST_ID)
              .onDidScroll(() => {
                this.curYOffset = this.scroller.currentOffset().yOffset;
              })
              .onAreaChange((oldValue, newValue) => {
                this.listComponentWidth = newValue.width as number;
                this.listComponentHeight = newValue.height as number;
                this.scrollHeight = this.listComponentHeight;
              })
              .onClick(() => {
                // Tap the list to stop scrolling.
                if (!this.isEnableScroll) {
                  this.scroller.scrollBy(0, 0);
                  this.isClickStop = true;
                }
              })
            }
            .width('100%')
            .layoutWeight(1)
            .padding({
              left: 16,
              right: 16,
              top: 16
            })
            .bindContentCover(this.isShowPreview!!, this.previewWindowComponent(),
              {
                modalTransition: ModalTransition.NONE,
                onWillDismiss: (action: DismissContentCoverAction) => {
                  if (action.reason === DismissReason.PRESS_BACK) {
                    Logger.info('BindContentCover dismiss reason is back pressed');
                  }
                }
              })
            Row({ space: 12 }) {
              Button($r('app.string.one_click_snapshot'))
                .layoutWeight(1)
                .onClick(() => {
                  this.onceSnapshot();
                })
              Button($r('app.string.scroll_snapshot'))
                .layoutWeight(1)
                .onClick(() => {
                  // Prevent the user from clicking the button during screenshot capture.
                  // The method is repeatedly called, causing an exception.
                  if (this.scrollYOffsets.length === 0) {
                    this.scrollSnapshot();
                  }
                })
            }
            .width('100%')
            .padding({
              left: 16,
              right: 16,
              bottom: this.sizeInfo.naviIndicatorHeight + 16,
              top: 12
            })
          }
        }
        .title($r('app.string.title_scroll_snapshot'))
        .backgroundColor($r('sys.color.background_secondary'))
      }
    }
    ```
2. Add a mask to **List** and initialize the scrolling position.
  The one-tap screenshot feature ensures that users are not aware of the scrolling of the page during the entire process. This is achieved by capturing a screenshot of the current screen to generate a mask image that covers the list. At the same time, the current scroll offset (**yOffsetBefore**) is recorded. This recorded offset is used to restore the list to its original position after the screenshot process is completed, ensuring that the user does not notice any changes to the page.
  For screenshot integrity, after the mask image is applied, the **scrollTo()** method is used to temporarily scroll the list to the top. This ensures that the screenshot starts from the topmost part of the list.
  ```
  @ComponentV2
  export struct ScrollSnapshot {
    @Local sizeInfo: WindowSizeInfo =
      AppStorageV2.connect(WindowSizeInfo, 'windowSizeInfo', () => new WindowSizeInfo()) ?? new WindowSizeInfo();
    // Mask image that covers the component during the screenshot process.
    @Local componentMaskImage: PixelMap | undefined = undefined;
    // Whether to tap to stop scrolling.
    @Local isEnableScroll: boolean = true;
    // Whether to display the preview window.
    @Local isShowPreview: boolean = false;
    // Stitched long screenshot.
    @Local mergedImage: PixelMap | undefined = undefined;
    // Scroller.
    private scroller: Scroller = new Scroller();
    private listComponentWidth: number = 0;
    private listComponentHeight: number = 0;
    // Current offset of the List component.
    private curYOffset: number = 0;
    private scrollHeight: number = 0;
    // Component location backed up before screenshot.
    private yOffsetBefore: number = 0;
    // ...
    /**
     * One-tap screenshot
     */
    async onceSnapshot() {
      await this.beforeSnapshot();
      await this.snapAndMerge();
      await this.afterSnapshot();
      // ...
    }
  
    // ...
  
    async beforeSnapshot() {
      try {
        this.yOffsetBefore = this.curYOffset;
        // Take a screenshot of the loaded List component and use it as the cover image of the List component.
        this.componentMaskImage = await this.getUIContext().getComponentSnapshot().get(LIST_ID);
        this.scroller.scrollTo({
          xOffset: 0,
          yOffset: 0,
          animation: {
            duration: 200
          }
        });
        // ...
        await CommonUtils.sleep(200);
      } catch (err) {
        let error = err as BusinessError;
        Logger.error(TAG, `beforeSnapshot err, errCode: ${error.code}, error message: ${error.message}`);
      }
    }
  
    async afterSnapshot() {
      this.scroller.scrollTo({
        xOffset: 0,
        yOffset: this.yOffsetBefore,
        animation: {
          duration: 200
        }
      });
      await CommonUtils.sleep(200);
    }
  
  
    async afterGeneratorImage() {
      // Delay used for transition animations.
      await CommonUtils.sleep(200);
      this.componentMaskImage = undefined;
      this.scrollYOffsets.length = 0;
      this.areaArray.length = 0;
    }
    // ...
    build() {
      // ...
          Stack() {
            // Mask layer for the screenshot process to prevent users from perceiving quick screen sliding.
            // Improve user experience.
            if (this.componentMaskImage) {
              Image(this.componentMaskImage)
              // ...
            }
            List({
              space: 12,
              scroller: this.scroller
            })
            // ...
            .id(LIST_ID)
            .onDidScroll(() => {
              this.curYOffset = this.scroller.currentOffset().yOffset;
            })
            .onAreaChange((oldValue, newValue) => {
              this.listComponentWidth = newValue.width as number;
              this.listComponentHeight = newValue.height as number;
              this.scrollHeight = this.listComponentHeight;
            })
            .onClick(() => {
              // Tap the list to stop scrolling.
              if (!this.isEnableScroll) {
                this.scroller.scrollBy(0, 0);
                this.isClickStop = true;
              }
            })
          }
          // ...
    }
  }
  ```
3. Perform cyclical scrolling to capture screenshots, and then crop and cache the screenshot data.
  1. Record the position of each scrolling to the **scrollYOffsets** array and use the **componentSnapshot.get(LIST_ID)** method to obtain the screenshot of the current screen.
  2. If the screenshot is not taken for the first time, use the [crop](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap#crop9) method to capture the area that is scrolled in from the bottom, and then call the **pixmap.readPixelsSync(area)** method to read the screenshot data to the buffer area and save the area in a set for subsequent image stitching.
  3. If the page has not reached the bottom, continue scrolling and recursively call the **snapAndMerge()** method to take more screenshots. Once the bottom is reached, call the **mergeImage()** method to stitch all the collected screenshot fragments together to generate a complete long screenshot. Additionally, the height of the screenshot is limited to prevent overly large images from consuming too much memory and affecting application performance. For example, set the maximum height of a long screenshot to no more than 5,000.
    ```
    /**
     * One-click screenshot: Loop capture and stitch
     */
    async snapAndMerge() {
      try {
        this.scrollYOffsets.push(this.curYOffset);
        // Call the component snapshot API to obtain the current snapshot.
        const pixelMap = await this.getUIContext().getComponentSnapshot().get(LIST_ID);
        // Obtain the number of bytes per row of this PixelMap object.
        let area: image.PositionArea =
          await ImageUtils.getSnapshotArea(this.getUIContext(), pixelMap, this.scrollYOffsets, this.listComponentWidth,
            this.listComponentHeight);
        this.areaArray.push(area);
        // Check whether the bottom is reached during the loop.
        if (!this.scroller.isAtEnd()) {
          CommonUtils.scrollAnimation(this.scroller, 200, this.scrollHeight);
          await CommonUtils.sleep(200);
          await this.snapAndMerge();
        } else {
          this.mergedImage =
            await ImageUtils.mergeImage(this.getUIContext(), this.areaArray,
              this.scrollYOffsets[this.scrollYOffsets.length - 1], this.listComponentHeight);
        }
      } catch (err) {
        let error = err as BusinessError;
        Logger.error(TAG, `snapAndMerge err, errCode: ${error.code}, error message: ${error.message}`);
      }
    }
    ```
    ```
    /**
     * Read the PixelMap object of the screenshot to the buffer.
     * @param {PixelMap} pixelMap - PixelMap of the screenshot.
     * @param {number[]} scrollYOffsets - Array of y-axis offsets for scrolling the component.
     * @param {number} listWidth - Width of the List component.
     * @param {number} listHeight - Height of the List component.
     * @returns {image.PositionArea} Image buffer.
     */
    static async getSnapshotArea(uiContext: UIContext, pixelMap: PixelMap, scrollYOffsets: number[], listWidth: number,
      listHeight: number): Promise<image.PositionArea> {
      // Obtain the number of bytes per row of this PixelMap object.
      let stride = pixelMap.getBytesNumberPerRow();
      // Obtain the total number of bytes of this PixelMap object.
      let bytesNumber = pixelMap.getPixelBytesNumber();
      let buffer: ArrayBuffer = new ArrayBuffer(bytesNumber);
      // Area size, which is read by area. PositionArea describes data in the specified area image.
      let len = scrollYOffsets.length;
    
      // Except for the first screenshot which requires no cropping, subsequent screenshots need to be cropped to retain only the newly added areas.
      if (scrollYOffsets.length >= 2) {
        // Actual scrolling distance.
        let realScrollHeight = scrollYOffsets[len - 1] - scrollYOffsets[len - 2];
        Logger.info(TAG, `getSnapshotArea: realScrollHeight=${realScrollHeight}, listHeight=${listHeight}`);
        if (realScrollHeight > 0 && listHeight - realScrollHeight > 0) {
          let cropRegion: image.Region = {
            x: 0,
            y: Math.ceil(uiContext.vp2px(listHeight - realScrollHeight)),
            size: {
              height: uiContext.vp2px(realScrollHeight),
              width: uiContext.vp2px(listWidth)
            }
          };
          // Crop the scrolling area.
          try {
            await pixelMap.crop(cropRegion);
          } catch (err) {
            let error = err as BusinessError;
            Logger.error(TAG, `crop err, code: ${error.code}, message: ${error.message}`);
          }
        }
      }
    
      let area: image.PositionArea = {
        pixels: buffer,
        offset: 0,
        stride: stride,
        region: {
          size: {
            width: 0,
            height: 0
          },
          x: 0,
          y: 0
        }
      }
    
      try {
        let imgInfo = pixelMap.getImageInfoSync();
        // Area size, which is read by area. PositionArea describes data in the specified area of an image.
        area = {
          pixels: buffer,
          offset: 0,
          stride: stride,
          region: {
            size: {
              width: imgInfo.size.width,
              height: imgInfo.size.height
            },
            x: 0,
            y: 0
          }
        }
        // Write data to the specified area.
        pixelMap.readPixelsSync(area);
      } catch (err) {
        let error = err as BusinessError;
        Logger.error(TAG, `getSnapshotArea err, code: ${error.code}, message: ${error.message}`);
      }
      return area;
    }
    ```
4. Stitch the screenshot fragments together.
  Call the **image.createPixelMapSync()** method to create the long screenshot **longPixelMap**, and traverse the previously saved screenshot fragment data (**(this.areaArray)**) to construct an **image.PositionArea** object **area**. Then, call the **longPixelMap.writePixelsSync(area)** method to write each fragment to the correct position, thereby stitching them together into a complete long screenshot.
  ```
  /**
   * Stitch the image area array into a long screenshot.
   * @param {image.PositionArea[]} areaArray - Screenshot area.
   * @param {number} lastOffsetY - Y-axis offset of the last screenshot.
   * @param {number} listWidth - Width of the List component.
   * @param {number} listHeight - Height of the List component.
   * @returns {PixelMap} Stitched long screenshot.
   */
  static async mergeImage(uiContext: UIContext, areaArray: image.PositionArea[], lastOffsetY: number,
    listHeight: number): Promise<PixelMap> {
    // Create a PixelMap for the long screenshot.
    let opts: image.InitializationOptions = {
      editable: true,
      pixelFormat: PIXEL_FORMAT_RGBA_8888,
      size: {
        // Ensure that the width of the PixelMap is greater than the width of the area.
        width: ImageUtils.getMaxAreaWidth(areaArray),
        height: uiContext.vp2px(lastOffsetY + listHeight)
      }
    };
    let longPixelMap = image.createPixelMapSync(opts);
    let imgPosition: number = 0;
  
    for (let i = 0; i < areaArray.length; i++) {
      let readArea = areaArray[i];
      let area: image.PositionArea = {
        pixels: readArea.pixels,
        offset: 0,
        stride: readArea.stride,
        region: {
          size: {
            width: readArea.region.size.width,
            height: readArea.region.size.height
          },
          x: 0,
          y: imgPosition
        }
      }
      imgPosition += readArea.region.size.height;
      try {
        longPixelMap.writePixelsSync(area);
      } catch (err) {
        let error = err as BusinessError;
        Logger.error(TAG, `writePixelsSync err, code: ${error.code}, message: ${error.message}`);
      }
    }
    return longPixelMap;
  }
  ```
5. Restore the page to the position before the screenshot is taken.
  ```
  async afterSnapshot() {
    this.scroller.scrollTo({
      xOffset: 0,
      yOffset: this.yOffsetBefore,
      animation: {
        duration: 200
      }
    });
    await CommonUtils.sleep(200);
  }
  ```
6. Use the security component **SaveButton** to save the screenshot to the album.
  Use the [SaveButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-security-components-savebutton) security control and [@ohos.file.photoAccessHelper (Album Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-photoaccesshelper) module to save the screenshot to the album.
  ```
  SaveButton({
    icon: SaveIconStyle.FULL_FILLED,
    text: SaveDescription.SAVE_IMAGE,
    buttonType: ButtonType.Capsule
  })
  // ...
    .onClick((event, result) => {
      this.saveSnapshot(result);
    })
  ```
  ```
  /**
   * Save the image to the album.
   * @param {SaveButtonOnClickResult} result - Result returned by the security control.
   */
  async saveSnapshot(result: SaveButtonOnClickResult): Promise<void> {
    try {
      if (result === SaveButtonOnClickResult.SUCCESS) {
        const helper = photoAccessHelper.getPhotoAccessHelper(this.context);
        const uri = await helper.createAsset(photoAccessHelper.PhotoType.IMAGE, 'png');
        // Use the URI to open the file for continuous writing.
        const file = await fileIo.open(uri, fileIo.OpenMode.READ_WRITE | fileIo.OpenMode.CREATE);
        const imagePackerApi: image.ImagePacker = image.createImagePacker();
        const packOpts: image.PackingOption = {
          format: 'image/png',
          quality: 100,
        };
        imagePackerApi.packToData(this.mergedImage, packOpts).then((data) => {
          fileIo.writeSync(file.fd, data);
          fileIo.closeSync(file.fd);
          Logger.info(TAG, `Succeeded in packToFile`);
          this.getUIContext().getPromptAction().showToast({
            message: $r('app.string.save_album_success'),
            duration: 1800
          })
        }).catch((error: BusinessError) => {
          Logger.error(TAG, `Failed to packToFile. Error code is ${error.code}, message is ${error.message}`);
        });
      }
      // ...
    } catch (err) {
      let error = err as BusinessError;
      Logger.error(TAG, `saveSnapshot err, errCode: ${error.code}, error message: ${error.message}`);
    }
  }
  ```

#### Scrolling Screenshots

**Description**

This solution allows users to control the start and end positions of a long screenshot, improving use flexibility. It is applicable to scenarios with a large amount of data and allows users to selectively save specific data in the scrollable component.

**Implementation Effect**

After users tap the **Scrolling Screenshot** button, the list automatically scrolls. When users tap any item in the list, the scrolling stops immediately and the system starts to capture screenshots from the time when the scrolling starts to the time when the scrolling stops.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/xCBSaJIRRImlaKx3LMx38w/en-us_image_0000002828549329.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130422Z&HW-CC-Expire=31536000000&HW-CC-Sign=85E5B0BA390894B02259E73878CD94A3FE663B547DC96DE35ADA8225D24A9DD6)

**Function implementation**

The implementation process of the scrolling screenshot feature is the same as that of the one-tap screenshot feature. Therefore, the entire process is not described in detail herein, and only several key differences are focused on, for example, scrolling control and offset recording, which are respectively described in the following 1 and 2.

1. To prevent manual scrolling from interfering with screenshots, disable the manual scrolling function of the list. You can set the [enableScrollInteraction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#enablescrollinteraction10) attribute of the **List** component to control whether to allow manual scrolling.
  Set **isEnableScroll** to **false** to disable scrolling interaction before screenshot capture. When users tap a list item to end the screenshot, the **scroller.scrollBy(0, 0)** method is called to ensure that the list stops scrolling immediately.
  ```
  @ComponentV2
  export struct ScrollSnapshot {
    // ...
    /**
     * Scrolling screenshots
     */
    async scrollSnapshot() {
      // Disable manual scrolling of the list during screenshot capture
      // to avoid interference with the screenshot.
      this.isEnableScroll = false;
      // Save the current position of the component for restoration.
      this.yOffsetBefore = this.curYOffset;
      // Set the prompt to be centered.
      await this.scrollSnapAndMerge();
      // ...
      this.isEnableScroll = true;
      this.isClickStop = false;
    }
  
    /**
     * One-click screenshot: Loop capture and stitch
     */
    async snapAndMerge() {
      try {
        this.scrollYOffsets.push(this.curYOffset);
        // Call the component snapshot API to obtain the current snapshot.
        const pixelMap = await this.getUIContext().getComponentSnapshot().get(LIST_ID);
        // Obtain the number of bytes per row of this PixelMap object.
        let area: image.PositionArea =
          await ImageUtils.getSnapshotArea(this.getUIContext(), pixelMap, this.scrollYOffsets, this.listComponentWidth,
            this.listComponentHeight);
        this.areaArray.push(area);
        // Check whether the bottom is reached during the loop.
        if (!this.scroller.isAtEnd()) {
          CommonUtils.scrollAnimation(this.scroller, 200, this.scrollHeight);
          await CommonUtils.sleep(200);
          await this.snapAndMerge();
        } else {
          this.mergedImage =
            await ImageUtils.mergeImage(this.getUIContext(), this.areaArray,
              this.scrollYOffsets[this.scrollYOffsets.length - 1], this.listComponentHeight);
        }
      } catch (err) {
        let error = err as BusinessError;
        Logger.error(TAG, `snapAndMerge err, errCode: ${error.code}, error message: ${error.message}`);
      }
    }
  
  
    /**
     * Scrolling screenshot: Loop capture and stitch
     */
    async scrollSnapAndMerge() {
      try {
        // Record the scrolling offset array.
        this.scrollYOffsets.push(this.curYOffset - this.yOffsetBefore);
        Logger.info(TAG, `scrollSnapAndMerge: curYOffset=${this.curYOffset}, yOffsetBefore=${this.yOffsetBefore}, isAtEnd=${this.scroller.isAtEnd()}, scrollHeight=${this.scrollHeight}`);
        // Call the snapshot API to obtain the current snapshot.
        const pixelMap = await this.getUIContext().getComponentSnapshot().get(LIST_ID);
        if (!pixelMap) {
          Logger.error(TAG, 'scrollSnapAndMerge: component snapshot is null');
          return;
        }
        // Obtain the number of bytes per row of this PixelMap object.
        let area: image.PositionArea =
          await ImageUtils.getSnapshotArea(this.getUIContext(), pixelMap, this.scrollYOffsets, this.listComponentWidth,
            this.listComponentHeight);
        this.areaArray.push(area);
  
        // Check whether the bottom is reached during the loop and whether the user has stopped capturing screenshots.
        if (!this.scroller.isAtEnd() && !this.isClickStop) {
          // If the bottom is not reached, scroll to the next page.
          CommonUtils.scrollAnimation(this.scroller, 1000, this.scrollHeight);
          await CommonUtils.sleep(1500);
          await this.scrollSnapAndMerge();
        } else {
          // Stitch the buffer collected from each round after scrolling to the bottom.
          // Generate a long screenshot.
          this.mergedImage =
            await ImageUtils.mergeImage(this.getUIContext(), this.areaArray,
              this.scrollYOffsets[this.scrollYOffsets.length - 1], this.listComponentHeight);
        }
      } catch (err) {
        let error = err as BusinessError;
        Logger.error(TAG, `scrollSnapAndMerge err, errCode: ${error.code}, message: ${error.message}, stack: ${error.stack ?? ''}`);
      }
    }
  
    async beforeSnapshot() {
      try {
        this.yOffsetBefore = this.curYOffset;
        // Take a screenshot of the loaded List component and use it as the cover image of the List component.
        this.componentMaskImage = await this.getUIContext().getComponentSnapshot().get(LIST_ID);
        this.scroller.scrollTo({
          xOffset: 0,
          yOffset: 0,
          animation: {
            duration: 200
          }
        });
        this.isShowPreview = true;
        // Delay to ensure that the scrolling has reached the top.
        await CommonUtils.sleep(200);
      } catch (err) {
        let error = err as BusinessError;
        Logger.error(TAG, `beforeSnapshot err, errCode: ${error.code}, error message: ${error.message}`);
      }
    }
  
    async afterSnapshot() {
      this.scroller.scrollTo({
        xOffset: 0,
        yOffset: this.yOffsetBefore,
        animation: {
          duration: 200
        }
      });
      await CommonUtils.sleep(200);
    }
  
  
    async afterGeneratorImage() {
      // Delay used for transition animations.
      await CommonUtils.sleep(200);
      this.componentMaskImage = undefined;
      this.scrollYOffsets.length = 0;
      this.areaArray.length = 0;
    }
  
    @Builder
    previewWindowComponent() {
      Column() {
        SnapshotPreview({
          mergedImage: this.mergedImage,
          onMergedImageChange: (value: PixelMap | undefined) => { this.mergedImage = value; },
          isShowPreview: this.isShowPreview,
          onIsShowPreviewChange: (value: boolean) => { this.isShowPreview = value; }
        })
      }
    }
    build() {
      // ...
            List({
              space: 12,
              scroller: this.scroller
            })
            // ...
            .id(LIST_ID)
            .onDidScroll(() => {
              this.curYOffset = this.scroller.currentOffset().yOffset;
            })
            .onAreaChange((oldValue, newValue) => {
              this.listComponentWidth = newValue.width as number;
              this.listComponentHeight = newValue.height as number;
              this.scrollHeight = this.listComponentHeight;
            })
            .onClick(() => {
              // Tap to stop scrolling the list.
              if (!this.isEnableScroll) {
                this.scroller.scrollBy(0, 0);
                this.isClickStop = true;
              }
            })
          }
          .width('100%')
          .layoutWeight(1)
          .padding({
            left: 16,
            right: 16,
            top: 16
          })
          .bindContentCover(this.isShowPreview!!, this.previewWindowComponent(),
            {
              modalTransition: ModalTransition.NONE,
              onWillDismiss: (action: DismissContentCoverAction) => {
                if (action.reason === DismissReason.PRESS_BACK) {
                  Logger.info('BindContentCover dismiss reason is back pressed');
                }
              }
            })
          // ...
    }
  }
  ```
2. The scrolling snapshot feature initiates the screenshot process based on the current coordinates. To calculate the scrolling offset relative to the initial position, subtract **this.yOffsetBefore** from **this.curYOffset**.
  ```
  /**
   * Scrolling screenshot: Loop capture and stitch
   */
  async scrollSnapAndMerge() {
    try {
      // Record the scrolling offset array.
      this.scrollYOffsets.push(this.curYOffset - this.yOffsetBefore);
      Logger.info(TAG, `scrollSnapAndMerge: curYOffset=${this.curYOffset}, yOffsetBefore=${this.yOffsetBefore}, isAtEnd=${this.scroller.isAtEnd()}, scrollHeight=${this.scrollHeight}`);
      // Call the snapshot API to obtain the current snapshot.
      const pixelMap = await this.getUIContext().getComponentSnapshot().get(LIST_ID);
      if (!pixelMap) {
        Logger.error(TAG, 'scrollSnapAndMerge: component snapshot is null');
        return;
      }
      // Obtain the number of bytes per row of this PixelMap object.
      let area: image.PositionArea =
        await ImageUtils.getSnapshotArea(this.getUIContext(), pixelMap, this.scrollYOffsets, this.listComponentWidth,
          this.listComponentHeight);
      this.areaArray.push(area);
  
      // Check whether the bottom is reached during the loop and whether the user has stopped capturing screenshots.
      if (!this.scroller.isAtEnd() && !this.isClickStop) {
        // If the bottom is not reached, scroll to the next page.
        CommonUtils.scrollAnimation(this.scroller, 1000, this.scrollHeight);
        await CommonUtils.sleep(1500);
        await this.scrollSnapAndMerge();
      } else {
        // Stitch the buffer collected from each round after scrolling to the bottom.
        // Generate a long screenshot.
        this.mergedImage =
          await ImageUtils.mergeImage(this.getUIContext(), this.areaArray,
            this.scrollYOffsets[this.scrollYOffsets.length - 1], this.listComponentHeight);
      }
    } catch (err) {
      let error = err as BusinessError;
      Logger.error(TAG, `scrollSnapAndMerge err, errCode: ${error.code}, message: ${error.message}, stack: ${error.stack ?? ''}`);
    }
  }
  ```
3. Different from one-tap screenshot, scrolling screenshot does not use the mask layer during execution. Users can directly view the scrolling effect of the list. To ensure natural and smooth visual experience, an animation effect is added when **scroller.scrollTo** is called.
  ```
  static scrollAnimation(scroller: Scroller, duration: number, scrollHeight: number): void {
    scroller.scrollTo({
      xOffset: 0,
      yOffset: (scroller.currentOffset().yOffset + scrollHeight),
      animation: {
        duration: duration,
        curve: Curve.Smooth,
        canOverScroll: false
      }
    });
  }
  ```

#### Sample Code

- Implementing the long screenshot function
