---
title: "PdfView (PDF Preview Component)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfview-component
fileName: pdf-arkts-pdfview-component
lang: en
section: "Guides and API references > API references > Application Services > PDF Kit > ArkTS Components"
updated: "2026-12-02 11:54:54"
---
# PdfView (PDF Preview Component)

This module provides the **PdfView** component for HarmonyOS apps to preview PDF files.

**Since:** 5.0.0(12)

#### Modules to Import

```
import { pdfService, pdfViewManager, PdfView } from '@kit.PDFKit';
```

#### PdfView

Displays the UI components for previewing PDF documents.

**Model restriction:** This API can be used only in the stage model.

**Decorator:** @Component

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Parameter | Type | Description |
| --- | --- | --- |
| controller | pdfViewManager.[PdfController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfviewmanage#pdfcontroller) | **PdfView** component controller. |
| pageLayout | pdfService.[PageLayout](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#pagelayout) | Page layout display mode. The default value is **LAYOUT_SINGLE**. |
| isContinuous | boolean | Indicates whether the preview is continuous (**true**) or not (**false**). The default value is **false**. |
| showScroll | boolean | Indicates whether to display the scrollbar (**true**) or not (**false**). The default value is **false**. |
| pageFit | pdfService.[PageFit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#pagefit) | Page fit mode. The default value is **FIT_NONE**. |

#### build

build(): void

Lifecycle method used to build a [PdfView](#pdfview) object.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Example:**

```
import { pdfService, pdfViewManager, PdfView } from '@kit.PDFKit'
import { fileIo } from '@kit.CoreFileKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

@Entry
@Component
struct Index {
  private controller: pdfViewManager.PdfController = new pdfViewManager.PdfController();

  aboutToAppear(): void {
    let context = this.getUIContext().getHostContext() as Context;
    let dir: string = context.filesDir
    // Ensure that the input.pdf document exists in the src/main/resources/rawfile project directory.
    let filePath: string = dir + '/input.pdf';
    let res = fileIo.accessSync(filePath);
    if (!res) {
      let content: Uint8Array = context.resourceManager.getRawFileContentSync('rawfile/input.pdf');
      let fdSand =
        fileIo.openSync(filePath, fileIo.OpenMode.WRITE_ONLY | fileIo.OpenMode.CREATE | fileIo.OpenMode.TRUNC);
      fileIo.writeSync(fdSand.fd, content.buffer);
      fileIo.closeSync(fdSand.fd);
    }
    (async () => {
      // This listening method can be called only once before the document is loaded.
      this.controller.registerPageCountChangedListener((pageCount: number) => {
        hilog.info(0x0000, 'registerPageCountChanged-', pageCount.toString());
      });
      let loadResult1: pdfService.ParseResult = await this.controller.loadDocument(filePath);
      // Note: The document is just loaded. Do not set the preview mode of the PDF document immediately.
    })()
  }

  build() {
    Row() {
      PdfView({
        controller: this.controller,
        pageFit: pdfService.PageFit.FIT_WIDTH,
        showScroll: true
      })
        .id('pdfview_app_view')
        .layoutWeight(1);
    }
    .width('100%')
    .height('100%')
  }
}
```
