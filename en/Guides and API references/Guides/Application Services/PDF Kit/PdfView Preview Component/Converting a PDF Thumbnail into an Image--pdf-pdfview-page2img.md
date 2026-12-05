---
title: "Converting a PDF Thumbnail into an Image"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/pdf-pdfview-page2img
fileName: pdf-pdfview-page2img
lang: en
section: "Guides and API references > Guides > Application Services > PDF Kit > PdfView Preview Component"
updated: "2026-12-02 11:49:18"
---
# Converting a PDF Thumbnail into an Image

#### Use Cases

Call the [getPagePixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfviewmanage#getpagepixelmap) method to convert the specified PDF thumbnail into an image.

#### API Description

| API Name | Description |
| --- | --- |
| [getPagePixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfviewmanage#getpagepixelmap)(pageIndex: number, isSync?: boolean): Promise<image.PixelMap> | Obtains the thumbnail of the corresponding PDF page. This API returns the result asynchronously through a promise. |

#### Sample Code

1. Call the **loadDocument** method to load a PDF document.
2. Call the **getPagePixelMap** method to obtain the **image.PixelMap** object.
3. Convert **image.PixelMap** into a binary image file and save it.

```
import { pdfService, pdfViewManager } from '@kit.PDFKit';
import { image } from '@kit.ImageKit';
import { fileIo } from '@kit.CoreFileKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
// ...
@Entry
@Component
struct PdfViewPageImage {
  private controller: pdfViewManager.PdfController = new pdfViewManager.PdfController();
  private context = this.getUIContext().getHostContext() as Context;
  private loadResult: pdfService.ParseResult = pdfService.ParseResult.PARSE_ERROR_FORMAT;

  aboutToAppear(): void {
    // Ensure that the input.pdf document exists in the src/main/resources/resfile project directory.
    let filePath = this.context.resourceDir + '/input.pdf';
    (async () => {
      this.loadResult = await this.controller.loadDocument(filePath);
    })()
  }

  // Convert pixelMap to the image format.
  pixelMap2Buffer(pixelMap: image.PixelMap): Promise<ArrayBuffer> {
    return new Promise((resolve, reject) => {
      /**
       Set packing parameters.
       format: image packaging format
       quality: quality of the output image during JPEG encoding
       */
      let packOpts: image.PackingOption = { format: 'image/jpeg', quality: 98 }
      // Create an ImagePacker instance.
      const imagePackerApi = image.createImagePacker()
      imagePackerApi.packToData(pixelMap, packOpts).then((buffer: ArrayBuffer) => {
        resolve(buffer)
      }).catch((err: BusinessError) => {
        reject()
      })
    })
  }

  build() {
    Stack({ alignContent: Alignment.TopStart }) {
      Column() {
       // ...
        // Convert it into an image and save it to the app sandbox.
        Button('getPagePixelMap')
          .position({ x: 10, y: 60 })
          .onClick(async () => {
            if (this.loadResult === pdfService.ParseResult.PARSE_SUCCESS) {
              let pixmap: image.PixelMap = await this.controller.getPagePixelMap(0, true);
              if (!pixmap) {
                return
              }
              const imgBuffer = await this.pixelMap2Buffer(pixmap)
              try {
                const file =
                    fileIo.openSync(this.context.filesDir + `/${Date.now()}.png`, fileIo.OpenMode.READ_WRITE | fileIo.OpenMode.CREATE);
                await fileIo.write(file.fd, imgBuffer);
                // Close the file.
                await fileIo.close(file.fd)
              } catch (e) {
                let error: BusinessError = e as BusinessError;
                hilog.error(0x0000, 'getPagePixelMap-', `Code: ${error.code}, message: ${error.message} `);
              }
            }
          })
      }
    }
    .width('100%').height('100%')
  }
}
```
