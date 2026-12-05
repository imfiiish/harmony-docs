---
title: "pdfService (PDF Services)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice
fileName: pdf-arkts-pdfservice
lang: en
section: "Guides and API references > API references > Application Services > PDF Kit > ArkTS APIs"
updated: "2026-12-02 11:54:54"
---
# pdfService (PDF Services)

This module provides apps with convenient PDF capabilities such as managing the header, footer, watermark, and background of PDF pages, multiple annotation styles of documents, and bookmarks in a unified manner.

**NOTE**

1. The unit of attributes related to dimensions and coordinates is point. One inch equals 72 points.
2. After editing a PDF document, you need to call the saveDocument API to save the PDF document for the edits to take effect.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

#### Modules to Import

```
import { pdfService } from '@kit.PDFKit';
```

#### PdfDocument

PDF document class.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

#### constructor

constructor()

Constructor.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

```
import { pdfService } from '@kit.PDFKit';

let pdfDocument = new pdfService.PdfDocument();
```

#### loadDocument

loadDocument(path: string, password?: string, onProgress?: (progress: number) => number): ParseResult

Loads the document with the specified document path. Repeated **loadDocument** calls are not supported. Before any subsequent call, you must use **releaseDocument** to release the loaded document. This ensures that resources are properly released and prevents potential conflicts or exceptions.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Document path. |
| password | string | No | Document encryption password. The default value is an empty string. |
| onProgress | (progress: number) => number | No | Callback for progress. After this parameter is passed, the document loading progress is returned. If this parameter is not passed, no document loading progress will be returned. |

**Returns:**

| Type | Description |
| --- | --- |
| [ParseResult](#parseresult) | ParseResult enum. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

// Upload the test file to the app sandbox path.
let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument: pdfService.PdfDocument = new pdfService.PdfDocument();
// Load the temporary file.
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
```

#### releaseDocument

releaseDocument(): void

Releases a PDF document.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let pdfDocument = new pdfService.PdfDocument();
// Upload the test file to the app sandbox path.
let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
// Load the temporary file.
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  pdfDocument.releaseDocument();
}
```

#### saveDocument

saveDocument(path: string, onProgress?: (progress: number) => number): boolean

Saves a document.

The document cannot be read and written at the same time. If you want to replace the source document, create a temporary document as a transition. For details, see the following sample code.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Sandbox path of the document. |
| onProgress | (progress: number) => number | No | Callback for progress. After this parameter is passed, the document saving progress is returned. If this parameter is not passed, no document saving progress will be returned. |

**Returns:**

| Type | Description |
| --- | --- |
| boolean | If the document is saved successfully, **true** is returned. Otherwise, **false** is returned. |

**Example:**

```
import { fileIo } from '@kit.CoreFileKit';
import { pdfService } from '@kit.PDFKit';
import { Font } from '@kit.ArkUI';

// Upload the test file to the app sandbox path.
let context = this.getUIContext().getHostContext() as Context;
let dir = context.filesDir;
let tempDir = context.tempDir;
// Make sure that your app has the permission to read and write the source document in the path.
let filePath = dir + `/input.pdf`;
let tempFilePath = tempDir + `/temp${Math.random()}.pdf`;
fileIo.copyFileSync(filePath, tempFilePath);
let pdfDocument: pdfService.PdfDocument = new pdfService.PdfDocument();
// Load the temporary file.
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
// Add watermarks to the document.
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let wminfo: pdfService.TextWatermarkInfo = new pdfService.TextWatermarkInfo();
  wminfo.watermarkType = pdfService.WatermarkType.WATERMARK_TEXT;
  wminfo.content = "This is Watermark";
  wminfo.textSize = 30;
  wminfo.textColor = 200;
  wminfo.fontInfo = new pdfService.FontInfo();
  let font: Font = new Font()
  wminfo.fontInfo.fontPath = font.getFontByName("HarmonyOS Sans").path;
  wminfo.opacity = 0.5;
  wminfo.isOnTop = true;
  wminfo.rotation = 45;
  wminfo.scale = 1.5;
  wminfo.verticalAlignment = pdfService.WatermarkAlignment.WATERMARK_ALIGNMENT_TOP;
  wminfo.horizontalAlignment = pdfService.WatermarkAlignment.WATERMARK_ALIGNMENT_LEFT;
  wminfo.horizontalSpace = 1.0;
  wminfo.verticalSpace = 1.0;
  pdfDocument.addWatermark(wminfo, 0, 1, true, true);
  // Save the document by replacing the source document.
  let result = pdfDocument.saveDocument(filePath);
}
```

#### createDocument

createDocument(width: number, height: number): boolean

Creates a blank document.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| width | number | Yes | Document width, in points (one inch equals 72 points). The value must be greater than **0**. |
| height | number | Yes | Document height, in points (one inch equals 72 points). The value must be greater than **0**. |

**Returns:**

| Type | Description |
| --- | --- |
| boolean | If the document is successfully created, **true** is returned. Otherwise, **false** is returned. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let pdfDocument = new pdfService.PdfDocument();
pdfDocument.createDocument(600, 900);
```

#### isEncrypted

isEncrypted(path: string): boolean

Indicates whether the document is encrypted.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | File path. |

**Returns:**

| Type | Description |
| --- | --- |
| boolean | Indicates whether the document is encrypted (**true**) or not (**false**). |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

// Upload the test file to the app sandbox path.
let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let isEncrypted = pdfDocument.isEncrypted(tempFilePath);
}
```

#### removeSecurity

removeSecurity(): boolean

Removes document security lock.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| boolean | If the document security lock is successfully removed, **true** is returned. Otherwise, **false** is returned. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

// Upload the test file to the app sandbox path.
let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let result = pdfDocument.removeSecurity();
}
```

#### getPageCount

getPageCount(): number

Obtains the page count of a document.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| number | Page count of a document. The value must be greater than **0**. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

// Upload the test file to the app sandbox path.
let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let pageCount = pdfDocument.getPageCount();
}
```

#### getPage

getPage(index: number): PdfPage

Obtains an object of the specified page.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| index | number | Yes | Index of the page object to be obtained. The value must be greater than or equal to **0** and less than the total page count. The value **0** indicates the start page. |

**Returns:**

| Type | Description |
| --- | --- |
| [PdfPage](#pdfpage) | Object of the specified page. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

// Upload the test file to the app sandbox path.
let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
// Load the temporary file.
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let pdfPage = pdfDocument.getPage(0);
}
```

#### insertBlankPage

insertBlankPage(index: number, width: number, height: number): PdfPage

Inserts a blank PDF page to a specified position. The PDF page in the original position is moved backward.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| **Parameter** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| index | number | Yes | Index of the page where a PDF page is to be inserted. The value must be greater than or equal to **0** and less than the total page count. The value **0** indicates the start page. |
| width | number | Yes | Width of the PDF page to be inserted, in points (one inch equals 72 points). The value must be greater than **0**. |
| height | number | Yes | Height of the PDF page to be inserted, in points (one inch equals 72 points). The value must be greater than **0**. |

**Returns:**

| Type | Description |
| --- | --- |
| [PdfPage](#pdfpage) | Inserted PDF page. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

// Upload the test file to the app sandbox path.
let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
// Load the temporary file.
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let pdfPage = pdfDocument.insertBlankPage(1, 600, 900);
}
```

#### insertPageFromDocument

insertPageFromDocument(document: PdfDocument, fromIndex: number, pageCount: number, index: number): PdfPage

Inserts a page of another document to the current document. Annotations on the page cannot be inserted to the current document.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| **Parameter** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| document | [PdfDocument](#pdfdocument) | Yes | **PdfDocument** object. |
| fromIndex | number | Yes | Index of the start page to be inserted from another document. The value must be greater than **0**. The value **0** indicates the start page. |
| pageCount | number | Yes | Number of pages to be inserted. The value must be greater than **0** and cannot exceed the total page count. A maximum of 1,000 pages can be inserted, starting from the page specified by **fromIndex**. If the number of pages exceeds 1,000, the excess pages will not be inserted and no error will be reported. |
| index | number | Yes | Index of the start page to be inserted to the current document. The value must be greater than or equal to **0** and less than the total page count. The value **0** indicates the start page. |

**Returns:**

| Type | Description |
| --- | --- |
| [PdfPage](#pdfpage) | Last page of the inserted PDF pages. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

// Upload the test file to the app sandbox path.
let tempFilePath1 = '/data/storage/el2/base/temp/test1.pdf';
let document: pdfService.PdfDocument = new pdfService.PdfDocument();
let loadResult1 = document.loadDocument(tempFilePath1, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult1) {
  // Upload the test file to the app sandbox path.
  let tempFilePath2 = '/data/storage/el2/base/temp/test2.pdf';
  let pdfDocument2 = new pdfService.PdfDocument();
  // Load the temporary file.
  let loadResult2 = pdfDocument2.loadDocument(tempFilePath2, '');
  if(pdfService.ParseResult.PARSE_SUCCESS === loadResult2) {
    let page = pdfDocument2.insertPageFromDocument(document, 1, 2, 3);
  }
}
```

#### deletePage

deletePage(index: number, count: number): void

Deletes a PDF page at a specified position.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| **Parameter** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| index | number | Yes | Index of the start page to be deleted from the current document. The value must be greater than or equal to **0** and less than the total page count. The value **0** indicates the start page. |
| count | number | Yes | Count of PDF pages to be deleted. The value must be greater than **0** and less than or equal to the total page count. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

// Upload the test file to the app sandbox path.
let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
// Load the temporary file.
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  pdfDocument.deletePage(1, 2);
}
```

#### movePage

movePage(index: number, dest: number): boolean

Inserts the page specified by **index** to the position specified by **dest**. The original page specified by **dest** is moved backward.

For example, the original page sequence is 0, 1, 2, 3, 4.

**movePage(2, 3)**: Page[2] is moved to the position of Page[3], and the original Page[3] is moved backward. The sequence remains unchanged: 0, 1, 2, 3, 4.

**movePage(2, 4)**: Page[2] is moved to the position of Page[4], and the original Page[4] is moved backward. The sequence changes to 0, 1, 3, 2, 4.

**movePage(3, 2)**: Page[3] is moved to the position of Page[2], and the original Page[2] is moved backward. The sequence changes to 0, 1, 3, 2, 4.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| **Parameter** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| index | number | Yes | Index of the page to be moved. The value must be greater than or equal to **0** and less than the total page count. The value **0** indicates the start page. |
| dest | number | Yes | Index of the destination page. The value must be greater than or equal to **0** and less than or equal to the total page count. The value **0** indicates the start page. |

**Returns:**

| Type | Description |
| --- | --- |
| boolean | If the specified page is successfully moved to the index position, **true** is returned. Otherwise, **false** is returned. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

// Upload the test file to the app sandbox path.
let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
// Load the temporary file.
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  pdfDocument.movePage(2, 4);
}
```

#### getFontWeight

getFontWeight(): number

Obtains font weight.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| number | Font weight, in points (one inch equals 72 points). The value must be greater than **0**. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

// Upload the test file to the app sandbox path.
let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
// Load the temporary file.
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let weight = pdfDocument.getFontWeight();
}
```

#### setFontWeight

setFontWeight(weight: number): void

Sets font weight.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| **Parameter** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| weight | number | Yes | Font weight, in points (one inch equals 72 points). The value must be greater than **0**. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

// Upload the test file to the app sandbox path.
let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
// Load the temporary file.
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let weight = pdfDocument.setFontWeight(10);
}
```

#### getMetadata

getMetadata(): Metadata

Obtains PDF metadata, including the author, creator, and date of creation.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| [Metadata](#metadata) | PDF metadata. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

// Upload the test file to the app sandbox path.
let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
// Load the temporary file.
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  pdfDocument.getMetadata();
}
```

#### convertToImage

convertToImage(path: string, format: ImageFormat, onProgress?: (progress: number) => number): boolean

