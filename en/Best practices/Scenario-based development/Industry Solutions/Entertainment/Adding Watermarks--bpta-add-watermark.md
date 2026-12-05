---
title: "Adding Watermarks"
source: https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-add-watermark
fileName: bpta-add-watermark
lang: en
section: "Best practices > Scenario-based development > Industry Solutions > Entertainment"
updated: "2026-11-23 13:52:44"
---
# Adding Watermarks

#### Overview

In software development, watermarks are embedded identifiers in app pages, images, or documents. They are usually presented in the form of text or graphics. Watermarks are used for the following purposes:

- Identifying origins: identifies the source or creator of an app or file, thereby safeguarding copyright claims.
- Protecting copyrights: carries copyright information to deter others from altering, misappropriating, or illegally duplicating the content.
- Enhancing aesthetics: used as an artistic element that gives a distinctive flair to images or apps.

This topic describes several typical scenarios for adding watermarks, with extensive figures and code examples. It aims to help you understand the basic concepts behind watermarking and become proficient in the development process.

- Adding a Watermark to an App Page
- Adding a Watermark to an Image
- Adding a Watermark to a PDF Document

#### Adding a Watermark to an App Page

#### When to Use

Watermark text is added to the background of an app page, as shown below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/__xoUiYoTW69TiL52AEkUw/en-us_image_0000002795564998.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=D28DEA9691BDDA42CA4649BF831C1D780F8D8DFF3E9A166835CBE4F3894282F6)

#### How to Implement

**Key Technologies**

