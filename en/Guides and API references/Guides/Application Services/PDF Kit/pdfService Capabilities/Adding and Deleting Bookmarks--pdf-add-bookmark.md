---
title: "Adding and Deleting Bookmarks"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/pdf-add-bookmark
fileName: pdf-add-bookmark
lang: en
section: "Guides and API references > Guides > Application Services > PDF Kit > pdfService Capabilities"
updated: "2026-12-02 11:49:16"
---
# Adding and Deleting Bookmarks

PDF Kit allows you to add and delete bookmarks for PDF documents.

When adding a bookmark, you can set the title, color, whether the bookmark is in bold or italic, and redirection information.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/FtgjrPJMRW-dPDgXKxPa6g/en-us_image_0000002828550469.png?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=EB66C9FCECC320BC43F2C036FDAB0BE7825AF18A916EBD92AC700A7C84293B54)

#### API Description

| API Name | Description |
| --- | --- |
| [createBookmark](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#createbookmark)(): Bookmark | Creates a bookmark for a PDF document. |
| [getRootBookmark](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#getrootbookmark)(): Bookmark | Obtains the first root bookmark of a PDF document. |
| [insertBookmark](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#insertbookmark)(bookmark: Bookmark, parent: Bookmark, position: number): boolean | Inserts a bookmark to a PDF document. |
| [setBookmarkInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#setbookmarkinfo)(info: BookmarkInfo): void | Sets bookmark information. |
| [removeBookmark](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#removebookmark)(bookmark: Bookmark): boolean | Removes a bookmark from a PDF document. |
| [setDestInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#setdestinfo)(info: DestInfo): void | Sets the bookmark redirection information. |
| [getBookmarkInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#getbookmarkinfo)(): BookmarkInfo | Obtains bookmark information. |

#### Sample Code

**Adding a bookmark**:

1. Call the **loadDocument** method to load a PDF document.
2. Call the **createBookmark** method to create a bookmark.
3. Call the **setDestInfo** method to set the bookmark redirection information.
4. Call the **getBookmarkInfo** method to obtain bookmark information.
5. Call the **setBookmarkInfo** method to set the bookmark content and style.
6. Set the sandbox path for saving the document and save the settings.

**Deleting a bookmark**:

1. Call the **loadDocument** method to load a PDF document.
2. Call the **getRootBookmark** method to obtain the first root bookmark of the document.
3. Call the **removeBookmark** method to delete a bookmark.
4. Set the sandbox path for saving the document and save the settings.

```
import { pdfService } from '@kit.PDFKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
// ...

@Entry
@Component
struct BookmarkPage {
  private pdfDocument: pdfService.PdfDocument = new pdfService.PdfDocument();
  private context = this.getUIContext().getHostContext() as Context;

  build() {
    Column() {
    // ...
        Button('addBookmark').onClick(async () => {
          // Ensure that the input.pdf document exists in the src/main/resources/resfile project directory.
          let filePath = this.context.resourceDir + '/input.pdf';
          this.pdfDocument.loadDocument(filePath);
          // Create a bookmark.
          let mark1: pdfService.Bookmark = this.pdfDocument.createBookmark();
          let mark2: pdfService.Bookmark = this.pdfDocument.createBookmark();
          // Set the redirection information of the bookmark.
          let destInfo: pdfService.DestInfo = mark1.getDestInfo();
          destInfo.fitMode = pdfService.FitMode.FIT_MODE_XYZ;
          destInfo.pageIndex = 1;
          destInfo.left = 20;
          destInfo.top = 30;
          destInfo.zoom = 1.5;
          mark1.setDestInfo(destInfo);
          // Set the content and style of the bookmark.
          let bookInfo: pdfService.BookmarkInfo = mark1.getBookmarkInfo();
          bookInfo.title = 'Bookmark for going to the first page';
          bookInfo.titleColor = 12;
          bookInfo.isBold = true;
          bookInfo.isItalic = true;
          mark1.setBookmarkInfo(bookInfo);
          // Insert the created bookmark to the PDF page.
          this.pdfDocument.insertBookmark(mark1, null, 1);
          this.pdfDocument.insertBookmark(mark2, mark1, 1);
          // Set the sandbox path for saving the document and save the settings.
          let outPdfPath = this.context.filesDir + '/testAddBookmark.pdf';
          let result = this.pdfDocument.saveDocument(outPdfPath);
          hilog.info(0x0000, 'BookmarkPage', 'saveAddBookmark %{public}s!', result ? 'success' : 'fail');
        })
        // Delete a bookmark.
        Button('removeBookmark').onClick(async () => {
          // Ensure that the testAddBookmark.pdf document exists in the sandbox directory.
          this.pdfDocument.loadDocument(this.context.filesDir + '/testAddBookmark.pdf');
          let bookmarks: pdfService.Bookmark = this.pdfDocument.getRootBookmark();
          if (bookmarks.isRootBookmark()) {
            let hasRemoveBookmark: boolean = this.pdfDocument.removeBookmark(bookmarks);
            hilog.info(0x0000, 'BookmarkPage', 'removeBookmark %{public}s!', hasRemoveBookmark ? 'success' : 'fail');
            let outPdfPath = this.context.filesDir + '/testRemoveBookmark.pdf';
            let result = this.pdfDocument.saveDocument(outPdfPath);
            hilog.info(0x0000, 'BookmarkPage', 'saveRemoveBookmark %{public}s!', result ? 'success' : 'fail');
          }
        })
        // ...
    }
  }
}
```