Converts a PDF document to images.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| **Parameter** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| path | string | Yes | File path. |
| format | [ImageFormat](#imageformat) | Yes | Image format. |
| onProgress | (progress: number) => number | No | Image conversion progress. After this parameter is passed, the image conversion progress is returned. If this parameter is not passed, no image conversion progress will be returned. |

**Returns:**

| Type | Description |
| --- | --- |
| boolean | If the document is successfully converted to images, **true** is returned. Otherwise, **false** is returned. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';
import { fileIo } from '@kit.CoreFileKit';

// Upload the test file to the app sandbox path.
let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
// Load the temporary file.
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let context = this.getUIContext().getHostContext() as Context;
  let dir = context.filesDir + '/output/';
  await fileIo.mkdir(dir);
  let result = pdfDocument.convertToImage(dir, pdfService.ImageFormat.PNG);
}
```

#### getRootBookmark

getRootBookmark(): Bookmark

Obtains the first root bookmark of a PDF document.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| [Bookmark](#bookmark) | First root bookmark. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

// Upload the test file to the app sandbox path.
let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
// Load the temporary file.
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let rootBookmark = pdfDocument.getRootBookmark();
}
```

#### getRootBookmarks

getRootBookmarks(): Array<Bookmark>

Obtains the root bookmark of a PDF document.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| Array<[Bookmark](#bookmark)> | Root bookmark. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

// Upload the test file to the app sandbox path.
let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
// Load the temporary file.
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let rootBookmark = pdfDocument.getRootBookmarks();
}
```

#### createBookmark

createBookmark(): Bookmark

Creates a bookmark for a PDF document.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| [Bookmark](#bookmark) | If the bookmark is successfully created, the bookmark information is returned. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

// Upload the test file to the app sandbox path.
let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
// Load the temporary file.
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let rootBookmark: pdfService.Bookmark = pdfDocument.createBookmark();
}
```

#### removeBookmark

removeBookmark(bookmark: Bookmark): boolean

Removes a bookmark from a PDF document.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| **Parameter** | Type | Mandatory | Description |
| --- | --- | --- | --- |
| bookmark | [Bookmark](#bookmark) | Yes | Bookmark to be removed. |

**Returns:**

| Type | Description |
| --- | --- |
| boolean | If the bookmark is successfully removed, **true** is returned. Otherwise, **false** is returned. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

// Upload the test file to the app sandbox path.
let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
// Load the temporary file.
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let bookmarks: Array<pdfService.Bookmark> = pdfDocument.getRootBookmarks();
  if (bookmarks.length && bookmarks[0].isRootBookmark()) {
    let isRemoved: boolean = pdfDocument.removeBookmark(bookmarks[0]);
  }
}
```

#### insertBookmark

insertBookmark(bookmark: Bookmark, parent: Bookmark, position: number): boolean

Inserts a bookmark to a PDF document.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| **Parameter** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| bookmark | [Bookmark](#bookmark) | Yes | Bookmark information. |
| parent | [Bookmark](#bookmark) | Yes | Parent bookmark information. The value can be **null**. |
| position | number | Yes | Position of a child bookmark. The system searches starting from page 1 to find the child bookmark's position. If the position is found, the bookmark is inserted after the child bookmark; if it is not found, the bookmark is inserted to page 1. |

**Returns:**

| Type | Description |
| --- | --- |
| boolean | If the bookmark is successfully inserted, **true** is returned. Otherwise, **false** is returned. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

// Upload the test file to the app sandbox path.
let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
// Load the temporary file.
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let parentBookmark: pdfService.Bookmark = pdfDocument.createBookmark();
  let bookmark: pdfService.Bookmark = pdfDocument.createBookmark();
  pdfDocument.insertBookmark(bookmark, null, 1);
  pdfDocument.insertBookmark(bookmark, parentBookmark, 1);
  let bool1: boolean = parentBookmark.isRootBookmark();
  let bool2: boolean = bookmark.isRootBookmark();
}
```

#### addHeaderFooter

addHeaderFooter(info: HeaderFooterInfo, startIndex: number, endIndex: number, oddPages: boolean, evenPages: boolean): void

Inserts a header and a footer to a PDF document. This method is time-consuming as it involves iterating through each page to add headers and footers. For documents with many pages, it is recommended that you process them in a thread.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| **Parameter** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| info | [HeaderFooterInfo](#headerfooterinfo) | Yes | Header and footer information. |
| startIndex | number | Yes | Start page. The value must be greater than or equal to **0**. The value **0** indicates the start page. |
| endIndex | number | Yes | End page. The value must be less than the total page count. |
| oddPages | boolean | Yes | Indicates whether to add headers and footers to odd pages (**true**) or not (**false**). |
| evenPages | boolean | Yes | Indicates whether to add headers and footers to even pages (**true**) or not (**false**). |

**Example:**

```
import { pdfService } from '@kit.PDFKit';
import { Font } from '@kit.ArkUI';

let filePath = String.raw`/data/storage/el2/base/haps/View/files/input.pdf`;
let document: pdfService.PdfDocument = new pdfService.PdfDocument();
let loadResult = document.loadDocument(filePath);
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let hfInfo: pdfService.HeaderFooterInfo = new pdfService.HeaderFooterInfo();
  hfInfo.fontInfo = new pdfService.FontInfo();
  let font: Font = new Font()
  hfInfo.fontInfo.fontPath = font.getFontByName("HarmonyOS Sans")?.path; // Ensure that the font exists.
  hfInfo.fontInfo.fontName = '';
  hfInfo.textSize = 10;
  hfInfo.charset = pdfService.CharsetType.PDF_FONT_DEFAULT_CHARSET;
  hfInfo.underline = false;
  hfInfo.textColor = 0x00000000;
  hfInfo.leftMargin = 1.0;
  hfInfo.topMargin = 40.0;
  hfInfo.rightMargin = 1.0;
  hfInfo.bottomMargin = 40.0;
  hfInfo.headerLeftText = "left H <<dd.mm.yyyy>><<1/n>>";
  hfInfo.headerCenterText = "center H <<m/d/yyyy>><<1>>";
  hfInfo.headerRightText = "right H <<m/d>><<1/n>>";
  hfInfo.footerLeftText = "left F <<m/d>><<1>>";
  hfInfo.footerCenterText = "center F <<m/d>><<1>>";
  hfInfo.footerRightText = "right F <<dd.mm.yyyy>><<1>>";
  document.addHeaderFooter(hfInfo, 1, 5, true, true);
}
```

#### getHeaderFooter

getHeaderFooter(): HeaderFooterInfo

Obtains a header and a footer of a PDF document. If a PDF document does not have the header and footer, the default value of the **HeaderFooterInfo** attribute is obtained.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| [HeaderFooterInfo](#headerfooterinfo) | Obtained header and footer information. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let filePath = String.raw`/data/storage/el2/base/haps/View/files/input.pdf`;
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(filePath);
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let headerFooterInfo = pdfDocument.getHeaderFooter();
}
```

#### hasHeaderFooter

hasHeaderFooter(): boolean

Indicates whether a PDF document has a header and a footer.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| boolean | If a PDF document has a header and a footer, **true** is returned. Otherwise, **false** is returned. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let filePath = String.raw`/data/storage/el2/base/haps/View/files/input.pdf`;
let pdfDocument: pdfService.PdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(filePath);
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let hasHeaderFooter: boolean = pdfDocument.hasHeaderFooter();
}
```

#### removeHeaderFooter

removeHeaderFooter(): boolean

Removes a header and a footer from a PDF document.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| boolean | If the header and footer are removed from a PDF document, **true** is returned. Otherwise, **false** is returned. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let filePath = String.raw`/data/storage/el2/base/haps/View/files/input.pdf`;
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(filePath);
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  if (pdfDocument.hasHeaderFooter()) {
    let delHeaderFooter: boolean = pdfDocument.removeHeaderFooter();
  }
}
```

#### addWatermark

addWatermark(info: WatermarkInfo, startIndex: number, endIndex: number, oddPages: boolean, evenPages: boolean): void

Adds a watermark to a PDF document. This method is time-consuming as it involves iterating through each page to add watermarks. For documents with many pages, it is recommended that you process them in a thread.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| **Parameter** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| info | [WatermarkInfo](#watermarkinfo) | Yes | Watermark information. |
| startIndex | number | Yes | Start page. The value must be greater than or equal to **0**. The value **0** indicates the start page. |
| endIndex | number | Yes | End page. The value must be less than the total page count. |
| oddPages | boolean | Yes | Indicates whether to add headers and footers to odd pages (**true**) or not (**false**). |
| evenPages | boolean | Yes | Indicates whether to add headers and footers to even pages (**true**) or not (**false**). |

**Example:**

- Adding a text watermark

```
import { pdfService } from '@kit.PDFKit';
import { Font } from '@kit.ArkUI';

let filePath = String.raw`/data/storage/el2/base/haps/View/files/input.pdf`;
let pdfDocument: pdfService.PdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(filePath);
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let wminfo: pdfService.TextWatermarkInfo = new pdfService.TextWatermarkInfo();
  wminfo.watermarkType = pdfService.WatermarkType.WATERMARK_TEXT;
  wminfo.content = "This is watermark";
  wminfo.textSize = 30;
  wminfo.textColor = 200;
  wminfo.fontInfo = new pdfService.FontInfo();
  let font: Font = new Font()
  wminfo.fontInfo.fontPath = font.getFontByName("HarmonyOS Sans").path;
  wminfo.opacity = 0.5;
  wminfo.isOnTop = true;
  wminfo.rotation = 45;
  wminfo.scale = 1.5;
  wminfo.verticalAlignment = pdfService.WatermarkAlignment.WATERMARK_ALIGNMENT_TOP;
  wminfo.horizontalAlignment = pdfService.WatermarkAlignment.WATERMARK_ALIGNMENT_LEFT;
  wminfo.horizontalSpace = 1.0;
  wminfo.verticalSpace = 1.0;
  pdfDocument.addWatermark(wminfo, 1, 18, true, true);
}
```

- Adding an image watermark

```
import { pdfService } from '@kit.PDFKit';

let filePath = String.raw`/data/storage/el2/base/haps/View/files/input.pdf`;
let pdfDocument: pdfService.PdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(filePath);
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let wminfo: pdfService.ImageWatermarkInfo = new pdfService.ImageWatermarkInfo();
  wminfo.watermarkType = pdfService.WatermarkType.WATERMARK_IMAGE;
  wminfo.imagePath = "/data/storage/el2/base/haps/View/files/img.jpg";
  wminfo.opacity = 0.5;
  wminfo.isOnTop = true;
  wminfo.rotation = 45;
  wminfo.scale = 1.5;
  wminfo.verticalAlignment = pdfService.WatermarkAlignment.WATERMARK_ALIGNMENT_TOP;
  wminfo.horizontalAlignment = pdfService.WatermarkAlignment.WATERMARK_ALIGNMENT_LEFT;
  wminfo.horizontalSpace = 1.0;
  wminfo.verticalSpace = 1.0;
  pdfDocument.addWatermark(wminfo, 1, 18, true, true);
}
```

#### getWatermark

getWatermark(): WatermarkInfo

Obtains the watermark of a PDF document. If a PDF document does not have a watermark, the default value of the **WatermarkInfo** attribute is obtained.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| [WatermarkInfo](#watermarkinfo) | Obtained PDF document watermark information. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let filePath = String.raw`/data/storage/el2/base/haps/View/files/input.pdf`;
let pdfDocument: pdfService.PdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(filePath);
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let watermarkInfo: pdfService.WatermarkInfo = pdfDocument.getWatermark();
}
```

#### hasWatermark

hasWatermark(): boolean

Checks whether a PDF document has a watermark.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| boolean | If a PDF document has a watermark, **true** is returned. Otherwise, **false** is returned. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let filePath = String.raw`/data/storage/el2/base/haps/View/files/input.pdf`;
let pdfDocument: pdfService.PdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(filePath);
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let hasWatermark: boolean = pdfDocument.hasWatermark();
}
```

#### removeWatermark

removeWatermark(): boolean

Removes a watermark from a PDF document.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| boolean | If the watermark is removed successfully, **true** is returned. Otherwise, **false** is returned. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let filePath = String.raw`/data/storage/el2/base/haps/View/files/input.pdf`;
let pdfDocument: pdfService.PdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(filePath);
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let hasWatermark: boolean = pdfDocument.hasWatermark();
  if (hasWatermark) {
    let hasRemoveWatermark = pdfDocument.removeWatermark();
  }
}
```

#### addBackground

