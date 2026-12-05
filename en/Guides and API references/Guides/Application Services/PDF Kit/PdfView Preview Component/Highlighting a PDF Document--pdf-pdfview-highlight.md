---
title: "Highlighting a PDF Document"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/pdf-pdfview-highlight
fileName: pdf-pdfview-highlight
lang: en
section: "Guides and API references > Guides > Application Services > PDF Kit > PdfView Preview Component"
updated: "2026-12-02 11:49:13"
---
# Highlighting a PDF Document

When previewing a PDF document, you can highlight the rectangular area or text on the page and customize the highlight color.

You can use [setHighlightText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfviewmanage#sethighlighttext) to highlight multiple different text blocks at the same time.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/A2M7p8dLSQGnyeItyOAOXA/en-us_image_0000002800270514.png?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=008C9D90B5699FA69912B42563993A9D0C8668FD600B0330DD29FBBFE03A5077)

#### API Description

| API Name | Description |
| --- | --- |
| [setHighlightText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfviewmanage#sethighlighttext)(pageIndex: number, textArray: string[], color: number): void | Highlights the specified text. |

The [setHighlightText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfviewmanage#sethighlighttext) and [searchKey](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfviewmanage#searchkey) functions are mutually exclusive.

#### Sample Code

1. Loads a PDF document.
2. Call the PdfView preview component to render the display.
3. Call the **setHighlightText** method via the **setHighlightText** button, to set one or more text blocks to be highlighted.

```
import { pdfService, PdfView, pdfViewManager } from '@kit.PDFKit';
// ...

@Entry
@Component
struct HighlightPage {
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

  build() {
    // ...
      Column() {
        Row() {
          // Set the highlight style of the text.
          Button('setHighlightText').onClick(async () => {
            if (this.loadResult === pdfService.ParseResult.PARSE_SUCCESS) {
              this.controller.setHighlightText(0, ['PDF'], 0xAAF9CC00);
            }
          })
        }
        // Load the PdfView component for preview.
        PdfView({
          controller: this.controller,
          pageFit: pdfService.PageFit.FIT_WIDTH,
          showScroll: true
        })
          .id('pdfview_app_view')
          .layoutWeight(1);
      }
      // ...
    .width('100%').height('100%')
  }
}
```
