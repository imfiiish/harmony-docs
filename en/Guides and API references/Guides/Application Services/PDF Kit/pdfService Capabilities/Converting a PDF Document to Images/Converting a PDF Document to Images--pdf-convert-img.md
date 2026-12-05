---
title: "Converting a PDF Document to Images"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/pdf-convert-img
fileName: pdf-convert-img
lang: en
section: "Guides and API references > Guides > Application Services > PDF Kit > pdfService Capabilities > Converting a PDF Document to Images"
updated: "2026-12-02 11:49:32"
---
# Converting a PDF Document to Images

#### Use Cases

Converts an entire PDF document into images. Each page is converted into an image, and all images are stored in the same folder.

For details about the supported image formats, see [ImageFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#imageformat).

#### API Description

| API Name | Description |
| --- | --- |
| [convertToImage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#converttoimage)(path: string, format: ImageFormat, onProgress?: (progress: number) => number): boolean | Converts a PDF document to images. |

#### Sample Code

1. Call the **loadDocument** method to load a PDF document.
2. Set the folder where the output images are to be stored. Call the **convertToImage** method to convert all pages of the PDF document to images.

```
import { fileIo } from '@kit.CoreFileKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { pdfService } from '@kit.PDFKit';
// ...
@Entry
@Component
struct ConvertImagePage {
  private pdfDocument: pdfService.PdfDocument = new pdfService.PdfDocument();
  private context = this.getUIContext().getHostContext() as Context;
  private loadResult: pdfService.ParseResult = pdfService.ParseResult.PARSE_ERROR_FORMAT;

  aboutToAppear(): void {
    // Ensure that the input.pdf document exists in the src/main/resources/resfile project directory.
    let filePath = this.context.resourceDir + '/input.pdf';
    this.loadResult = this.pdfDocument.loadDocument(filePath);
  }

  build() {
    Column() {
    // ...
        // Obtain it as an image and save it to the app sandbox.
        Button('convertToImage').onClick(async () => {
          if (this.loadResult === pdfService.ParseResult.PARSE_SUCCESS) {
            let outputPath = this.getUIContext().getHostContext()?.filesDir + '/output/';
            fileIo.mkdir(outputPath);
            // Convert all pages into PNG images and save them to the output folder. Ensure that the output folder exists.
            let res = this.pdfDocument.convertToImage(outputPath, pdfService.ImageFormat.PNG);
            hilog.info(0x0000, 'ConvertImagePage', 'convertToImage %{public}s!', res ? 'success' : 'fail');
          }
        })
        // ...
    }
  }
}
```