addBackground(info: BackgroundInfo, startIndex: number, endIndex: number, oddPages: boolean, evenPages: boolean): void

Adds a background to a PDF document. This method is time-consuming as it involves iterating through each page to add backgrounds. For documents with many pages, it is recommended that you process them in a thread.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| **Parameter** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| info | [BackgroundInfo](#backgroundinfo) | Yes | Background information. |
| startIndex | number | Yes | Start page. The value must be greater than or equal to **0**. The value **0** indicates the start page. |
| endIndex | number | Yes | End page. The value must be less than the total page count. |
| oddPages | boolean | Yes | Indicates whether to add headers and footers to odd pages (**true**) or not (**false**). |
| evenPages | boolean | Yes | Indicates whether to add headers and footers to even pages (**true**) or not (**false**). |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let filePath = String.raw`/data/storage/el2/base/haps/View/files/output.pdf`;
let pdfDocument: pdfService.PdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(filePath);
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let bginfo: pdfService.BackgroundInfo = new pdfService.BackgroundInfo();
  bginfo.imagePath = "/data/storage/el2/base/haps/View/files/img.jpg";
  bginfo.backgroundColor = 50;
  bginfo.isOnTop = true;
  bginfo.rotation = 90;
  bginfo.scale = 0.5;
  bginfo.opacity = 0.3;
  bginfo.verticalAlignment = pdfService.BackgroundAlignment.BACKGROUND_ALIGNMENT_TOP;
  bginfo.horizontalAlignment = pdfService.BackgroundAlignment.BACKGROUND_ALIGNMENT_LEFT;
  bginfo.horizontalSpace = 1.0;
  bginfo.verticalSpace = 1.0;
  pdfDocument.addBackground(bginfo, 2, 18, true, true);
}
```

#### getBackground

getBackground(): BackgroundInfo

Obtains PDF document background information. If a PDF document does not have a background, the default value of the **BackgroundInfo** attribute is obtained.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| [BackgroundInfo](#backgroundinfo) | Obtains PDF document background information. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let filePath = String.raw`/data/storage/el2/base/haps/View/files/output.pdf`;
let pdfDocument: pdfService.PdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(filePath);
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  if (pdfDocument.hasBackground()) {
    let backgroundInfo: pdfService.BackgroundInfo = pdfDocument.getBackground();
  }
}
```

#### hasBackground

hasBackground(): boolean

Checks whether a PDF document has a background.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| boolean | If a PDF document has a background, **true** is returned. Otherwise, **false** is returned. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let filePath = String.raw`/data/storage/el2/base/haps/View/files/output.pdf`;
let pdfDocument: pdfService.PdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(filePath);
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let hasBackground: boolean = pdfDocument.hasBackground();
}
```

#### removeBackground

removeBackground(): boolean

Removes the background of a PDF document.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| boolean | If the background is successfully removed, **true** is returned. Otherwise, **false** is returned. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let filePath = String.raw`/data/storage/el2/base/haps/View/files/output.pdf`;
let pdfDocument: pdfService.PdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(filePath);
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  if (pdfDocument.hasBackground()) {
    let delBackground: boolean = pdfDocument.removeBackground();
  }
}
```

#### setPdfPassword

setPdfPassword(password: string): boolean

Encrypts a PDF file using the AES-256 encryption algorithm.

The encrypted file can be opened only in a PDF reading app that support AES-256. If you use an app that does not support AES-256 to open the file, the file may fail to be opened due to a compatibility issue, and a message indicating that the password is incorrect will be displayed. Try using the app that supports AES-256 to open the file.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.5(17)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| password | string | Yes | Password (only ASCII characters ranging from 0 to 127 are supported). |

**Returns:**

| Type | Description |
| --- | --- |
| boolean | Whether the password is added successfully. **true**: yes **false**: no |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let filePath = String.raw`/data/storage/el2/base/haps/View/files/output.pdf`;
let pdfDocument: pdfService.PdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(filePath);
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
   let setPassword: boolean = pdfDocument.setPdfPassword('123456');
 }
```

#### getPixelMapWithPages

getPixelMapWithPages(pageIndices: number[], matrices: PdfMatrix[], bitmapWidth: number, bitmapHeight: number, options?: PixelOptions): image.PixelMap

Obtains the PixelMap image after multiple pages are merged. A maximum of 16 PDF pages can be specified.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 26.0.0

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| pageIndices | number[] | Yes | Page index array. The value **0** indicates the start page. |
| matrices | [PdfMatrix](#pdfmatrix)[] | Yes | Coordinate transformation matrix array, which is used to scale, translate, and rotate page content during rendering. It corresponds to the **pageIndices** array. |
| bitmapWidth | number | Yes | Width of the rendered image, in points (one inch equals 72 points). The value must be greater than **0**. |
| bitmapHeight | number | Yes | Height of the rendered image, in points (one inch equals 72 points). The value must be greater than **0**. |
| options | [PixelOptions](#pixeloptions) | No | Parameter for converting a PDF page to an image. |

**Returns:**

| Type | Description |
| --- | --- |
| [image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | PixelMap image of the merged PDF pages. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-pdf) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed. |
| [1011301001](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-pdf#section1011301001-array-size-mismatch) | The arrays of pageIndices and matrices do not match. |
| [1011301002](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-pdf#section1011301002-page-number-out-of-range) | Invalid page number. |
| [1011301003](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-pdf#section1011301003-maximum-pixel-limit-exceeded) | The number of pixels in the bitmap exceeds the upper limit. |
| [1011301004](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-pdf#section1011301004-failed-to-create-a-bitmap) | Failed to create a bitmap. |
| [1011301005](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-pdf#section1011301005-failed-to-render-the-bitmap) | Failed to render the bitmap. |
| [1011301006](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-pdf#section1011301006-pdf-document-not-loaded) | The PDF document is not loaded. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';
import { image } from '@kit.ImageKit';

let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let pageIndices: number[] = [0, 1];
  let matrices: pdfService.PdfMatrix[] = [
    new pdfService.PdfMatrix(),
    new pdfService.PdfMatrix()
  ];
  matrices[0].x = 0;
  matrices[0].y = 0;
  matrices[0].width = 200;
  matrices[0].height = 200;
  matrices[0].rotate = 0;
  matrices[1].x = 250;
  matrices[1].y = 250;
  matrices[1].width = 200;
  matrices[1].height = 200;
  matrices[1].rotate = 0;
  let options: pdfService.PixelOptions = new pdfService.PixelOptions();
  options.isGray = false;
  options.drawAnnotations = true;
  options.isTransparent = false;
  let pixelMap: image.PixelMap = pdfDocument.getPixelMapWithPages(pageIndices, matrices, 500, 500, options);
}
```

#### searchKey

searchKey(text: string, listener: SearchKeyCallback, options?: SearchOptions): Promise<void>

Searches for a keyword in a PDF document. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 6.0.1(21)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| text | string | Yes | Keyword to be searched for (strings across PDF pages are not supported). |
| listener | [SearchKeyCallback](#searchkeycallback) | Yes | Callback executed after each page is searched. |
| options | [SearchOptions](#searchoptions) | No | Search options. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

// Ensure that the input.pdf document exists in the src/main/resources/resfile project directory.
let filePath = this.context.resourceDir + '/input.pdf';
const keyword: string = 'watermelon';
const options: pdfService.SearchOptions = {
  startIndex: 0,
  endIndex: 50,
  isMatchWholeWord: true,
  isMatchCase: true,
  contextStringLength: 80
}
const listener: pdfService.SearchKeyCallback = (results: pdfService.SearchResultData[]): boolean => {
  for (let i = 0; i < results.length; i++) {
    let contextString = results[i].contextString;
    hilog.info(0x0000, 'searchKey',`Get context string: ${contextString}`);
  }
  return false;
};
let doc: pdfService.PdfDocument | undefined = undefined;
doc = new pdfService.PdfDocument();
let loadResult = doc.loadDocument(filePath);
if (loadResult === pdfService.ParseResult.PARSE_SUCCESS) {
  await doc.searchKey(keyword, listener, options);
}
```

#### SearchKeyCallback

type SearchKeyCallback = (results: SearchResultData[]) => boolean

Callback for keyword search. The callback is triggered once each time a page of content is searched.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 6.0.1(21)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| results | [SearchResultData](#searchresultdata)[] | Yes | Search results. |

**Returns:**

| Type | Description |
| --- | --- |
| boolean | Whether to stop a search task. **true**: yes **false**: no |

#### SearchOptions

Search options.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 6.0.1(21)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| startIndex | number | No | Yes | Start page number for keyword search. The value must be greater than or equal to **0**. The default value is **0**. |
| endIndex | number | No | Yes | End page number for keyword search. The value must be greater than or equal to **0**. The value of **endIndex** must be greater than or equal to that of **startIndex**. The default value is the total number of PDF pages minus 1. |
| isMatchWholeWord | boolean | No | Yes | Indicates whether to use whole-word matching for keyword search (valid only for English). **true**: yes **false**: no The default value is **false**. |
| isMatchCase | boolean | No | Yes | Indicates whether keyword search is case sensitive (valid only for English). **true**: yes **false**: no The default value is **false**. |
| contextStringLength | number | No | Yes | Context string length of a search hit (each Chinese or English character is counted as one character). The value ranges from 0 to 200. The default value is **80**. |

#### SearchResultData

Search result data.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 6.0.1(21)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| pageIndex | number | No | No | Page number of a search hit. |
| rects | [PdfRect](#pdfrect)[] | No | No | Rectangle information of a search hit. |
| contextString | string | No | No | If the length of the string does not exceed the value of **contextStringLength**, the original string is output. If the length of the string exceeds the value of **contextStringLength**, the truncated string is output, the length of which is specified by **contextStringLength**. |

#### Metadata

PDF metadata type.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| title | string | No | No | Title. |
| author | string | No | No | Author. |
| subject | string | No | No | Subject. |
| keywords | string | No | No | Keyword. |
| creator | string | No | No | Creator, or the name of the original program if the file is converted from another format to PDF. |
| producer | string | No | No | Convertor, or the name of the original program if the file is converted from another format to PDF. |
| creationDate | Date | No | No | Creation date. |
| modifiedDate | Date | No | No | Modification date. |

#### PdfAnnotation

PDF page annotation class.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

#### Attributes

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| type | [AnnotationType](#annotationtype) | No | No | Annotation type. |
| uniqueId | string | No | No | Annotation ID. |

#### getPdfPage

getPdfPage(): PdfPage

Obtains a PDF page.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| [PdfPage](#pdfpage) | PDF page data. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let page: pdfService.PdfPage = pdfDocument.getPage(0);
  let annotations: Array<pdfService.PdfAnnotation> = page.getAnnotations();
  let annot: pdfService.PdfAnnotation = annotations[0]; // Obtain annotations on the current page.
  let pdfPage: pdfService.PdfPage = annot.getPdfPage();
}
```

#### getAnnotationIndex

getAnnotationIndex(): number

Obtains the index of an annotation on a PDF page.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| number | Index of an annotation on a PDF page. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let page: pdfService.PdfPage = pdfDocument.getPage(0);
  let annotations: Array<pdfService.PdfAnnotation> = page.getAnnotations();
  let annot: pdfService.PdfAnnotation = annotations[0]; // Obtain annotations on the current page.
  let annoIndex: number = annot.getAnnotationIndex(); // Return the annotation index on the current page.
}
```

#### getAnnotationInfo

getAnnotationInfo(): PdfAnnotationInfo

Obtains the annotation information on the current PDF page.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| [PdfAnnotationInfo](#pdfannotationinfo) | Annotation on the PDF page. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let page: pdfService.PdfPage = pdfDocument.getPage(0);
  let annotations: Array<pdfService.PdfAnnotation> = page.getAnnotations();
  let annot: pdfService.PdfAnnotation = annotations[0]; // Obtain an annotation on the current page.
  let pdfPage: pdfService.PdfPage = annot.getPdfPage();
  let annoIndex: number = annot.getAnnotationIndex(); // Return the annotation index on the current page.
  let annotat: pdfService.TextAnnotationInfo = annot.getAnnotationInfo() as pdfService.TextAnnotationInfo;
  let annot1: pdfService.PdfAnnotation = annotations[1];
  let annot2: pdfService.PdfAnnotation = annotations[2];
  // If the second annotation on the page has an in-document redirection link:
  let gotoAction = annot1.getAnnotationInfo().action as pdfService.PdfActionGoTo;
  // If the third annotation on the page has a hyperlink:
  let hyperlinkAction = annot2.getAnnotationInfo().action as pdfService.PdfActionHyperlink;
}
```

#### moveTo

moveTo(x: number, y: number): void

Moves an annotation by x and y in total on a PDF page.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| x | number | Yes | Total distance of an annotation moved along the X axis, in points (one inch equals 72 points). |
| y | number | Yes | Total distance of an annotation moved along the Y axis, in points (one inch equals 72 points). |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let page: pdfService.PdfPage = pdfDocument.getPage(0);
  let annotations: Array<pdfService.PdfAnnotation> = page.getAnnotations();
  let annot: pdfService.PdfAnnotation = annotations[0]; // Obtain annotations on the current page.
  let pdfPage: pdfService.PdfPage = annot.getPdfPage();
  let annoIndex: number = annot.getAnnotationIndex(); // Return the index of the annotation on the current page.
  let annotat: pdfService.TextAnnotationInfo = annot.getAnnotationInfo() as pdfService.TextAnnotationInfo;
  annot.moveTo(50, 50); // Incrementally move an annotation by 50 points along the X axis and 50 points along the Y axis on a PDF page.
  let isMarkupAnno: boolean = annot.isMarkup();
}
```

#### isMarkup

isMarkup(): boolean

Checks whether the current annotation is a markup annotation.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| boolean | If the current annotation is a markup annotation, **true** is returned. Otherwise, **false** is returned. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let page: pdfService.PdfPage = pdfDocument.getPage(0);
  let annotations: Array<pdfService.PdfAnnotation> = page.getAnnotations();
  let annot: pdfService.PdfAnnotation = annotations[0]; // Obtain annotations on the current page.
  let pdfPage: pdfService.PdfPage = annot.getPdfPage();
  let annoIndex: number = annot.getAnnotationIndex(); // Return the index of the annotation on the current page.
  let annotat: pdfService.TextAnnotationInfo = annot.getAnnotationInfo() as pdfService.TextAnnotationInfo;
  annot.moveTo(50, 50); // Incrementally move an annotation by 50 points along the X axis and 50 points along the Y direction on a PDF page.
  let isMarkupAnno: boolean =  annot.isMarkup();
}
```