The [Canvas](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-canvas) component is used to customize drawings. The [CanvasRenderingContext2D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-canvasrenderingcontext2d) class is used to draw content on the [Canvas](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-canvas) component. In this class, the [fillText()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-canvasrenderingcontext2d#filltext) API is used to draw text, and the [drawImage()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-canvasrenderingcontext2d#drawimage) API is used to draw images.

**Development Process**

1. Create a Canvas object and draw a watermark on the canvas.
2. Use the Stack component or the overlay attribute to blend the canvas with your UI components, ensuring they are displayed together.

#### How to Develop

1. Encapsulate the watermark component.
  1. Create a Canvas component and listen for the Canvas.onReady event, which is triggered when the Canvas component finishes initialization or its size changes. Call the draw() method in the callback of the event. You can also set the hitTestBehavior attribute of the Canvas component to prevent the watermark component from affecting hit testing of other components, allowing the page to interact normally.
    ```
    @Component
    export struct Watermark {
      private settings: RenderingContextSettings = new RenderingContextSettings(true);
      private context: CanvasRenderingContext2D = new CanvasRenderingContext2D(this.settings);
      // ...
      build() {
        Canvas(this.context)
          .width('100%')
          .height('100%')
          .hitTestBehavior(HitTestMode.Transparent)
          .onReady(() => this.draw())
      }
    }
    ```
  2. Implement the draw() method for the watermark. By default, the drawing begins at the canvas's upper-left corner, which is the origin of the coordinate system. You can place the watermark at various locations and angles across the canvas by manipulating the coordinate system through translation and rotation. For watermarks with a specific rotation angle, to ensure that the first watermark is fully visible, you need to adjust the starting point of the drawing. This adjustment is determined by the rotation angle and watermark size.
    - If the rotation angle is greater than 0, as depicted in the diagram, the watermark is shifted along the x-axis by a distance of positionX = tan(θ) × watermark height. Therefore, the new starting point is (positionX, 0).
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/7fAkhEZ1QhKpsJIFJuGUAA/en-us_image_0000002795405064.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=6395D830A9945EC245981EFE254450B436098800EFFC3C37DAEFB8F58263B931)
    - If the rotation angle is less than 0, as depicted in the diagram, the watermark is shifted along the y-axis by a distance of positionY = tan(θ) × watermark width. Therefore, the new starting point is (0, positionY).
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/xIvgdUhwQ5mbR1-Ks6uGow/en-us_image_0000002824005035.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=1F2BE88FFC37141CF6A58BDF3138B129AFD9E7E8060E008B6C9141D64D03F191)
    Finally, call **CanvasRenderingContext2D.**[fillText()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-canvasrenderingcontext2d#filltext) to draw the watermark text.
    ```
    @Prop watermarkWidth: number = 120;
    @Prop watermarkHeight: number = 120;
    @Prop watermarkText: string = this.getWatermarkText();
    @Prop rotationAngle: number = -30;
    @Prop fillColor: string | number | CanvasGradient | CanvasPattern = '#10000000';
    @Prop font: string = '16vp';
    
    draw() {
      this.context.fillStyle = this.fillColor;
      this.context.font = this.font;
      const colCount = Math.ceil(this.context.width / this.watermarkWidth);
      const rowCount = Math.ceil(this.context.height / this.watermarkHeight);
      for (let col = 0; col <= colCount; col++) {
        let row = 0;
        for (; row <= rowCount; row++) {
          const angle = this.rotationAngle * Math.PI / 180;
          this.context.rotate(angle);
          const positionX = this.rotationAngle > 0 ? this.watermarkHeight * Math.tan(angle) : 0;
          const positionY = this.rotationAngle > 0 ? 0 : this.watermarkWidth * Math.tan(-angle);
          this.context.fillText(this.watermarkText, positionX, positionY);
          this.context.rotate(-angle);
          this.context.translate(0, this.watermarkHeight);
        }
        this.context.translate(0, -this.watermarkHeight * row);
        this.context.translate(this.watermarkWidth, 0);
      }
    }
    ```
2. Merge the watermark component with the UI component for an integrated display.
  Method 1: Use **Stack** to place the watermark component above the UI component.
  ```
  Stack({ alignContent: Alignment.Center }) {
    Column() {
      Image($r('app.media.empty'))
        .width(110)
        .height(88)
        // ...
    }
    Watermark({ rotationAngle: 20 })
  }
  ```
  Method 2: Set the **overlay** attribute of the UI component so that the watermark component is displayed as the overlay of the UI component. Note that **watermarkBuilder** nests an additional parent Column. Therefore, you also need to set the [hitTestBehavior](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-hit-test-behavior#hittestbehavior) attribute of **Column** so the underlying page remains fully interactive.
  ```
  @Builder
  watermarkBuilder() {
    Column() {
      Watermark()
    }
    .hitTestBehavior(HitTestMode.Transparent)
  }
  build() {
    // ...
      Column() {
        Image($r('app.media.empty'))
          .width(110)
          .height(88)
          // ...
      }
      .justifyContent(FlexAlign.Center)
      .alignItems(HorizontalAlign.Center)
      .layoutWeight(1)
      .overlay(this.watermarkBuilder())
      // ...
  }
  ```

To apply the watermark app-wide or across multiple pages, extract **watermarkBuilder** in method 2 into an independent file and export the file to generate a global **watermarkBuilder**. Then add **.overlay** to the root node of any page that requires the watermark and bind **.overlay** to the global **watermarkBuilder**.

#### Adding a Watermark to an Image

#### When to Use

Watermarks are added to saved images and captured images. The final effect is as follows.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/2jYmnzJVQFiViKRDYeOT9A/en-us_image_0000002824005031.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=7233590237411F870B471354887CD646AC85EDE618F350D8378F79F540A0D68C)

#### How to Implement

**Key Technologies**

The [OffscreenCanvas](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-offscreencanvas) component offers a canvas that operates outside of the visible screen, which is an alternative to the [Canvas](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-canvas-canvas) component when you do not need to display the canvas output directly on the screen. The [OffscreenCanvasRenderingContext2D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-offscreencanvasrenderingcontext2d) class is used for off-screen rendering on the [OffscreenCanvas](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-components-offscreencanvas) component. In this class, the [fillText()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-offscreencanvasrenderingcontext2d#filltext) API is used to draw text, and the [drawImage()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-offscreencanvasrenderingcontext2d#drawimage) API is used to draw images.

**Development Process**

1. Parse an image to obtain the PixelMap data.
2. Create an off-screen canvas with the same width and height as those of the image.
3. Draw the image and watermark on the off-screen canvas in sequence.
4. Obtain the PixelMap data of the off-screen canvas.
5. Writes the PixelMap data to a file.

#### How to Develop

1. Parse an image to obtain the PixelMap data.
  1. Call resourceManager.getMediaContent() to obtain the image content in the form of ArrayBuffer data. Call image.createImageSource(buf: ArrayBuffer) to create an image source instance.
    **ImagePixelMap** is a custom type defined as **{ pixelMap: image.PixelMap, width: number, height: number }**.
    ```
    async getImagePixelMap(resource: Resource): Promise<ImagePixelMap | undefined> {
      let result: ImagePixelMap | undefined = undefined;
      try {
        const data: Uint8Array =
          await this.getUIContext().getHostContext()?.resourceManager.getMediaContent(resource.id) as Uint8Array;
        const arrayBuffer: ArrayBuffer = data.buffer.slice(data.byteOffset, data.byteLength + data.byteOffset);
        const imageSource: image.ImageSource = image.createImageSource(arrayBuffer);
        result = await imageSource2PixelMap(imageSource);
      } catch (e) {
        let err = e as BusinessError;
        hilog.error(0x0000, TAG, `failed code=${err.code}, message=${err.message}`);
      }
      return result;
    }
    ```
  2. Call ImageSource.getImageInfo() to obtain the image width and height, and call ImageSource.createPixelMap() to create a PixelMap object.
    ```
    export async function imageSource2PixelMap(imageSource: image.ImageSource): Promise<ImagePixelMap> {
      const imageInfo: image.ImageInfo = await imageSource.getImageInfo();
      const height = imageInfo.size.height;
      const width = imageInfo.size.width;
      const options: image.DecodingOptions = {
        editable: true,
        desiredSize: { height, width }
      };
      const pixelMap: PixelMap = await imageSource.createPixelMap(options);
      const result: ImagePixelMap = { pixelMap, width, height };
      return result;
    }
    ```
2. Draw an image and watermark on the off-screen canvas to obtain the PixelMap data that includes both the image and watermark.
  1. Create an off-screen canvas with the same width and height as those of the image. Ensure that the units are the same.
  2. Call OffscreenCanvasRenderingContext2D.drawImage() to draw an image on the off-screen canvas.
  3. Call OffscreenCanvasRenderingContext2D.fillText() to draw a watermark at the specified position on the off-screen canvas.
  4. Call OffscreenCanvasRenderingContext2D.getPixelMap() to create a PixelMap object based on the pixels in the specified area of the off-screen canvas.
    ```
    export function addWatermark(
      imagePixelMap: ImagePixelMap,
      text: string = 'watermark',
      drawWatermark?: (OffscreenContext: OffscreenCanvasRenderingContext2D) => void
    ): image.PixelMap {
      const height = uiContext?.px2vp(imagePixelMap.height) as number;
      const width = uiContext?.px2vp(imagePixelMap.width) as number;
      const offScreenCanvas = new OffscreenCanvas(width, height);
      const offScreenContext = offScreenCanvas.getContext('2d');
      offScreenContext.drawImage(imagePixelMap.pixelMap, 0, 0, width, height);
      if (drawWatermark) {
        drawWatermark(offScreenContext);
      } else {
        let displayWidth: number = 0;
        try {
          displayWidth = display.getDefaultDisplaySync().width;
        } catch (e) {
          let err = e as BusinessError;
          hilog.error(0x0000, TAG, `failed code=${err.code}, message=${err.message}`);
        }
        const vpWidth = uiContext?.px2vp(displayWidth) ?? displayWidth;
        const imageScale = width / vpWidth;
        offScreenContext.textAlign = 'right';
        offScreenContext.fillStyle = '#A2FFFFFF';
        offScreenContext.font = 12 * imageScale + 'vp';
        const padding = 5 * imageScale;
        offScreenContext.fillText(text, width - padding, height - padding);
      }
      return offScreenContext.getPixelMap(0, 0, width, height);
    }
    ```
3. Write the PixelMap data obtained after the watermark is added to the file.
  ```
  export async function saveToFile(pixelMap: image.PixelMap, context: Context): Promise<void> {
    try {
      const phAccessHelper = photoAccessHelper.getPhotoAccessHelper(context);
      const filePath = await phAccessHelper.createAsset(photoAccessHelper.PhotoType.IMAGE, 'png');
      const imagePacker = image.createImagePacker();
      const imageBuffer = await imagePacker.packToData(pixelMap, {
        format: 'image/png',
        quality: 100
      });
      const mode = fileIo.OpenMode.READ_WRITE | fileIo.OpenMode.CREATE;
      fd = (await fileIo.open(filePath, mode)).fd;
      await fileIo.truncate(fd);
      await fileIo.write(fd, imageBuffer);
    } catch (err) {
      hilog.error(0x0000, TAG, 'saveToFile error: ', JSON.stringify(err) ?? '');
    } finally {
      try {
        if (fd) {
          fileIo.close(fd);
        }
      } catch (e) {
        let err = e as BusinessError;
        hilog.error(0x0000, TAG, `close failed code=${err.code}, message=${err.message}`);
      }
    }
  }
  ```

#### Adding a Watermark to a PDF Document

#### When to Use

On the PDF preview page, click **Add watermark**. A PDF document with watermarks is generated and displayed on the preview page.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/UlUSq4ZGT2yI8mVH1w4pjQ/en-us_image_0000002823965047.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=43A8D73B1EE5CD9F290272C358C10820C7FE2464CE7C22D9E0A972C03F7AD22E)

#### How to Implement

**Key Technologies**

The [pdfService](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice) module provides apps with the capability of managing the header, footer, watermark, background, comment, and bookmark of PDF pages in a unified manner. The [TextWatermarkInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#textwatermarkinfo) and [ImageWatermarkInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#imagewatermarkinfo) classes provide the capabilities of creating text watermarks and image watermarks, respectively. The [PdfDocument](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#pdfdocument) class provides document-related capabilities. Its API [addWatermark()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#addwatermark) is used to add watermarks.

**Development Process**

1. Write a PDF file to the app sandbox.
2. Use APIs of the pdfService module to load the PDF file in the specified sandbox path and add watermarks.

#### How to Develop

1. Call getRawFileContentSync() to obtain the PDF file content in the resource/rawfile directory, and call writeSync() to write the content to the sandbox.
  ```
  savePdfToSandbox(): string {
    const filePath = this.getPdfSandboxPath();
    try {
      fileIo.accessSync(filePath);
      const content: Uint8Array = this.getUIContext().getHostContext()?.resourceManager.getRawFileContentSync('watermark.pdf') as Uint8Array;
      const file = fileIo.openSync(filePath, fileIo.OpenMode.WRITE_ONLY | fileIo.OpenMode.CREATE | fileIo.OpenMode.TRUNC);
      fileIo.writeSync(file.fd, content.buffer);
      fileIo.closeSync(file.fd);
    } catch (e) {
      let err = e as BusinessError;
      hilog.error(0x0000, TAG, `savePdfToSandbox failed code=${err.code}, message=${err.message}`);
    }
    return filePath;
  }
  ```
2. Call loadDocument() in the PdfController controller to load the file through the sandbox path and display the file in the PdfView component.
  ```
  private controller: pdfViewManager.PdfController = new pdfViewManager.PdfController();
  // ...
  aboutToAppear(): void {
    const filePath = this.savePdfToSandbox();
    this.controller.loadDocument(filePath);
  }
  // ...
  build() {
    // ...
        PdfView({
          controller: this.controller,
          pageFit: pdfService.PageFit.FIT_WIDTH
        })
          // ...
  ```
3. Use TextWatermarkInfo to create a text watermark object and set its attributes such as the content, font, color, and position. To create an image watermark object, use ImageWatermarkInfo.
  ```
  getWatermarkInfo() {
    const watermarkInfo: pdfService.TextWatermarkInfo = new pdfService.TextWatermarkInfo();
    watermarkInfo.watermarkType = pdfService.WatermarkType.WATERMARK_TEXT;
    watermarkInfo.content = 'This is Watermark';
    watermarkInfo.textSize = 32;
    watermarkInfo.textColor = 200;
    watermarkInfo.rotation = 45;
    watermarkInfo.opacity = 0.3;
    return watermarkInfo;
  }
  ```
4. Use the PdfDocument class to create a document object. Then call loadDocument() of the document object to load the document, addWatermark() to add the watermark, and saveDocument() to save the watermarked document to the sandbox.
  ```
  addWatermark() {
    const filePath = this.getPdfSandboxPath();
    let pdfDocument: pdfService.PdfDocument = new pdfService.PdfDocument();
    pdfDocument.loadDocument(filePath);
    pdfDocument.addWatermark(this.getWatermarkInfo(), 0, pdfDocument.getPageCount(), true, true);
    const watermarkFilePath = this.getAddedWatermarkPdfSandboxPath();
    pdfDocument.saveDocument(watermarkFilePath);
    this.showInPdfView(watermarkFilePath);
  }
  ```
5. Load the watermarked document in the sandbox to the PDF previewer.
  ```
  async showInPdfView(filePath: string) {
    this.hasWatermark = true;
    // release before reload avoid crash.
    this.controller.releaseDocument();
    await this.controller.loadDocument(filePath);
    this.controller.setPageFit(pdfService.PageFit.FIT_WIDTH);
  }
  ```

#### Sample Code

- Adding Watermarks