#### PdfAnnotationInfo

PDF page annotation information.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| type | [AnnotationType](#annotationtype) | No | No | Annotation type. |
| uniqueId | string | No | No | Annotation ID. |
| content | string | No | Yes | Annotation content. |
| modifiedTime | Date | No | Yes | Annotation modification time. |
| border | [PdfBorder](#pdfborder) | No | Yes | Border type. |
| flag | [AnnotationFlag](#annotationflag) | No | Yes | Annotation flag. |
| title | string | No | Yes | Annotation title. |
| opacity | number | No | Yes | Opacity. The value ranges from 0 to 1. The value **0** indicates completely transparent, and the value **1** indicates completely opaque. |
| subject | string | No | Yes | Annotation subject. |
| creationDate | Date | No | Yes | Date on which an annotation is created, for example, **2024-01-01**. |
| action | [PdfAction](#pdfaction) | No | Yes | Page link redirection. The PDF document jumps to the corresponding page or hyperlink (for example, a web page address). Currently, links can be obtained but cannot be added or edited. **Since:** 5.1.0(18) |

#### TextAnnotationInfo

Text annotation on the PDF page, which is inherited from [PdfAnnotationInfo](#pdfannotationinfo).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| iconName | string | No | No | Icon name of a text annotation. |
| state | [TextAnnotationState](#textannotationstate) | No | No | Text annotation status enum. |
| x | number | No | No | X coordinate, in points (one inch equals 72 points). The value must be greater than or equal to **0**. |
| y | number | No | No | Y coordinate, in points (one inch equals 72 points). The value must be greater than or equal to **0**. Note: As the underlying layer has performed data processing, there will be deviations between the passed value and the return value. |
| color | number | No | Yes | Annotation text color in BGR format. The value ranges from 0x000000 to 0xFFFFFF. The default value is **0x000000**. For example, **0xFF0000** indicates blue, and **0x0000FF** indicates red. |

#### LinkAnnotationInfo

Link annotation on the PDF page, which is inherited from [PdfAnnotationInfo](#pdfannotationinfo).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| left | number | No | No | Left margin, in points (one inch equals 72 points). The value must be greater than or equal to **0**. |
| bottom | number | No | No | Bottom margin, in points (one inch equals 72 points). The value must be greater than or equal to **0**. |
| right | number | No | No | Right margin, in points (one inch equals 72 points). The value must be greater than or equal to **0**. |
| top | number | No | No | Top margin, in points (one inch equals 72 points). The value must be greater than or equal to **0**. |
| highlightMode | [HighlightMode](#highlightmode) | No | Yes | Highlight mode type, which is used to set the highlight effect when the link annotation is activated. |
| color | number | No | Yes | Color in BGR format. The value ranges from 0x000000 to 0xFFFFFF. For example, **0xFF0000** indicates blue, and **0x0000FF** indicates red. |

#### FreeTextAnnotationInfo

Free text annotation on the PDF page, which is inherited from [PdfAnnotationInfo](#pdfannotationinfo).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| x | number | No | No | X coordinate, in points (one inch equals 72 points). The value must be greater than or equal to **0**. Note: As the underlying layer has performed data processing, there will be deviations between the passed value and the return value. |
| y | number | No | No | Y coordinate, in points (one inch equals 72 points). The value must be greater than or equal to **0**. Note: As the underlying layer has performed data processing, there will be deviations between the passed value and the return value. |
| width | number | No | Yes | Width, in points (one inch equals 72 points). The value must be greater than **0**. Note: As the underlying layer has performed data processing, there will be deviations between the passed value and the return value. |
| fillColor | number | No | Yes | Fill color in BGR format. The value ranges from 0x000000 to 0xFFFFFF. The default value is **0x000000**. For example, **0xFF0000** indicates blue, and **0x0000FF** indicates red. |
| textStyle | [TextStyle](#textstyle) | No | Yes | Text type. Note: There may be discrepancies between the passed and return values. For instance, when a Boolean value is passed, **1** is returned for **true**, and **0** is returned for **false**. For font parameters, as there is more than one font file name, the returned font name may be different. |
| textAlignment | [AlignmentType](#alignmenttype) | No | Yes | Alignment type. The default value is **LEFT**. |

#### SquareAnnotationInfo

Rectangle annotation on the PDF page, which is inherited from [PdfAnnotationInfo](#pdfannotationinfo).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| left | number | No | No | Left margin, in points (one inch equals 72 points). The value must be greater than or equal to **0**. |
| bottom | number | No | No | Bottom margin, in points (one inch equals 72 points). The value must be greater than or equal to **0**. |
| right | number | No | No | Right margin, in points (one inch equals 72 points). The value must be greater than or equal to **0**. |
| top | number | No | No | Top margin, in points (one inch equals 72 points). The value must be greater than or equal to **0**. |
| lineColor | number | No | Yes | Border color in BGR format. The value ranges from 0x000000 to 0xFFFFFF. For example, **0xFF0000** indicates blue, and **0x0000FF** indicates red. |
| fillColor | number | No | Yes | Fill color in BGR format. The value ranges from 0x000000 to 0xFFFFFF. For example, **0xFF0000** indicates blue, and **0x0000FF** indicates red. |

#### OvalAnnotationInfo

Ellipse annotation on the PDF page, which is inherited from [PdfAnnotationInfo](#pdfannotationinfo).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| left | number | No | No | Left margin, in points (one inch equals 72 points). The value must be greater than or equal to **0**. |
| bottom | number | No | No | Bottom margin, in points (one inch equals 72 points). The value must be greater than or equal to **0**. |
| right | number | No | No | Right margin, in points (one inch equals 72 points). The value must be greater than or equal to **0**. |
| top | number | No | No | Top margin, in points (one inch equals 72 points). The value must be greater than or equal to **0**. |
| lineColor | number | No | Yes | Border color in BGR format. The value ranges from 0x000000 to 0xFFFFFF. For example, **0xFF0000** indicates blue, and **0x0000FF** indicates red. |
| fillColor | number | No | Yes | Fill color in BGR format. The value ranges from 0x000000 to 0xFFFFFF. For example, **0xFF0000** indicates blue, and **0x0000FF** indicates red. |

#### PolygonAnnotationInfo

Polygon annotation on the PDF page, which is inherited from [PdfAnnotationInfo](#pdfannotationinfo).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| vertexes | Array<[PdfPoint](#pdfpoint)> | No | No | Array describing the PdfPoint of a polygon annotation in sequence. |
| lineColor | number | No | Yes | Border color in BGR format. The value ranges from 0x000000 to 0xFFFFFF. For example, **0xFF0000** indicates blue, and **0x0000FF** indicates red. |
| fillColor | number | No | Yes | Fill color in BGR format. The value ranges from 0x000000 to 0xFFFFFF. For example, **0xFF0000** indicates blue, and **0x0000FF** indicates red. |

#### LineAnnotationInfo

Line annotation on the PDF page, which is inherited from [PdfAnnotationInfo](#pdfannotationinfo).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| startX | number | No | No | X coordinate of the start point (distance to the left margin), in points (one inch equals 72 points). Note: As the underlying layer has performed data processing, there will be deviations between the passed value and the return value. |
| startY | number | No | No | Y coordinate of the start point (distance to the bottom margin), in points (one inch equals 72 points). Note: As the underlying layer has performed data processing, there will be deviations between the passed value and the return value. |
| endX | number | No | No | X coordinate of the end point (distance to the left margin), in points (one inch equals 72 points). Note: As the underlying layer has performed data processing, there will be deviations between the passed value and the return value. |
| endY | number | No | No | Y coordinate of the end point (distance to the bottom margin), in points (one inch equals 72 points). Note: As the underlying layer has performed data processing, there will be deviations between the passed value and the return value. |
| startPointStyle | [LineEndStyle](#lineendstyle) | No | No | Line style of the start point. |
| endPointStyle | [LineEndStyle](#lineendstyle) | No | No | Line style of the end point. |
| lineColor | number | No | Yes | Border color in BGR format. The value ranges from 0x000000 to 0xFFFFFF. For example, **0xFF0000** indicates blue, and **0x0000FF** indicates red. |

#### PolylineAnnotationInfo

Polyline annotation on the PDF page, which is inherited from [PdfAnnotationInfo](#pdfannotationinfo).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| vertexes | Array<[PdfPoint](#pdfpoint)> | No | No | Array describing the PdfPoint of a polyline annotation in sequence. |
| lineColor | number | No | Yes | Border color in BGR format. The value ranges from 0x000000 to 0xFFFFFF. For example, **0xFF0000** indicates blue, and **0x0000FF** indicates red. |

#### HighlightAnnotationInfo

Highlight annotation on the PDF page, which is inherited from [PdfAnnotationInfo](#pdfannotationinfo).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| quadPoints | Array<[PdfPoint](#pdfpoint)> | No | No | PdfPoint array of the highlight area. Each link annotation has 4 × n points. The four points in each group are: First point: point in the upper left corner of the rectangle Second point: point in the upper right corner of the rectangle Third point: point in the lower left corner of the rectangle Fourth point: point in the lower right corner of the rectangle Note: As the underlying layer has performed data processing, there will be deviations between the passed value and the return value. |
| color | number | No | Yes | Highlighted BGR color, in BGR format. The value ranges from 0x000000 to 0xFFFFFF. For example, **0xFF0000** indicates blue, and **0x0000FF** indicates red. |

#### UnderlineAnnotationInfo

Underline annotation on the PDF page, which is inherited from [PdfAnnotationInfo](#pdfannotationinfo).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| quadPoints | Array<[PdfPoint](#pdfpoint)> | No | No | PdfPoint array of the underlined area. Each link annotation has 4 × n points. The four points in each group are: First point: point in the upper left corner of the rectangle Second point: point in the upper right corner of the rectangle Third point: point in the lower left corner of the rectangle Fourth point: point in the lower right corner of the rectangle Note: As the underlying layer has performed data processing, there will be deviations between the passed value and the return value. |

#### StrikethroughAnnotationInfo

Strikethrough annotation on the PDF page, which is inherited from [PdfAnnotationInfo](#pdfannotationinfo).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| quadPoints | Array<[PdfPoint](#pdfpoint)> | No | No | PdfPoint array of the strikethrough area. Each link annotation has 4 × n points. The four points in each group are: First point: point in the upper left corner of the rectangle Second point: point in the upper right corner of the rectangle Third point: point in the lower left corner of the rectangle Fourth point: point in the lower right corner of the rectangle Note: As the underlying layer has performed data processing, there will be deviations between the passed value and the return value. |

#### InkAnnotationInfo

Ink annotation on the PDF page, which is inherited from [PdfAnnotationInfo](#pdfannotationinfo).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| inkPoints | Array<[PdfPoint](#pdfpoint)> | No | No | Array describing the PdfPoint of an ink annotation in sequence. Each link annotation has 4 × n points. The four points in each group are: First point: point in the upper left corner of the rectangle Second point: point in the upper right corner of the rectangle Third point: point in the lower left corner of the rectangle Fourth point: point in the lower right corner of the rectangle |
| lineColor | number | No | Yes | Border color in BGR format. The value ranges from 0x000000 to 0xFFFFFF. The default value is **0x000000**. For example, **0xFF0000** indicates blue, and **0x0000FF** indicates red. |

#### StampAnnotationInfo

Stamp annotation on the PDF page, which is inherited from [PdfAnnotationInfo](#pdfannotationinfo).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| imagePath | string | No | No | The file path of the image. |
| left | number | No | No | Left margin, in points (one inch equals 72 points). The value must be greater than or equal to **0**. |
| bottom | number | No | No | Bottom margin, in points (one inch equals 72 points). The value must be greater than or equal to **0**. |
| right | number | No | No | Right margin, in points (one inch equals 72 points). The value must be greater than or equal to **0**. |
| top | number | No | No | Top margin, in points (one inch equals 72 points). The value must be greater than or equal to **0**. |

#### PdfPoint

PDF page point position class.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

#### Attributes

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| x | number | No | No | X coordinate (distance to the left margin), in points (one inch equals 72 points). |
| y | number | No | No | Y coordinate (distance to the bottom margin), in points (one inch equals 72 points). |

#### constructor

constructor()

Creates a point position object.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let pdfPoint = new pdfService.PdfPoint();
```

#### PdfBorder

PDF page border class.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

#### Attributes

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| borderStyle | [BorderStyle](#borderstyle) | No | No | Border type. |
| borderWidth | number | No | No | Border width, in points (one inch equals 72 points). The value must be greater than **0**. |
| borderColor | number | No | No | Border color in BGR format. The value ranges from 0x000000 to 0xFFFFFF. For example, **0xFF0000** indicates blue, and **0x0000FF** indicates red. |

#### constructor

constructor()

Creates a border object.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let pdfBorder = new pdfService.PdfBorder();
```

#### PdfRect

PDF page rectangle class.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

#### Attributes

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| left | number | No | No | Left margin, in points (one inch equals 72 points). The value must be greater than or equal to **0**. |
| top | number | No | No | Top margin, in points (one inch equals 72 points). The value must be greater than or equal to **0**. |
| right | number | No | No | Right margin, in points (one inch equals 72 points). The value must be greater than or equal to **0**. |
| bottom | number | No | No | Bottom margin, in points (one inch equals 72 points). The value must be greater than or equal to **0**. |

#### constructor

constructor()

Creates a rectangle object.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let pdfRect = new pdfService.PdfRect();
```

#### PdfMatrix

Coordinate transformation matrix of a PDF page. The matrix includes the **x**, **y**, **width**, **height**, and **rotate** attributes. **x** and **y** specify the offset of the upper left corner of the image relative to the page. **width** and **height** specify the width and height of the image, in points. **rotate** specifies the rotation angle.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

#### Attributes

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| x | number | No | No | X coordinate, in points (one inch equals 72 points). The value must be greater than or equal to **0**. This attribute specifies the horizontal offset of the upper left corner of the target page within the PDF page. |
| y | number | No | No | Y coordinate, in points (one inch equals 72 points). The value must be greater than or equal to **0**. This attribute specifies the vertical offset of the upper left corner of the target page within the PDF page. |
| width | number | No | No | Width, in points (one inch equals 72 points). The value must be greater than **0**. |
| height | number | No | No | Height, in points (one inch equals 72 points). The value must be greater than **0**. |
| rotate | number | No | No | Rotation angle. One unit equals 90 degrees. The value cannot be **Infinity** or **-Infinity**. Values **1**, **2**, **3**, and **4** indicate 90, 180, 270, and 360 degrees, respectively. |

#### constructor

constructor()

Creates a matrix object for the rectangular area on the PDF page.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let pdfMatrix = new pdfService.PdfMatrix();
```

#### PdfPage

PDF page class.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

#### getDocument

getDocument(): PdfDocument

Obtains a **PDFDocument** object.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| [PdfDocument](#pdfdocument) | **PdfDocument** object. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let page: pdfService.PdfPage = pdfDocument.getPage(0);
  let document:pdfService.PdfDocument = page.getDocument();
}
```

#### getAnnotations

getAnnotations(): Array<PdfAnnotation>

Obtains the annotations of a document.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| Array<[PdfAnnotation](#pdfannotation)> | Document annotation array. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let page: pdfService.PdfPage = pdfDocument.getPage(0);
  let annotations: Array<pdfService.PdfAnnotation> = page.getAnnotations();
}
```

#### addAnnotation

addAnnotation(annotationInfo: PdfAnnotationInfo): PdfAnnotation

Adds an annotation to the current page.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| annotationInfo | [PdfAnnotationInfo](#pdfannotationinfo) | Yes | Document annotation class. |

**Returns:**

| Type | Description |
| --- | --- |
| [PdfAnnotation](#pdfannotation) | Document annotation. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let pdfPage: pdfService.PdfPage = pdfDocument.getPage(0);
  let aInfo = new pdfService.TextAnnotationInfo();
  aInfo.iconName = "test iconName";
  aInfo.x = 200;
  aInfo.y = 200;
  aInfo.state = pdfService.TextAnnotationState.MARKED;
  aInfo.flag = pdfService.AnnotationFlag.PRINTED;
  let doc = pdfPage.addAnnotation(aInfo);
}
```

#### setAnnotation

setAnnotation(annotation: PdfAnnotation, annotationInfo: PdfAnnotationInfo): void

Sets an annotation on the current page.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| annotation | [PdfAnnotation](#pdfannotation) | Yes | Document annotation. |
| annotationInfo | [PdfAnnotationInfo](#pdfannotationinfo) | Yes | Document annotation class. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let pdfPage: pdfService.PdfPage = pdfDocument.getPage(0);
  let aInfo = new pdfService.TextAnnotationInfo();
  // Text param
  aInfo.iconName = "test iconName";
  aInfo.state = pdfService.TextAnnotationState.UNMARKED;
  aInfo.x = 200;
  aInfo.y = 200;
  aInfo.state = pdfService.TextAnnotationState.MARKED;
  aInfo.flag = pdfService.AnnotationFlag.PRINTED;
  let annotation = pdfPage.addAnnotation(aInfo);
  let bInfo = new pdfService.TextAnnotationInfo();
  bInfo.iconName = "yet another test iconName";
  bInfo.state = pdfService.TextAnnotationState.MARKED;
  bInfo.x = 200;
  bInfo.y = 200;
  bInfo.subject = "this is a subject";
  bInfo.content = "this is a content";
  pdfPage.setAnnotation(annotation, bInfo);
}
```

#### removeAnnotation

removeAnnotation(annotation: PdfAnnotation): void

Removes an annotation from the current page.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| annotation | [PdfAnnotation](#pdfannotation) | Yes | Document annotation. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let pdfPage: pdfService.PdfPage = pdfDocument.getPage(0);
  let aInfo = new pdfService.TextAnnotationInfo();
  // Text param
  aInfo.iconName = "test iconName";
  aInfo.x = 200;
  aInfo.y = 200;
  aInfo.state = pdfService.TextAnnotationState.MARKED;
  aInfo.flag = pdfService.AnnotationFlag.PRINTED;
  let annotation = pdfPage.addAnnotation(aInfo);
  pdfPage.removeAnnotation(annotation);
}
```

#### getIndex

getIndex(): number

Obtains the index of the current page.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| number | Index. The value must be greater than or equal to **0** and less than the total page count. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let pdfPage: pdfService.PdfPage = pdfDocument.getPage(0);
  let index = pdfPage.getIndex();
}
```

#### getWidth

getWidth(): number

Obtains the width of the current page.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| number | Width, in points (one inch equals 72 points). |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let pdfPage: pdfService.PdfPage = pdfDocument.getPage(0);
  let width = pdfPage.getWidth();
}
```

#### getHeight

getHeight(): number

Obtains the height of the current page.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| number | Height, in points (one inch equals 72 points). |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let pdfPage: pdfService.PdfPage = pdfDocument.getPage(0);
  let height = pdfPage.getHeight();
}
```

#### setBox

setBox(boxtype: BoxType, rect: PdfRect): void

Sets the page box.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| boxtype | [BoxType](#boxtype) | Yes | Page box. |
| rect | [PdfRect](#pdfrect) | Yes | Rectangle. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let pdfPage: pdfService.PdfPage = pdfDocument.getPage(0);
  let pdfRect = new pdfService.PdfRect();
  pdfRect.left = 100;
  pdfRect.top = 100;
  pdfRect.right = 100;
  pdfRect.bottom = 100;
  pdfPage.setBox(pdfService.BoxType.BOX_MEDIA , pdfRect);
}
```

#### getBox

getBox(boxtype: BoxType): PdfRect

Obtains the page box.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| boxtype | [BoxType](#boxtype) | Yes | Page box. |

**Returns:**

| Type | Description |
| --- | --- |
| [PdfRect](#pdfrect) | Page box rectangle. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let pdfPage: pdfService.PdfPage = pdfDocument.getPage(0);
  let box: pdfService.PdfRect = pdfPage.getBox(pdfService.BoxType.BOX_MEDIA);
}
```

#### setRotation

setRotation(rotation: RotationAngle): void

Sets the rotation angle of a specified page. The rotation angle is a fixed value in the clockwise direction. The options are 0, 90, 180, and 270 degrees.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| rotation | [RotationAngle](#rotationangle) | Yes | Rotation angle enum. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let pdfPage: pdfService.PdfPage = pdfDocument.getPage(0);
  pdfPage.setRotation(pdfService.RotationAngle.ANGLE_90);
}
```

#### getRotation

getRotation(): RotationAngle

Obtains the rotation angle of a page.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| [RotationAngle](#rotationangle) | Rotation angle. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let pdfPage: pdfService.PdfPage = pdfDocument.getPage(0);
  let rotation = pdfPage.getRotation();
}
```

#### getPagePixelMap

getPagePixelMap(): image.PixelMap

Obtains the image of the current page.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| [image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | **image.PixelMap** type of the current page. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let pdfPage: pdfService.PdfPage = pdfDocument.getPage(0);
  let img = pdfPage.getPagePixelMap();
}
```

#### getCustomPagePixelMap

getCustomPagePixelMap(matrix: PdfMatrix, isGray: boolean, drawAnnotations: boolean): image.PixelMap

Obtains the image content between pages specified by **PdfPage**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| matrix | [PdfMatrix](#pdfmatrix) | Yes | Coordinate transformation matrix, which is used to scale, translate, and rotate page content during rendering. |
| isGray | boolean | Yes | Indicates whether to obtain only the black and white image (**true**) or not (**false**). |
| drawAnnotations | boolean | Yes | Indicates whether to draw annotations in the image (**true**) or not (**false**). |

**Returns:**

| Type | Description |
| --- | --- |
| [image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | PixelMap image of the current page. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';
import { image } from '@kit.ImageKit';

let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let pdfPage: pdfService.PdfPage = pdfDocument.getPage(0);
  let pdfMatrix: pdfService.PdfMatrix = new pdfService.PdfMatrix();
  let pixelMap: image.PixelMap = pdfPage.getCustomPagePixelMap(pdfMatrix, true, true);
}
```

#### getAreaPixelMap

getAreaPixelMap(matrix: PdfMatrix, bitmapwidth: number, bitmapHeight: number, isGray: boolean, drawAnnotations: boolean): image.PixelMap

Renders a specified PDF page as a PixelMap image.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| matrix | [PdfMatrix](#pdfmatrix) | Yes | Coordinate transformation matrix, which is used to scale, translate, and rotate page content during rendering. |
| bitmapwidth | number | Yes | Width of the rendered image. The value must be greater than **0**. |
| bitmapHeight | number | Yes | Height of the rendered image. The value must be greater than **0**. |
| isGray | boolean | Yes | Indicates whether to obtain the gray image (**true**) or not (**false**). |
| drawAnnotations | boolean | Yes | Indicates whether to render annotations (**true**) or not (**false**). |

**Returns:**

| Type | Description |
| --- | --- |
| [image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | PixelMap image of the current page. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';
import { image } from '@kit.ImageKit';

let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let pdfPage: pdfService.PdfPage = pdfDocument.getPage(0);
  let pdfMatrix: pdfService.PdfMatrix = new pdfService.PdfMatrix();
  let pixelMap: image.PixelMap = pdfPage.getAreaPixelMap(pdfMatrix, 200, 300, true, true);
}
```

#### addTextObject

addTextObject(text: string, x: number, y: number, style: TextStyle): void

Adds text content only by line.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

The system version must be 5.0.0.126 (SP8) or later. Otherwise, this API will be unavailable.

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| text | string | Yes | Text content. |
| x | number | Yes | X coordinate, in points (one inch equals 72 points). The value must be greater than or equal to **0**. |
| y | number | Yes | Y coordinate, in points (one inch equals 72 points). The value must be greater than or equal to **0**. |
| style | [TextStyle](#textstyle) | Yes | Text style. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let pdfPage: pdfService.PdfPage = pdfDocument.getPage(0);
  let textStyle = new pdfService.TextStyle();
  let fontInfo = new pdfService.FontInfo();
  fontInfo.fontPath = "/system/fonts/HarmonyOS_Sans_SC_Black.ttf"
  textStyle.fontInfo = fontInfo;
  textStyle.textSize = 11;
  textStyle.textColor = 234;
  textStyle.isBold = true;
  textStyle.isItalic = false;
  textStyle.isUnderline = true;
  pdfPage.addTextObject('a', 20, 20, textStyle);
}
```

#### addImageObject

addImageObject(path: string, x: number, y: number, width: number, height: number): void

Adds an image to the page of a PDF document. Currently, only images in the RGB_888, RGBA_8888, BGR_888, BGRA_8888, ARGB_8888, ABGR_8888, or Y8 pixel format can be added.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | File path. |
| x | number | Yes | X coordinate, in points (one inch equals 72 points). The value must be greater than or equal to **0**. |
| y | number | Yes | Y coordinate, in points (one inch equals 72 points). The value must be greater than or equal to **0**. |
| width | number | Yes | Width, in points (one inch equals 72 points). The value must be greater than **0**. |
| height | number | Yes | Height, in points (one inch equals 72 points). The value must be greater than **0**. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let pdfPage: pdfService.PdfPage = pdfDocument.getPage(0);
  let context = this.getUIContext().getHostContext() as Context;
  let dir = context.filesDir;
  let imgPath = dir + "/img.jpg";
  pdfPage.addImageObject(imgPath, 0, 0, 200, 200);
  pdfDocument.saveDocument("/data/storage/el2/base/haps/entry/files/testAddImageToDocument.pdf");
}
```

#### getGraphicsObjects

getGraphicsObjects(): Array<GraphicsObject>

Obtains all graphics objects, which are returned by position, for example, from left to right or from top to bottom.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| Array<[GraphicsObject](#graphicsobject)> | Array of all graphic objects. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let pdfPage: pdfService.PdfPage = pdfDocument.getPage(0);
  let allImgObj = pdfPage.getGraphicsObjects();
}
```

#### deleteGraphicsObject

deleteGraphicsObject(object: GraphicsObject): void

Deletes a specified object of the [GraphicsObject](#graphicsobject) type. This API must be used together with **getGraphicsObjects**. After this API is called, the corresponding **GraphicsObject** object will not be displayed on the PDF page.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| object | [GraphicsObject](#graphicsobject) | Yes | Graphics object. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let pdfPage: pdfService.PdfPage = pdfDocument.getPage(0);
  let graphs: Array<pdfService.GraphicsObject> = pdfPage.getGraphicsObjects();
  if (graphs.length > 0) {
    pdfPage.deleteGraphicsObject(graphs[0]);
  }
}
pdfDocument.releaseDocument();
```

#### release

release(): void

Releases the loaded PDF page.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let pdfPage: pdfService.PdfPage = pdfDocument.getPage(0);
  pdfPage.release();
}
```

#### getAreaPixelMapWithOptions

getAreaPixelMapWithOptions(matrix: PdfMatrix,bitmapwidth: number,bitmapHeight: number,options?: PixelOptions): image.PixelMap

Obtains the PixelMap image of the current PDF page.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.1.0(18)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| matrix | [PdfMatrix](#pdfmatrix) | Yes | Coordinate transformation matrix, which is used to scale, translate, and rotate page content during rendering. |
| bitmapwidth | number | Yes | Image width, in points (one inch equals 72 points). The value must be greater than **0**. |
| bitmapHeight | number | Yes | Image height, in points (one inch equals 72 points). The value must be greater than **0**. |
| options | [PixelOptions](#pixeloptions) | No | Parameter for converting a PDF page to an image. |

**Returns:**

| Type | Description |
| --- | --- |
| [image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | PixelMap image of the current page. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';
import { image } from '@kit.ImageKit';

let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let pdfPage: pdfService.PdfPage = pdfDocument.getPage(0);
  let pdfMatrix: pdfService.PdfMatrix = new pdfService.PdfMatrix();
  pdfMatrix.x = 0;
  pdfMatrix.y = 0;
  pdfMatrix.width = pdfPage.getWidth();
  pdfMatrix.height = pdfPage.getHeight();
  pdfMatrix.rotate = 0;
  let options: pdfService.PixelOptions = new pdfService.PixelOptions();
  options.isGray = false;
  options.drawAnnotations = true;
  options.isTransparent = false;
  let pixelMap: image.PixelMap = pdfPage.getAreaPixelMapWithOptions(pdfMatrix, 200, 300, options);
}
```

#### getTextContent

getTextContent(): string

Obtains the text information of a specified page.

This API extracts the original text data from a text page, and returns a string that contains escape characters (such as **\n** and **\r**).

Text extraction is not supported for elements such as images and watermarks on the page. In such cases, an empty string is returned.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 6.1.0(23)

**Returns:**

| Type | Description |
| --- | --- |
| string | Page text content. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

// Upload the test file to the app sandbox path.
let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();

// Load the temporary file.
let loadResult = pdfDocument.loadDocument(tempFilePath, '');

if (loadResult === pdfService.ParseResult.PARSE_SUCCESS) {
  let pdfPage = pdfDocument.getPage(0);
  let pageText = pdfPage.getTextContent(); // Obtain the text information of page 0.
}
```

#### GraphicsObject

Graphics object type.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| type | [GraphicsObjectType](#graphicsobjecttype) | No | No | Type of the current graphics object. |
| x | number | No | No | Left margin of the current graphics object, in points (one inch equals 72 points). The value must be greater than or equal to **0**. |
| y | number | No | No | Bottom margin of the current graphics object, in points (one inch equals 72 points). The value must be greater than or equal to **0**. |
| clipRect | [PdfRect](#pdfrect) | No | No | Clip rectangle information. |
| strokeColor | number | No | No | Stroke color (RGB). The value ranges from 0x000000 to 0xFFFFFF. |
| strokeOpacity | number | No | No | Stroke opacity. The value ranges from 0 to 1. The value **0** indicates completely transparent, and the value **1** indicates completely opaque. |
| fillColor | number | No | No | Fill color (RGB). The value ranges from 0x000000 to 0xFFFFFF. |
| fillOpacity | number | No | No | Fill opacity. The value ranges from 0 to 1. The value **0** indicates completely transparent, and the value **1** indicates completely opaque. |
| rotate | number | No | No | Rotation angle of the current graphics. |

#### TextObject

Text object type, which is inherited from [GraphicsObject](#graphicsobject).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| text | string | No | No | Text. |
| fontInfo | [FontInfo](#fontinfo) | No | No | Font information. |
| textSize | number | No | No | Font size, in points (one inch equals 72 points). The value must be greater than **0**. |
| charspace | number | No | No | Character spacing, in points (one inch equals 72 points). The value must be greater than or equal to **0**. |
| wordspace | number | No | No | Word spacing, in points (one inch equals 72 points). The value must be greater than or equal to **0**. |
| charRects | Array<[PdfRect](#pdfrect)> | No | No | Character area list. Each area is described by the **left**, **right**, **top**, and **bottom** attributes of a rectangle. |
| charUnicodes | Array<number> | No | No | Character Unicode. |

#### ImageObject

Image object type, which is inherited from [GraphicsObject](#graphicsobject).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| pixelMap | [image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap) | No | No | Small image data directly within the content stream, which is represented by using a special syntax. |
| width | number | No | No | Image width, in points (one inch equals 72 points). The value must be greater than **0**. |
| height | number | No | No | Image height, in points (one inch equals 72 points). The value must be greater than **0**. |

#### Bookmark

Methods related to the bookmark object.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

#### isRootBookmark

isRootBookmark(): boolean

Checks whether a bookmark is a root bookmark.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| boolean | If a bookmark is a root bookmark, **true** is returned. Otherwise, **false** is returned. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let mark1: pdfService.Bookmark = pdfDocument.createBookmark();
  let mark2: pdfService.Bookmark = pdfDocument.createBookmark();
  pdfDocument.insertBookmark(mark1, null, 1);
  pdfDocument.insertBookmark(mark2, mark1, 1);
  let isRootBookmark = mark1.isRootBookmark();
}
```

#### getParent

getParent(): Bookmark

Obtains information about the parent bookmark.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| [Bookmark](#bookmark) | Parent bookmark. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let mark1: pdfService.Bookmark = pdfDocument.createBookmark();
  let mark2: pdfService.Bookmark = pdfDocument.createBookmark();
  pdfDocument.insertBookmark(mark1, null, 1);
  pdfDocument.insertBookmark(mark2, mark1, 1);
  let parentBookmark = mark2.getParent();
}
```

#### hasChild

hasChild(): boolean

Checks whether there is a child bookmark.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| boolean | If there is a child bookmark, **true** is returned. Otherwise, **false** is returned. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let mark1: pdfService.Bookmark = pdfDocument.createBookmark();
  let mark2: pdfService.Bookmark = pdfDocument.createBookmark();
  pdfDocument.insertBookmark(mark1, null, 1);
  pdfDocument.insertBookmark(mark2, mark1, 1);
  let hasChildBookmark = mark1.hasChild();
}
```

#### getChildren

getChildren(): Array<Bookmark>

Obtains the child bookmark list.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| Array<[Bookmark](#bookmark)> | Child bookmark list. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let mark1: pdfService.Bookmark = pdfDocument.createBookmark();
  let mark2: pdfService.Bookmark = pdfDocument.createBookmark();
  pdfDocument.insertBookmark(mark1, null, 1);
  pdfDocument.insertBookmark(mark2, mark1, 1);
  let childBookmark = mark1.getChildren();
}
```

#### getDestInfo

getDestInfo(): DestInfo

Obtains the bookmark redirection information.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| [DestInfo](#destinfo) | Bookmark redirection information. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let mark1: pdfService.Bookmark = pdfDocument.createBookmark();
  let mark2: pdfService.Bookmark = pdfDocument.createBookmark();
  pdfDocument.insertBookmark(mark1, null, 1);
  pdfDocument.insertBookmark(mark2, mark1, 1);
  let destInfo: pdfService.DestInfo = mark1.getDestInfo();
  destInfo.fitMode = pdfService.FitMode.FIT_MODE_XYZ;
  destInfo.pageIndex = 1;
  destInfo.left = 20;
  destInfo.top = 30;
  destInfo.zoom = 1.5;
  mark1.setDestInfo(destInfo);
  let bookInfo: pdfService.BookmarkInfo = mark1.getBookmarkInfo();
  bookInfo.title = "hh";
  bookInfo.titleColor = 12;
  bookInfo.isBold = true;
  bookInfo.isItalic = true;
  mark1.setBookmarkInfo(bookInfo);
}
```

#### setDestInfo

setDestInfo(info: DestInfo): void

Sets the bookmark redirection information.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| info | [DestInfo](#destinfo) | Yes | Bookmark redirection information. |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let mark1: pdfService.Bookmark = pdfDocument.createBookmark();
  let mark2: pdfService.Bookmark = pdfDocument.createBookmark();
  pdfDocument.insertBookmark(mark1, null, 1);
  pdfDocument.insertBookmark(mark2, mark1, 1);
  let destInfo: pdfService.DestInfo = mark1.getDestInfo();
  destInfo.fitMode = pdfService.FitMode.FIT_MODE_XYZ;
  destInfo.pageIndex = 1;
  destInfo.left = 20;
  destInfo.top = 30;
  destInfo.zoom = 1.5;
  mark1.setDestInfo(destInfo);
  let bookInfo: pdfService.BookmarkInfo = mark1.getBookmarkInfo();
  bookInfo.title = "hh";
  bookInfo.titleColor = 12;
  bookInfo.isBold = true;
  bookInfo.isItalic = true;
  mark1.setBookmarkInfo(bookInfo);
}
```

#### getBookmarkInfo

getBookmarkInfo(): BookmarkInfo

Obtains bookmark information.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| [BookmarkInfo](#bookmarkinfo) | Bookmark information |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let mark1: pdfService.Bookmark = pdfDocument.createBookmark();
  let mark2: pdfService.Bookmark = pdfDocument.createBookmark();
  pdfDocument.insertBookmark(mark1, null, 1);
  pdfDocument.insertBookmark(mark2, mark1, 1);
  let destInfo: pdfService.DestInfo = mark1.getDestInfo();
  destInfo.fitMode = pdfService.FitMode.FIT_MODE_XYZ;
  destInfo.pageIndex = 1;
  destInfo.left = 20;
  destInfo.top = 30;
  destInfo.zoom = 1.5;
  mark1.setDestInfo(destInfo);
  let bookInfo: pdfService.BookmarkInfo = mark1.getBookmarkInfo();
  bookInfo.title = "hh";
  bookInfo.titleColor = 12;
  bookInfo.isBold = true;
  bookInfo.isItalic = true;
  mark1.setBookmarkInfo(bookInfo);
}
```

#### setBookmarkInfo

setBookmarkInfo(info: BookmarkInfo): void

Sets bookmark information.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| info | [BookmarkInfo](#bookmarkinfo) | Yes | Bookmark information |

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let tempFilePath = '/data/storage/el2/base/temp/test.pdf';
let pdfDocument = new pdfService.PdfDocument();
let loadResult = pdfDocument.loadDocument(tempFilePath, '');
if(pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let mark1: pdfService.Bookmark = pdfDocument.createBookmark();
  let mark2: pdfService.Bookmark = pdfDocument.createBookmark();
  pdfDocument.insertBookmark(mark1, null, 1);
  pdfDocument.insertBookmark(mark2, mark1, 1);
  let destInfo: pdfService.DestInfo = mark1.getDestInfo();
  destInfo.fitMode = pdfService.FitMode.FIT_MODE_XYZ;
  destInfo.pageIndex = 1;
  destInfo.left = 20;
  destInfo.top = 30;
  destInfo.zoom = 1.5;
  mark1.setDestInfo(destInfo);
  let bookInfo: pdfService.BookmarkInfo = mark1.getBookmarkInfo();
  bookInfo.title = "hh";
  bookInfo.titleColor = 12;
  bookInfo.isBold = true;
  bookInfo.isItalic = true;
  mark1.setBookmarkInfo(bookInfo);
}
```

#### BookmarkInfo

Attributes related to the bookmark class.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

#### Attributes

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| title | string | No | No | Bookmark title text, which is used to identify the PDF content to which the bookmark points. |
| titleColor | number | No | Yes | Title color in BGR format. The value ranges from 0x000000 to 0xFFFFFF. The default value is **0x000000**. For example, **0xFF0000** indicates blue, and **0x0000FF** indicates red. |
| isBold | boolean | No | Yes | Indicates whether the title is in bold (**true**) or not (**false**). The default value is **false**. |
| isItalic | boolean | No | Yes | Indicates whether the title is in italics (**true**) or not (**false**). The default value is **false**. |

#### constructor

constructor()

Creates a bookmark object.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let bookmarkInfo = new pdfService.BookmarkInfo();
```

#### HeaderFooterInfo

Attributes related to the header and footer class.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

#### Attributes

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| fontInfo | [FontInfo](#fontinfo) | No | No | Font information. The default value is **fontName: ""**, indicating that the font name is empty (no custom font). |
| textSize | number | No | No | Text size of the header and footer, in points (one inch equals 72 points). The value must be greater than **0**. The default value is **0**, indicating 0 points (not specified). |
| charset | [CharsetType](#charsettype) | No | No | Character set. The default value is **0**, indicating PDF_FONT_ANSI_CHARSET (ANSI character set). |
| underline | boolean | No | No | Indicates whether to add underlines (**true**) or not (**false**). The default value is **false**, indicating no underlines. |
| textColor | number | No | No | Text color in BGR format. The value ranges from 0x000000 to 0xFFFFFF. The default value is **0**, indicating black. For example, **0xFF0000** indicates blue, and **0x0000FF** indicates red. |
| leftMargin | number | No | No | Left margin of the header and footer, in points (one inch equals 72 points). The value must be greater than or equal to **0**. The default value is **0**, indicating that there is no left margin. |
| topMargin | number | No | No | Top margin of the header and footer, in points (one inch equals 72 points). The value must be greater than or equal to **0**. The default value is **0**, indicating that there is no top margin. |
| rightMargin | number | No | No | Right margin of the header and footer, in points (one inch equals 72 points). The value must be greater than or equal to **0**. The default value is **0**, indicating that there is no right margin. |
| bottomMargin | number | No | No | Bottom margin of the header and footer, in points (one inch equals 72 points). The value must be greater than or equal to **0**. The default value is **0**, indicating that there is no bottom margin. |
| headerLeftText | string | No | No | Text on the left of the header. The default value is **""**, indicating that there is no text. |
| headerCenterText | string | No | No | Text in the center of the header. The default value is **""**, indicating that there is no text. |
| headerRightText | string | No | No | Text on the right of the header. The default value is **""**, indicating that there is no text. |
| footerLeftText | string | No | No | Text on the left of the footer. The default value is **""**, indicating that there is no text. |
| footerCenterText | string | No | No | Text in the center of the footer. The default value is **""**, indicating that there is no text. |
| footerRightText | string | No | No | Text on the right of the footer. The default value is **""**, indicating that there is no text. |

#### constructor

constructor()

Creates a header and footer object.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let headerFooterInfo = new pdfService.HeaderFooterInfo();
```

#### WatermarkInfo

Attributes related to the watermark class, a parent class.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

#### Attributes

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| watermarkType | [WatermarkType](#watermarktype) | No | No | Watermark type. The default value is **0**, indicating that there is no watermark. |
| isOnTop | boolean | No | No | Indicates whether the watermark is pinned on top (**true**) or not (**false**). The default value is **false**. |
| scale | number | No | No | Scale. The value must be greater than **0** and less than or equal to **5**. The default value is **0**, indicating that there is no scaling. |
| rotation | number | No | No | Rotation. The default value is **0**, indicating that there is no rotation. |
| opacity | number | No | No | Opacity. The value ranges from 0 to 1. The default value is **0**, indicating full transparency. |
| horizontalAlignment | [WatermarkAlignment](#watermarkalignment) | No | No | Horizontal alignment. The default value is **0**, indicating vertical top. |
| horizontalSpace | number | No | No | Horizontal distance between the watermark and the page edge, in points (one inch equals 72 points). The value must be greater than or equal to **0**. The default value is **0**, indicating that there is no horizontal spacing. |
| verticalAlignment | [WatermarkAlignment](#watermarkalignment) | No | No | Vertical alignment. The default value is **0**, indicating vertical top. |
| verticalSpace | number | No | No | Vertical distance between the watermark and the page edge, in points (one inch equals 72 points). The value must be greater than or equal to **0**. The default value is **0**, indicating that there is no vertical spacing. |

#### constructor

constructor()

Creates a watermark object.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

```
import { pdfService } from '@kit.PDFKit';

let watermarkInfo = new pdfService.WatermarkInfo();
```

#### TextWatermarkInfo

Attributes related to the text watermark class, inherited from [WatermarkInfo](#watermarkinfo). Currently, Chinese text watermarks are not supported on PCs or 2-in-1 devices.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| content | string | No | No | Text watermark content. |
| fontInfo | [FontInfo](#fontinfo) | No | No | Font information. |
| textSize | number | No | No | Text size. The value must be greater than **0**. |
| textColor | number | No | No | Text color in BGR format. The value ranges from 0x000000 to 0xFFFFFF. For example, **0xFF0000** indicates blue, and **0x0000FF** indicates red. |

#### ImageWatermarkInfo

Attributes related to the image watermark class, inherited from [WatermarkInfo](#watermarkinfo).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| imagePath | string | No | No | Image path. |

#### BackgroundInfo

Attributes related to the background class.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

#### Attributes

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| imagePath | string | No | No | Image path. (If the image path is left blank, the background color is mandatory.) The default value is **""**, indicating that there is no background image. |
| backgroundColor | number | No | No | Background color. (If the background color is not set, the image path is mandatory.) The default value is **0**, indicating no color. The value is in BGR format. The value ranges from 0x000000 to 0xFFFFFF. For example, **0xFF0000** indicates blue, and **0x0000FF** indicates red. |
| isOnTop | boolean | No | No | Indicates whether the watermark is pinned on top (**true**) or not (**false**). The default value is **false**. |
| scale | number | No | No | Scale. The value must be greater than **0** and less than or equal to **5**. The default value is **0**, indicating that there is no scaling. |
| rotation | number | No | No | Rotation. The default value is **0**, indicating that there is no rotation (0 degrees). |
| opacity | number | No | No | Opacity. The value ranges from 0 to 1. The default value is **0**, indicating full transparency. |
| horizontalAlignment | [BackgroundAlignment](#backgroundalignment) | No | No | Horizontal alignment. The default value is **0**, indicating vertical top. |
| horizontalSpace | number | No | No | Horizontal spacing, in inches (one inch equals 72 points). The value must be greater than or equal to **0**. The default value is **0**, indicating that there is no horizontal spacing. |
| verticalAlignment | [BackgroundAlignment](#backgroundalignment) | No | No | Vertical alignment. The default value is **0**, indicating vertical top. |
| verticalSpace | number | No | No | Vertical spacing, in inches (one inch equals 72 points). The value must be greater than or equal to **0**. The default value is **0**, indicating that there is no vertical spacing. |

#### constructor

constructor()

Creates a background object.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let backgroundInfo = new pdfService.BackgroundInfo();
```

#### PdfAction

Annotation link redirection, which is a parent class.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.1.0(18)

#### Attributes

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| type | [PdfActionType](#pdfactiontype) | No | No | Annotation link redirection type. |

#### constructor

constructor()

Creates an annotation link object.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.1.0(18)

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let pdfAction = new pdfService.PdfAction();
```

#### PdfActionGoTo

Page redirection, which is inherited from [PdfAction](#pdfaction).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.1.0(18)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| destInfo | [DestInfo](#destinfo) | No | No | Redirection information. |

#### PdfActionHyperlink

Hyperlink redirection, which is inherited from [PdfAction](#pdfaction).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.1.0(18)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| hyperlink | string | No | No | Hyperlink. |

#### PixelOptions

Parameter options for converting a PDF page to an image.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.1.0(18)

#### Attributes

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| isGray | boolean | No | Yes | Indicates whether to obtain only the gray image (**true**) or not (**false**). The default value is **true**. |
| drawAnnotations | boolean | No | Yes | Indicates whether to add annotations in the image (**true**) or not (**false**). The default value is **true**. |
| isTransparent | boolean | No | Yes | Indicates whether to obtain the transparent image (**true**) or not (**false**). The default value is **false**. |

#### constructor

constructor()

Creates an image parameter option object.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.1.0(18)

```
import { pdfService } from '@kit.PDFKit';

let pixelOptions = new pdfService.PixelOptions();
```

#### FontInfo

Font class.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

#### Attributes

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| fontPath | string | No | Yes | Font path. |
| fontName | string | No | Yes | Font name. |

#### constructor

constructor()

Creates a font object.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let fontInfo = new pdfService.FontInfo();
```

#### DestInfo

Bookmark redirection information.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

#### Attributes

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| fitMode | [FitMode](#fitmode) | No | No | Fit mode of the destination page. |
| pageIndex | number | No | No | Page index. The value must be greater than or equal to **0** and less than the total page count. The value **0** indicates the start page. |
| left | number | No | Yes | Distance between the left boundary of the view rectangle and the left of the page, in points (one inch equals 72 points). The value must be greater than or equal to **0**. The default value is **0**. This attribute is valid only when **FitMode** is set to **FIT_MODE_XYZ**. |
| top | number | No | Yes | Distance between the top boundary of the view rectangle and the top of the page, in points (one inch equals 72 points). The value must be greater than or equal to **0**. The default value is **0**. This attribute is valid only when **FitMode** is set to **FIT_MODE_XYZ** or **FIT_MODE_VERTICAL**. |
| right | number | No | Yes | Distance between the right boundary of the view rectangle and the right of the page, in points (one inch equals 72 points). The value must be greater than or equal to **0**. The default value is **0**. This attribute is valid only when **FitMode** is set to **FIT_MODE_RECT**. |
| bottom | number | No | Yes | Distance between the bottom boundary of the view rectangle and the bottom of the page, in points (one inch equals 72 points). The value must be greater than or equal to **0**. The default value is **0**. This attribute is valid only when **FitMode** is set to **FIT_MODE_RECT**. |
| zoom | number | No | Yes | Zoom ratio. The value **1** indicates 100%. The value must be greater than **0** and less than or equal to **5**. The default value is **1**. This attribute is valid only when **FitMode** is set to **FIT_MODE_XYZ**. |

#### constructor

constructor()

Creates a bookmark redirection object.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Example:**

```
import { pdfService } from '@kit.PDFKit';

let destInfo = new pdfService.DestInfo();
```

#### TextStyle

Text style.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| fontInfo | [FontInfo](#fontinfo) | No | Yes | Font information. The default font is HarmonyOS_Sans. |
| textSize | number | No | Yes | Font size. The value must be greater than **0**. The default value is **20**. The unit is point (one inch equals 72 points). |
| textColor | number | No | Yes | Text color in BGR format. The value ranges from 0x000000 to 0xFFFFFF. The default value is **0x000000**. For example, **0xFF0000** indicates blue, and **0x0000FF** indicates red. |
| isBold | boolean | No | Yes | Indicates whether the text is in bold (**true**) or not (**false**). The default value is **false**. |
| isItalic | boolean | No | Yes | Indicates whether the text is in italics (**true**) or not (**false**). The default value is **false**. |
| isUnderline | boolean | No | Yes | Indicates whether there is an underline (**true**) or not (**false**). The default value is **false**. |
| isStrikethrough | boolean | No | Yes | Indicates whether there is a strikethrough (**true**) or not (**false**). The default value is **false**. |

#### BorderStyle

Border style enum.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| NONE | 0 | No border. |
| SOLID | 1 | Solid border. |
| BEVELED | 2 | Beveled border. |
| INSET | 3 | Inserted border. |
| UNDERLINE | 4 | Underline border. |
| DASH | 5 | Dashed border. |

#### AnnotationFlag

Annotation flag enum.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| INVISIBLE | 1 | Invisible. |
| HIDDEN | 2 | Hidden. |
| PRINTED | 4 | Annotation. |

#### TextAnnotationState

Text annotation status enum.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| UNMARKED | 0 | Marked by users. |
| MARKED | 1 | Not marked by users (default value). |

#### HighlightMode

Text highlight mode enum.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| HIGHLIGHT_INVERT | 1 | Invert the color in the annotation area. |
| HIGHLIGHT_OUTLINE | 2 | Display the border outline of the annotation. |
| HIGHLIGHT_PUSH | 3 | Overlay the annotation appearance on the page content. |
| HIGHLIGHT_TOGGLE | 4 | Switch the display status. It is used only for form controls. |

#### AlignmentType

Text alignment type enum.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| LEFT | 0 | Distance to the left edge of the page. |
| MIDDLE | 1 | Distance to the center line of the page. |
| RIGHT | 2 | Distance to the right edge of the page. |

#### LineEndStyle

End point line style enum.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| STYLE_NONE | 0 | Default style. |
| STYLE_SQUARE | 1 | Square style. |
| STYLE_CIRCLE | 2 | Eclipse style. |
| STYLE_DIAMOND | 3 | Diamond style. |
| STYLE_OPEN_ARROW | 4 | Open arrow style. |
| STYLE_CLOSED_ARROW | 5 | Closed arrow style. |
| STYLE_BUTT | 6 | Butt style. |
| STYLE_R_OPEN_ARROW | 7 | Right open arrow style. |
| STYLE_R_CLOSED_ARROW | 8 | Right closed arrow style. |
| STYLE_SLASH | 9 | Slash style. |

#### ParseResult

Parse result enum.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| PARSE_SUCCESS | 0 | Parsed successfully. |
| PARSE_ERROR_FILE | 1 | File error. |
| PARSE_ERROR_FORMAT | 2 | Incorrect format. |
| PARSE_ERROR_PASSWORD | 3 | Incorrect password. |
| PARSE_ERROR_HANDLER | 4 | An error occurred during program processing. |
| PARSE_ERROR_CERT | 5 | Certificate error. |

#### PageLayout

Page layout display mode enum.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| LAYOUT_SINGLE | 1 | Single-page. |
| LAYOUT_DOUBLE | 2 | Double-page. |

#### PageFit

Page fit mode enum.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| FIT_NONE | 0 | Actual size. |
| FIT_PAGE | 1 | Zooming in or out by page. |
| FIT_WIDTH | 2 | Zooming in or out by width. |
| FIT_HEIGHT | 3 | Zooming in or out by height. |

#### RotationAngle

Rotation angle enum.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| ANGLE_0 | 0 | 0 degrees. |
| ANGLE_90 | 90 | 90 degrees. |
| ANGLE_180 | 180 | 180 degrees. |
| ANGLE_270 | 270 | 270 degrees. |

#### ImageFormat

Image format enum.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| PNG | 0 | PNG format. |
| BMP | 1 | BMP format. |
| JPEG | 2 | JPEG format. |

#### AnnotationType

Annotation type enum.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| UNKNOWN | 0 | Unknown text. |
| TEXT | 1 | Text. |
| LINK | 2 | Link. |
| FREETEXT | 3 | Free text. |
| LINE | 4 | Line. |
| SQUARE | 5 | Square, including rectangle. |
| OVAL | 6 | Oval, including circle. |
| POLYGON | 7 | Polygon. |
| POLYLINE | 8 | Polyline. |
| HIGHLIGHT | 9 | Highlight. |
| UNDERLINE | 10 | Underline. |
| STRIKETHROUGH | 12 | Strikethrough. |
| STAMP | 13 | Stamp. |
| INK | 15 | Ink. |
| POPUP | 16 | Pop-up window. |

#### BoxType

Page box enum.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| BOX_MEDIA | 0 | Boundary of the physical medium for displaying or printing the page. |
| BOX_CROP | 1 | Visible area in the default user space. |
| BOX_BLEED | 2 | Bleed area, which is the part that exceeds the trim box to prevent white borders after trimming. |
| BOX_TRIM | 3 | Expected dimensions of the trimmed page. |
| BOX_ART | 4 | Core content area of the page, excluding auxiliary information such as the header and footer. |

#### GraphicsObjectType

Graphics object type enum.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| OBJECT_TEXT | 1 | Text object. |
| OBJECT_PATH | 2 | Path object, including lines and shapes. |
| OBJECT_IMAGE | 3 | Image object. |
| OBJECT_SHADING | 4 | Shading object, including gradient and other fill effects. |
| OBJECT_FORM | 5 | Form object, which is a reusable content group. |

#### CharsetType

Character set object type enum.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| PDF_FONT_CID_FONT_CHARSET | 0x100000 | CID character set, which is used for multi-byte characters such as Chinese, Japanese, and Korean. |
| PDF_FONT_ANSI_CHARSET | 0 | ANSI character set, which is used for Western European characters. |
| PDF_FONT_DEFAULT_CHARSET | 1 | Default character set. |
| PDF_FONT_SYMBOL_CHARSET | 2 | Symbol character set. |
| PDF_FONT_SHIFT_JIS_CHARSET | 128 | Shift JIS character set, which is used for Japanese characters. |
| PDF_FONT_HANGUL_CHARSET | 129 | Korean character set. |
| PDF_FONT_GB2312_CHARSET | 134 | GB2312 character set, which is used for simplified Chinese characters. |
| PDF_FONT_CHINESE_BIG5_CHARSET | 136 | BIG5 character set, which is used for traditional Chinese characters. |
| PDF_FONT_THAI_CHARSET | 222 | Thai character set. |
| PDF_FONT_EAST_EUROPE_CHARSET | 238 | East European character set. |
| PDF_FONT_RUSSIAN_CHARSET | 204 | Russian character set, consisting of Cyrillic letters. |
| PDF_FONT_GREEK_CHARSET | 161 | Greek character set. |
| PDF_FONT_TURKISH_CHARSET | 162 | Turkish character set. |
| PDF_FONT_VIETNAMESE_CHARSET | 163 | Vietnamese character set. |
| PDF_FONT_HEBREW_CHARSET | 177 | Hebrew character set. |
| PDF_FONT_ARABIC_CHARSET | 178 | Arabic character set. |
| PDF_FONT_BALTIC_CHARSET | 186 | Baltic character set. |

#### FitMode

Page fit mode enum.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| FIT_MODE_XYZ | 1 | Zooms in or out on the page based on the zoom ratio from the point in the upper left corner of the page. |
| FIT_MODE_HORIZONTAL | 2 | Fits the page to the entire page width in the window. |
| FIT_MODE_VERTICAL | 3 | Fits the page to the entire page height in the window. |
| FIT_MODE_RECT | 4 | Fits the page to the page rectangle within the window. |

#### WatermarkType

Page watermark type enum.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| WATERMARK_TEXT | 1 | Text watermark. |
| WATERMARK_IMAGE | 2 | Image watermark. |

#### WatermarkAlignment

Watermark alignment type enum.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| WATERMARK_ALIGNMENT_TOP | 0 | Vertical top. |
| WATERMARK_ALIGNMENT_VCENTER | 1 | Vertical center. |
| WATERMARK_ALIGNMENT_BOTTOM | 2 | Vertical bottom. |
| WATERMARK_ALIGNMENT_LEFT | 3 | Horizontally left. |
| WATERMARK_ALIGNMENT_HCENTER | 4 | Horizontally centered. |
| WATERMARK_ALIGNMENT_RIGHT | 5 | Horizontally right. |

#### BackgroundAlignment

Background alignment type enum.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| BACKGROUND_ALIGNMENT_TOP | 0 | Vertical top. |
| BACKGROUND_ALIGNMENT_VCENTER | 1 | Vertical center. |
| BACKGROUND_ALIGNMENT_BOTTOM | 2 | Vertical bottom. |
| BACKGROUND_ALIGNMENT_LEFT | 3 | Horizontally left. |
| BACKGROUND_ALIGNMENT_HCENTER | 4 | Horizontally centered. |
| BACKGROUND_ALIGNMENT_RIGHT | 5 | Horizontally right. |

#### PdfActionType

Link redirection type.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.1.0(18)

| Name | Value | Description |
| --- | --- | --- |
| UNKNOWN | 0 | Unknown. |
| GOTO | 1 | In-document redirection link. |
| HYPERLINK | 2 | Hyperlink. |
