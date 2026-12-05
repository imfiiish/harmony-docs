---
title: "pdfViewManager (PDF Preview)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfviewmanage
fileName: pdf-arkts-pdfviewmanage
lang: en
section: "Guides and API references > API references > Application Services > PDF Kit > ArkTS APIs"
updated: "2026-12-02 11:54:57"
---
# pdfViewManager (PDF Preview)

This module provides the unified PDF preview capability for apps.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

#### Modules to Import

```
import { pdfViewManager } from '@kit.PDFKit';
```

#### PdfController

PDF document controller class.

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
import { pdfViewManager } from '@kit.PDFKit';

let pdfController = new pdfViewManager.PdfController();
```

#### setViewOffset

setViewOffset(offsetX: number, offsetY: number, refreshView: boolean): void

Sets the X and Y coordinate offsets of the visible area.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| offsetX | number | Yes | X-coordinate offset. The value ranges from 0 to 1, indicating a relative offset of 0% to 100% of the total width. For example, if the total width is 1,000 px, set this parameter to **0.5** for a 500 px offset. |
| offsetY | number | Yes | Y-coordinate offset. The value ranges from 0 to 1, indicating a relative offset of 0% to 100% of the total height. For example, if the total height is 1,000 px, set this parameter to **0.5** for a 500 px offset. |
| refreshView | boolean | Yes | Indicates whether to refresh the visible area (**true**: the page is clear during scrolling) or not (**false**: the page is blurry during scrolling). |

**Example:**

```
import { pdfViewManager, pdfService } from '@kit.PDFKit';

let context = this.getUIContext().getHostContext() as Context;
let dir = context.filesDir;
let filePath = dir + `/input.pdf`;
let pdfController = new pdfViewManager.PdfController();
let loadResult: pdfService.ParseResult = await pdfController.loadDocument(filePath);
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  pdfController.setViewOffset(0.5, 0.5, true);
}
```

#### getPagePixelMap

getPagePixelMap(pageIndex: number, isSync?: boolean): Promise<image.PixelMap>

Obtains the thumbnail of the corresponding PDF page. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| pageIndex | number | Yes | Page index. The value **0** indicates the start page. |
| isSync | boolean | No | Indicates whether to obtain the thumbnail of the PDF page (**true**) or not (**false**). The default value is **false**. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<[image.PixelMap](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-pixelmap)> | Promise used to return the **image.PixelMap** type. |

**Example:**

```
import { pdfViewManager, pdfService } from '@kit.PDFKit';

let context = this.getUIContext().getHostContext() as Context;
let dir = context.filesDir;
let filePath = dir + `/input.pdf`;
let pdfController = new pdfViewManager.PdfController();
let loadResult: pdfService.ParseResult = await pdfController.loadDocument(filePath);
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let image = await pdfController.getPagePixelMap(0, true);
}
```

#### registerScrollListener

registerScrollListener(listener: Callback<ScrollParam>): void

Registers a scrolling listener.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| listener | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#callback)<[ScrollParam](#scrollparam)> | Yes | Listens for page scrolling. The listener returns **ScrollParam** data. |

**Example:**

```
import { pdfViewManager } from '@kit.PDFKit';

let pdfController = new pdfViewManager.PdfController();
pdfController.registerScrollListener((scrollParam: pdfViewManager.ScrollParam) => { });
```

#### enablePageDrag

enablePageDrag(verticalEnabled: boolean, horizontalEnabled: boolean): void

Sets whether the page supports dragging.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| verticalEnabled | boolean | Yes | Indicates whether the page can be dragged vertically along the Y axis (**true**) or not (**false**). |
| horizontalEnabled | boolean | Yes | Indicates whether the page can be dragged horizontally along the X axis (**true**) or not (**false**). |

**Example:**

```
import { pdfViewManager, pdfService } from '@kit.PDFKit';

let context = this.getUIContext().getHostContext() as Context;
let dir = context.filesDir;
let filePath = dir + `/input.pdf`;
let pdfController = new pdfViewManager.PdfController();
let loadResult: pdfService.ParseResult = await pdfController.loadDocument(filePath);
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  pdfController.enablePageDrag(true, true);
}
```

#### loadDocument

loadDocument(path: string, password?: string, initPageIndex?: number, onProgress?: Callback<number>): Promise<pdfService.ParseResult>

Loads a file and displays it on a specified page. This API uses a promise to return the result. Repeated **loadDocument** calls are not supported. Before any subsequent call, you must use **releaseDocument** to release the loaded document. This ensures that resources are properly released and prevents potential conflicts or exceptions.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Document path. |
| password | string | No | Password. The value contains a maximum of 512 bytes and supports only ASCII characters (within 127 bytes). The default value is an empty string. |
| initPageIndex | number | No | Index of the initial page of the document to be opened. The value **0** indicates the initial page. The default value is **0**. |
| onProgress | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#callback)<number> | No | Callback for the document loading progress, which returns data of the number type. After this parameter is passed, the document loading progress is returned. If this parameter is not passed, no document loading progress will be returned. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<pdfService.[ParseResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#parseresult)> | Promise used to return data of the **ParseResult** type. |

**Example:**

```
import { pdfViewManager, pdfService } from '@kit.PDFKit';

let pdfController = new pdfViewManager.PdfController();
let context = this.getUIContext().getHostContext() as Context;
let dir = context.filesDir;
let tempFilePath = dir + '/test.pdf';
let loadResult: pdfService.ParseResult = await pdfController.loadDocument(tempFilePath);
```

#### releaseDocument

releaseDocument(): void

Releases loaded files.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Example:**

```
import { pdfViewManager, pdfService } from '@kit.PDFKit';

let pdfController = new pdfViewManager.PdfController();
let context = this.getUIContext().getHostContext() as Context;
let dir = context.filesDir;
let tempFilePath = dir + '/test.pdf';
let loadResult: pdfService.ParseResult = await pdfController.loadDocument(tempFilePath);
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  pdfController.releaseDocument();
}
```

#### setHighlightRects

setHighlightRects(rectArray: Array<PageRects>, color?: number): void

Sets a highlighted rectangular area at the UI layer using the PDF page's lower left corner (0,0) as the origin, measured in PDF points and extending upward.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| rectArray | Array<[PageRects](#pagerects)> | Yes | Rectangular area of a highlighted block on the page. The minimum value of **left** and **right** for the rectangular area is **0**, and their maximum value is the width of the PDF page. The minimum value of **top** and **bottom** is **0**, and their maximum value is the height of the PDF page. |
| color | number | No | Highlight color (ARGB). The value ranges from 0x00000000 to 0xFFFFFFFF. The default value is **0x00000000**. |

**Example:**

```
import { pdfViewManager, pdfService } from '@kit.PDFKit'

let context = this.getUIContext().getHostContext() as Context;
let dir = context.filesDir;
let filePath = dir + `/input.pdf`;
let pdfController = new pdfViewManager.PdfController();
let loadResult: pdfService.ParseResult = await pdfController.loadDocument(filePath);
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  const highlightArray = new Array<pdfViewManager.PageRects>();
  const rectArray = new Array<pdfService.PdfRect>();
  const rect1: pdfService.PdfRect = { left: 20, top: 0, right: 120, bottom: 300 };
  rectArray.push(rect1);
  highlightArray.push(new pdfViewManager.PageRects(0, rectArray));
  pdfController.setHighlightRects(highlightArray, 0xAA666666);
}
```

#### setHighlightText

setHighlightText(pageIndex: number, textArray: string[], color: number): void

Highlights the selected text. Calling this API will interrupt the [searchKey](#searchkey) execution.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| pageIndex | number | Yes | Page index. The value **0** indicates the start page. |
| textArray | string[] | Yes | Selected text. |
| color | number | Yes | Highlight color (ARGB). The value ranges from 0x00000000 to 0xFFFFFFFF. |

**Example:**

```
import { pdfViewManager, pdfService } from '@kit.PDFKit';

let context = this.getUIContext().getHostContext() as Context;
let dir = context.filesDir;
let filePath = dir + `/input.pdf`;
let pdfController = new pdfViewManager.PdfController();
let loadResult: pdfService.ParseResult = await pdfController.loadDocument(filePath);
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  pdfController.setHighlightText(1, ['1111', 'aaaa'], 0x66666666);
}
```

#### setPageZoom

setPageZoom(zoom: number): void

Sets the zoom ratio. When this function is used, the page adaptation mode is changed to **PageFit.FIT_NONE**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| zoom | number | Yes | Zoom ratio (from **0.1** to **10**). (If the value is greater than 10, the value **10** is used. If the value is less than 0.1, the value **0.1** is used.) |

**Example:**

```
import { pdfViewManager, pdfService } from '@kit.PDFKit';

let context = this.getUIContext().getHostContext() as Context;
let dir = context.filesDir;
let filePath = dir + `/input.pdf`;
let pdfController = new pdfViewManager.PdfController();
let loadResult: pdfService.ParseResult = await pdfController.loadDocument(filePath);
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  pdfController.setPageZoom(2);
}
```

#### getPageZoom

getPageZoom(): number

Obtains the zoom ratio.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| number | Zoom ratio (from **0.1** to **10**). |

**Example:**

```
import { pdfViewManager, pdfService } from '@kit.PDFKit';

let context = this.getUIContext().getHostContext() as Context;
let dir = context.filesDir;
let filePath = dir + `/input.pdf`;
let pdfController = new pdfViewManager.PdfController();
let loadResult: pdfService.ParseResult = await pdfController.loadDocument(filePath);
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let pageZoom = pdfController.getPageZoom();
}
```

#### setMaxZoom

setMaxZoom(maxZoom: number): boolean

Sets the maximum zoom ratio.

The priority of **PageFit** is higher than that of **Zoom**. When both of them are set, the **PageFit** setting takes precedence.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 6.1.0(23)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| maxZoom | number | Yes | Maximum zoom ratio (from **0.1** to **10**). The value can contain a maximum of two decimal places. |

**Returns:**

| Type | Description |
| --- | --- |
| boolean | Whether the setting is successful (**true**) or not (**false**). If the value of **maxZoom** is less than the current minimum zoom ratio, out of the range of 0.1 to 10, or empty, **false** is returned. |

**Example:**

```
import { pdfViewManager, pdfService } from '@kit.PDFKit';
import { common } from '@kit.AbilityKit';
@Entry
@Component
struct PdfPage {
  private pdfController: pdfViewManager.PdfController = new pdfViewManager.PdfController();
  async aboutToAppear() {
    let context = this.getUIContext().getHostContext() as common.UIAbilityContext;
    let dir = context.filesDir;
    let filePath = dir + `/input.pdf`;
    let loadResult: pdfService.ParseResult = await this.pdfController.loadDocument(filePath);
    if (loadResult !== undefined && pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
      this.pdfController.setMaxZoom(10);
    }
  }
  build() {
    Column() {
      // Component.
    }
  }
}
```

#### getMaxZoom

getMaxZoom(): number

Obtains the maximum zoom ratio.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 6.1.0(23)

**Returns:**

| Type | Description |
| --- | --- |
| number | Maximum zoom ratio (from **0.1** to **10**). The value can contain a maximum of two decimal places. |

**Example:**

```
import { pdfViewManager, pdfService } from '@kit.PDFKit';
import { common } from '@kit.AbilityKit';
@Entry
@Component
struct PdfPage {
  private pdfController: pdfViewManager.PdfController = new pdfViewManager.PdfController();
  async aboutToAppear() {
    let context = this.getUIContext().getHostContext() as common.UIAbilityContext;
    let dir = context.filesDir;
    let filePath = dir + `/input.pdf`;
    let loadResult: pdfService.ParseResult = await this.pdfController.loadDocument(filePath);
    if (loadResult !== undefined && pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
      this.pdfController.getMaxZoom();
    }
  }
  build() {
    Column() {
      // Component.
    }
  }
}
```

#### setMinZoom

setMinZoom(minZoom: number): boolean

Sets the minimum zoom ratio.

The priority of **PageFit** is higher than that of **Zoom**. When both of them are set, the **PageFit** setting takes precedence.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 6.1.0(23)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| minZoom | number | Yes | Minimum zoom ratio (from **0.1** to **10**). The value can contain a maximum of two decimal places. |

**Returns:**

| Type | Description |
| --- | --- |
| boolean | Whether the setting is successful (**true**) or not (**false**). If the value of **minZoom** is greater than the current maximum zoom ratio, out of the range of 0.1 to 10, or empty, **false** is returned. |

**Example:**

```
import { pdfViewManager, pdfService } from '@kit.PDFKit';
import { common } from '@kit.AbilityKit';
@Entry
@Component
struct PdfPage {
  private pdfController: pdfViewManager.PdfController = new pdfViewManager.PdfController();
  async aboutToAppear() {
    let context = this.getUIContext().getHostContext() as common.UIAbilityContext;
    let dir = context.filesDir;
    let filePath = dir + `/input.pdf`;
    let loadResult: pdfService.ParseResult = await this.pdfController.loadDocument(filePath);
    if (loadResult !== undefined && pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
      this.pdfController.setMinZoom(0.1);
    }
  }
  build() {
    Column() {
      // Component.
    }
  }
}
```

#### getMinZoom

getMinZoom(): number

Obtains the minimum zoom ratio.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 6.1.0(23)

**Returns:**

| Type | Description |
| --- | --- |
| number | Minimum zoom ratio (from **0.1** to **10**). The value can contain a maximum of two decimal places. |

**Example:**

```
import { pdfViewManager, pdfService } from '@kit.PDFKit';
import { common } from '@kit.AbilityKit';
@Entry
@Component
struct PdfPage {
  private pdfController: pdfViewManager.PdfController = new pdfViewManager.PdfController();
  async aboutToAppear() {
    let context = this.getUIContext().getHostContext() as common.UIAbilityContext;
    let dir = context.filesDir;
    let filePath = dir + `/input.pdf`;
    let loadResult: pdfService.ParseResult = await this.pdfController.loadDocument(filePath);
    if (loadResult !== undefined && pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
      this.pdfController.getMinZoom();
    }
  }
  build() {
    Column() {
      // Component.
    }
  }
}
```

#### setPageLayout

setPageLayout(columnCount: pdfService.PageLayout): void

Sets the page layout mode. The options are **1** (single-page) and **2** (double-page).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| columnCount | pdfService.[PageLayout](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#pagelayout) | Yes | Page layout mode. The options are **1** (single-page) and **2** (double-page). |

**Example:**

```
import { pdfService, pdfViewManager } from '@kit.PDFKit';

let context = this.getUIContext().getHostContext() as Context;
let dir = context.filesDir;
let filePath = dir + `/input.pdf`;
let pdfController = new pdfViewManager.PdfController();
let loadResult: pdfService.ParseResult = await pdfController.loadDocument(filePath);
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  pdfController.setPageLayout(pdfService.PageLayout.LAYOUT_SINGLE);
}
```

#### getPageLayout

getPageLayout(): pdfService.PageLayout

Obtains the page layout mode.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| pdfService.[PageLayout](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#pagelayout) | Page layout mode. The options are **1** (single-page) and **2** (double-page). |

**Example:**

```
import { pdfService, pdfViewManager } from '@kit.PDFKit';

let context = this.getUIContext().getHostContext() as Context;
let dir = context.filesDir;
let filePath = dir + `/input.pdf`;
let pdfController = new pdfViewManager.PdfController();
let loadResult: pdfService.ParseResult = await pdfController.loadDocument(filePath);
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let pageLayout: pdfService.PageLayout = pdfController.getPageLayout();
}
```

#### setPageContinuous

setPageContinuous(isContinuous: boolean): void

Sets whether the page is scrolled continuously. Only vertical scrolling is supported.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| isContinuous | boolean | Yes | Indicates whether the scrolling is continuous (**true**) or not (**false**). |

**Example:**

```
import { pdfViewManager, pdfService } from '@kit.PDFKit';

let context = this.getUIContext().getHostContext() as Context;
let dir = context.filesDir;
let filePath = dir + `/input.pdf`;
let pdfController = new pdfViewManager.PdfController();
let loadResult: pdfService.ParseResult = await pdfController.loadDocument(filePath);
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  pdfController.setPageContinuous(true);
}
```

#### isPageContinuous

isPageContinuous(): boolean

Checks whether the page is scrolled continuously. Only vertical scrolling is supported.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| boolean | Whether the scrolling is continuous (**true**) or not (**false**). |

**Example:**

```
import { pdfViewManager, pdfService } from '@kit.PDFKit';

let context = this.getUIContext().getHostContext() as Context;
let dir = context.filesDir;
let filePath = dir + `/input.pdf`;
let pdfController = new pdfViewManager.PdfController();
let loadResult: pdfService.ParseResult = await pdfController.loadDocument(filePath);
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let pageContinuous: boolean = pdfController.isPageContinuous();
}
```

#### setPageFit

setPageFit(pageFit: pdfService.PageFit): void

Sets the page fit mode.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| pageFit | pdfService.[PageFit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#pagefit) | Yes | Page fit mode. |

**Example:**

```
import { pdfService, pdfViewManager } from '@kit.PDFKit';

let context = this.getUIContext().getHostContext() as Context;
let dir = context.filesDir;
let filePath = dir + `/input.pdf`;
let pdfController = new pdfViewManager.PdfController();
let loadResult: pdfService.ParseResult = await pdfController.loadDocument(filePath);
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  pdfController.setPageFit(pdfService.PageFit.FIT_NONE);
}
```

#### getPageFit

getPageFit(): pdfService.PageFit

Obtains the page fit mode.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| pdfService.[PageFit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#pagefit) | Page fit mode. |

**Example:**

```
import { pdfService, pdfViewManager } from '@kit.PDFKit';

let context = this.getUIContext().getHostContext() as Context;
let dir = context.filesDir;
let filePath = dir + `/input.pdf`;
let pdfController = new pdfViewManager.PdfController();
let loadResult: pdfService.ParseResult = await pdfController.loadDocument(filePath);
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let pageFitMode: pdfService.PageFit = pdfController.getPageFit();
}
```

#### setPageSpacing

setPageSpacing(horizontal: number, vertical?: number): void

Sets the line spacing and column spacing between pages.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| horizontal | number | Yes | Spacing between the left and right pages in double-page mode, in px. The value is greater than or equal to **0**. |
| vertical | number | No | Spacing between the upper and lower pages when the page is scrolled continuously, in px. The value is greater than or equal to **0**. The default value is **10**. |

**Example:**

```
import { pdfViewManager, pdfService } from '@kit.PDFKit';

let context = this.getUIContext().getHostContext() as Context;
let dir = context.filesDir;
let filePath = dir + `/input.pdf`;
let pdfController = new pdfViewManager.PdfController();
let loadResult: pdfService.ParseResult = await pdfController.loadDocument(filePath);
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  pdfController.setPageSpacing(20, 20);
}
```

#### getPageHorizontalSpacing

getPageHorizontalSpacing(): number

Obtains the spacing between the left and right pages in double-page mode.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| number | Spacing between the left and right pages, in pixels. |

**Example:**

```
import { pdfViewManager, pdfService } from '@kit.PDFKit';

let context = this.getUIContext().getHostContext() as Context;
let dir = context.filesDir;
let filePath = dir + `/input.pdf`;
let pdfController = new pdfViewManager.PdfController();
let loadResult: pdfService.ParseResult = await pdfController.loadDocument(filePath);
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let horSpacing = pdfController.getPageHorizontalSpacing();
}
```

#### getPageVerticalSpacing

getPageVerticalSpacing(): number

Obtains the spacing between the upper and lower pages.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| number | Spacing between the upper and lower pages, in pixels. |

**Example:**

```
import { pdfViewManager, pdfService } from '@kit.PDFKit';

let context = this.getUIContext().getHostContext() as Context;
let dir = context.filesDir;
let filePath = dir + `/input.pdf`;
let pdfController = new pdfViewManager.PdfController();
let loadResult: pdfService.ParseResult = await pdfController.loadDocument(filePath);
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let verSpacing = pdfController.getPageVerticalSpacing();
}
```

#### getPageCount

getPageCount(): number

Obtains the total page count of a PDF file.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| number | Total page count. The value is greater than or equal to **0**. |

**Example:**

```
import { pdfViewManager, pdfService } from '@kit.PDFKit';

let context = this.getUIContext().getHostContext() as Context;
let dir = context.filesDir;
let filePath = dir + `/input.pdf`;
let pdfController = new pdfViewManager.PdfController();
let loadResult: pdfService.ParseResult = await pdfController.loadDocument(filePath);
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let pageCount = pdfController.getPageCount();
}
```

#### getPageIndex

getPageIndex(): number

Obtains the index of the current PDF page.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| number | Page index. |

**Example:**

```
import { pdfViewManager, pdfService } from '@kit.PDFKit';

let context = this.getUIContext().getHostContext() as Context;
let dir = context.filesDir;
let filePath = dir + `/input.pdf`;
let pdfController = new pdfViewManager.PdfController();
let loadResult: pdfService.ParseResult = await pdfController.loadDocument(filePath);
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let pageIndex = pdfController.getPageIndex();
}
```

#### goToPage

goToPage(pageIndex: number): void

Redirects to a specified page.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| pageIndex | number | Yes | Index of a specified page, which is smaller than the total page count. The value **0** indicates the start page. |

**Example:**

```
import { pdfViewManager, pdfService } from '@kit.PDFKit';

let context = this.getUIContext().getHostContext() as Context;
let dir = context.filesDir;
let filePath = dir + `/input.pdf`;
let pdfController = new pdfViewManager.PdfController();
let loadResult: pdfService.ParseResult = await pdfController.loadDocument(filePath);
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  pdfController.goToPage(1);
}
```

#### setPageRotation

setPageRotation(pageIndex: number, angle: pdfService.RotationAngle): void

Sets the rotation angle of a specified page in the **PdfView** component. The rotation angle is a fixed value in the counterclockwise direction. The options are 0, 90, 180, and 270 degrees.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| pageIndex | number | Yes | Index of a specified page, which is smaller than the total page count. The value **0** indicates the start page. |
| angle | pdfService.[RotationAngle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#rotationangle) | Yes | Rotation angle of a specified page. |

**Example:**

```
import { pdfService, pdfViewManager } from '@kit.PDFKit';

let context = this.getUIContext().getHostContext() as Context;
let dir = context.filesDir;
let filePath = dir + `/input.pdf`;
let pdfController = new pdfViewManager.PdfController();
let loadResult: pdfService.ParseResult = await pdfController.loadDocument(filePath);
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  pdfController.setPageRotation(1, pdfService.RotationAngle.ANGLE_90);
}
```

#### getPageRotation

getPageRotation(pageIndex: number): pdfService.RotationAngle

Obtains the rotation degree of a specified page. The options are 0, 90, 180, and 270 degrees.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| pageIndex | number | Yes | Index of a specified page, which is smaller than the total page count. The value **0** indicates the start page. |

**Returns:**

| Type | Description |
| --- | --- |
| pdfService.[RotationAngle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#rotationangle) | Rotation angle of a specified page. |

**Example:**

```
import { pdfService, pdfViewManager } from '@kit.PDFKit';

let context = this.getUIContext().getHostContext() as Context;
let dir = context.filesDir;
let filePath = dir + `/input.pdf`;
let pdfController = new pdfViewManager.PdfController();
let loadResult: pdfService.ParseResult = await pdfController.loadDocument(filePath);
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let pageIndex: pdfService.RotationAngle = pdfController.getPageRotation(1);
}
```

#### enableAnnotation

enableAnnotation(annotationType: SupportedAnnotationType, color?: number): void

Switches between common operations and adds annotations. Currently, the highlight, underline, and strikethrough are supported.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| annotationType | [SupportedAnnotationType](#supportedannotationtype) | Yes | Supported annotation types. |
| color | number | No | Color (ARGB). The value ranges from 0x00000000 to 0xFFFFFFFF. The default value is **0xFFFFFFFF**. |

**Example:**

```
import { pdfViewManager, pdfService } from '@kit.PDFKit';

let context = this.getUIContext().getHostContext() as Context;
let dir = context.filesDir;
let filePath = dir + `/input.pdf`;
let pdfController = new pdfViewManager.PdfController();
let loadResult: pdfService.ParseResult = await pdfController.loadDocument(filePath);
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  pdfController.enableAnnotation(pdfViewManager.SupportedAnnotationType.STRIKETHROUGH, 0xAAEEEEEE);
}
```

#### addMarkupAnnotation

addMarkupAnnotation(annotationType: SupportedAnnotationType, selectedRects: Array<SelectedRects>, color: number): void

Adds a text annotation at the PDF annotation layer using the PDFView's upper left corner (0,0) as the origin, measured in pixels and extending downward. After a text annotation is added successfully, the [registerAnnotationSelectedListener](#registerannotationselectedlistener) callback is used to highlight the text annotation.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| annotationType | [SupportedAnnotationType](#supportedannotationtype) | Yes | Annotation type. |
| selectedRects | Array<[SelectedRects](#selectedrects)> | Yes | Highlighted rectangular area. |
| color | number | Yes | Color (ARGB). The value ranges from 0x00000000 to 0xFFFFFFFF. |

**Example:**

```
import { pdfService, pdfViewManager } from '@kit.PDFKit';

let context = this.getUIContext().getHostContext() as Context;
let dir = context.filesDir;
let filePath = dir + `/input.pdf`;
let pdfController = new pdfViewManager.PdfController();
let loadResult: pdfService.ParseResult = await pdfController.loadDocument(filePath);
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let rectArray: Array<pdfService.PdfRect> = [{ left: 5, top: 5, right: 250, bottom: 250}];
  let selectedRects: Array<pdfViewManager.SelectedRects> = [new pdfViewManager.SelectedRects(0, rectArray, 0)];
  pdfController.addMarkupAnnotation(pdfViewManager.SupportedAnnotationType.UNDERLINE, selectedRects, 0xAA666666);
}
```

#### disableAnnotation

disableAnnotation(): void

Disables annotations.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Example:**

```
import { pdfViewManager, pdfService } from '@kit.PDFKit';

let context = this.getUIContext().getHostContext() as Context;
let dir = context.filesDir;
let filePath = dir + `/input.pdf`;
let pdfController = new pdfViewManager.PdfController();
let loadResult: pdfService.ParseResult = await pdfController.loadDocument(filePath);
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  pdfController.disableAnnotation();
}
```

#### deleteSelectedAnnotation

deleteSelectedAnnotation(annotationIndex: number, pageIndex: number): void

Deletes a selected annotation.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| annotationIndex | number | Yes | Annotation index, starting from 0. |
| pageIndex | number | Yes | Page index, starting from 0. |

**Example:**

```
import { pdfViewManager, pdfService } from '@kit.PDFKit';

let context = this.getUIContext().getHostContext() as Context;
let dir = context.filesDir;
let filePath = dir + `/input.pdf`;
let pdfController = new pdfViewManager.PdfController();
let loadResult: pdfService.ParseResult = await pdfController.loadDocument(filePath);
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  // Verify that there is an annotation on the first page.
  pdfController.deleteSelectedAnnotation(0, 0);
}
```

#### updateMarkupAnnotation

updateMarkupAnnotation(annotationIndex: number, pageIndex: number, color: number): void

Changes the annotation color.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| annotationIndex | number | Yes | Annotation index. |
| pageIndex | number | Yes | Page index. |
| color | number | Yes | Color (ARGB). The value ranges from 0x00000000 to 0xFFFFFFFF. |

**Example:**

```
import { pdfViewManager, pdfService } from '@kit.PDFKit';

let context = this.getUIContext().getHostContext() as Context;
let dir = context.filesDir;
let filePath = dir + `/input.pdf`;
let pdfController = new pdfViewManager.PdfController();
let loadResult: pdfService.ParseResult = await pdfController.loadDocument(filePath);
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  // Verify that there is an annotation on the first page.
  pdfController.updateMarkupAnnotation(0, 0, 0xAA000000);
}
```

#### enablePen

enablePen(style?: PenStyle): void

Enables the pen mode. After this mode is enabled, you can draw ink annotations by dragging with one finger.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 26.0.1

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| style | [PenStyle](#penstyle) | No | Pen style configuration. If this parameter is not passed, the default value is used. (The pen type is **DEFAULT**, the line color is black, the line width is 2, and the opacity is 1.0.) |

**Example:**

```
import { pdfViewManager, pdfService } from '@kit.PDFKit';

@Entry
@Component
struct PdfPage {
private pdfController: pdfViewManager.PdfController = new pdfViewManager.PdfController();

    build() {
        Column() {
            Button('Enable Default Pen')
                .onClick(() => {
                    this.pdfController.enablePen();
                })
            Button('Enable Custom Pen')
                .onClick(() => {
                    this.pdfController.enablePen({
                        type: pdfViewManager.PenType.DEFAULT,
                        lineColor: 0xFFFF0000,
                        lineWidth: 3,
                        opacity: 1.0
                    });
                })
        }
    }
}
```

#### disablePen

disablePen(): void

Disables the pen mode and restores to the browse mode.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 26.0.1

**Example:**

```
import { pdfViewManager } from '@kit.PDFKit';

@Entry
@Component
struct PdfPage {
private pdfController: pdfViewManager.PdfController = new pdfViewManager.PdfController();

    build() {
        Column() {
            Button('Disable Pen')
                .onClick(() => {
                    this.pdfController.disablePen();
                })
        }
    }
}
```

#### enableEraser

enableEraser(): void

Enables the eraser mode. After this mode is enabled, touching an ink annotation will delete the touched single stroke.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 26.0.1

**Example:**

```
import { pdfViewManager } from '@kit.PDFKit';

@Entry
@Component
struct PdfPage {
  private pdfController: pdfViewManager.PdfController = new pdfViewManager.PdfController();

  build() {
    Column() {
      Button('Enable Eraser')
        .onClick(() => {
          this.pdfController.enableEraser();
        })
    }
  }
}
```

#### disableEraser

disableEraser(): void

Disables the eraser mode and restores to the browse mode.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 26.0.1

**Example:**

```
import { pdfViewManager } from '@kit.PDFKit';

@Entry
@Component
struct PdfPage {
private pdfController: pdfViewManager.PdfController = new pdfViewManager.PdfController();

    build() {
        Column() {
            Button('Disable Eraser')
                .onClick(() => {
                    this.pdfController.disableEraser();
                })
        }
    }
}
```

#### changePenStyle

changePenStyle(style: PenStyle): void

Switches the pen style.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 26.0.1

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| style | [PenStyle](#penstyle) | Yes | Pen style configuration. |

**Example:**

```
import { pdfViewManager, pdfService } from '@kit.PDFKit';

@Entry
@Component
struct PdfPage {
private pdfController: pdfViewManager.PdfController = new pdfViewManager.PdfController();

    build() {
        Column() {
            Button ('Switch to Red Pen')
                .onClick(() => {
                    this.pdfController.changePenStyle({
                        type: pdfViewManager.PenType.DEFAULT,
                        lineColor: 0xFFFF0000,
                        lineWidth: 3,
                        opacity: 1.0
                    });
                })
        }
    }
}
```

#### setHighlightRectsWithColors

setHighlightRectsWithColors(highlightRects: Array<HighlightRect>): void

Sets the highlighted area. Different colors can be specified for different rectangular areas on the page. The overlapping area is overlaid based on the opacity. Each time this method is called, all previously set rectangular colors are cleared. An empty array is passed to clear the highlight effect.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 26.0.1

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| highlightRects | Array<[HighlightRect](#highlightrect)> | Yes | Array of highlighted rectangles. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-pdf).

| ID | Error Message |
| --- | --- |
| [1011302001](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-pdf#section1011302001-incorrect-page-number) | Invalid page number. |
| [1011302007](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-pdf#section1011302007-the-number-of-highlighted-rectangles-exceeds-the-upper-limit) | The number of HighlightRect exceeds the upper limit. |

**Example:**

```
import { pdfService, pdfViewManager, PdfView } from '@kit.PDFKit';

@Entry
@Component
struct Index {
  private context = this.getUIContext().getHostContext() as Context;
  private controller: pdfViewManager.PdfController = new pdfViewManager.PdfController();
  private filePath = this.context.resourceDir + '/input.pdf';

  aboutToAppear(): void {
    this.controller.loadDocument(this.filePath);
  }

  aboutToDisappear(): void {
    this.controller.releaseDocument();
  }

  build() {
    Column() {
      PdfView({
        controller: this.controller, // Bind the controller to the PdfView component.
        pageFit: pdfService.PageFit.FIT_WIDTH,
        showScroll: true
      })
        .width('100%')
        .layoutWeight(4)

      Row() {
        Button('Set Highlight').onClick(() => {
          try {
            const rect1: pdfService.PdfRect = {
              left: 0,
              top: 250,
              right: 400,
              bottom: 500
            };
            const rect2: pdfService.PdfRect = {
              left: 150,
              top: 250,
              right: 500,
              bottom: 500
            };
            const rect3: pdfService.PdfRect = {
              left: 50,
              top: 200,
              right: 400,
              bottom: 450
            };
            const hl41 = new pdfViewManager.HighlightRect(0, rect1, 0x80FF0000); // Semi-transparent red.
            const hl42 = new pdfViewManager.HighlightRect(1, rect2, 0x8000FF00); // Semi-transparent green.
            const hl43 = new pdfViewManager.HighlightRect(2, rect3, 0x800000FF); // Semi-transparent blue.
            this.controller.setHighlightRectsWithColors([hl41, hl42, hl43]);
          } catch (error) {
            console.error(`Failed to setHighlightRectsWithColors: ${error}`);
          }
        })
        Button('Clear Highlight').onClick(() => {
          this.controller.setHighlightRectsWithColors([]);
        })
      }
      .width('100%')
      .layoutWeight(1)
      .justifyContent(FlexAlign.SpaceEvenly)
    }
    .width('100%')
    .height('100%')
  }
}
```

#### saveDocument

saveDocument(path: string, onProgress?: Callback<number>): Promise<number>

Saves a PDF document. This API uses a promise to return the result.

The document cannot be read and written at the same time. If you want to replace the source document, create a temporary document as a transition. For details, see the following sample code.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Sandbox path of the document. |
| onProgress | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#callback)<number> | No | Callback for the document saving progress, which returns data of the number type. After this parameter is passed, the document saving progress is returned. If this parameter is not passed, no document saving progress will be returned. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<number> | Promise used to return a number. The value **1** indicates success, and **0** indicates failure. |

**Example:**

```
import { pdfService, pdfViewManager } from '@kit.PDFKit';
import { fileIo as fs } from '@kit.CoreFileKit';

// Upload the test file to the app sandbox path.
let context = this.getUIContext().getHostContext() as Context;
let dir = context.filesDir;
let tempDir = context.tempDir;
// Make sure that your app has the permission to read and write the source document in the path.
let filePath = dir + `/input.pdf`;
let tempFilePath = tempDir + `/temp${Math.random()}.pdf`;
fs.copyFileSync(filePath, tempFilePath);
let pdfController = new pdfViewManager.PdfController();
// Load the temporary file.
let loadResult = await pdfController.loadDocument(tempFilePath, '');
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  // Save the document by replacing the source document.
  let result = await pdfController.saveDocument(filePath);
}
pdfController.releaseDocument();
```

#### registerSelectedRectsChangedListener

registerSelectedRectsChangedListener(listener: Callback<Array<SelectedRects>>): void

Registers a listener for rectangle changes of the selected area.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| listener | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#callback)<Array<[SelectedRects](#selectedrects)>> | Yes | Listener for changes to the selected text window when it is dragged, which returns data of the **SelectedRects** type. |

**Example:**

```
import { pdfViewManager } from '@kit.PDFKit';

let pdfController = new pdfViewManager.PdfController();
pdfController.registerSelectedRectsChangedListener((pageRects: Array<pdfViewManager.SelectedRects>) => {});
```

#### registerPageFitChangedListener

registerPageFitChangedListener(listener: Callback<pdfService.PageFit>): void

Registers a listener for page fit mode changes.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| listener | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#callback)<pdfService.[PageFit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#pagefit)> | Yes | Listener for page fit mode changes, which returns data of the **PageFit** type. |

**Example:**

```
import { pdfViewManager, pdfService } from '@kit.PDFKit';

let pdfController = new pdfViewManager.PdfController();
pdfController.registerPageFitChangedListener((pageFit: pdfService.PageFit) => {});
```

#### registerPageChangedListener

registerPageChangedListener(listener: Callback<number>): void

Registers a listener for page index changes.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| listener | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#callback)<number> | Yes | Listener for page index changes, which returns page index data of the number type. |

**Example:**

```
import { pdfViewManager } from '@kit.PDFKit';

let pdfController = new pdfViewManager.PdfController();
pdfController.registerPageChangedListener((pageIndex: number) => {});
```

#### registerScaleChangedListener

registerScaleChangedListener(listener: Callback<number>): void

Registers a listener for page scaling changes.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| listener | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#callback)<number> | Yes | Listener for page scaling changes, which returns the scaling factor of the number type. |

**Example:**

```
import { pdfViewManager } from '@kit.PDFKit';

let pdfController = new pdfViewManager.PdfController();
pdfController.registerScaleChangedListener((scale: number) => {});
```

#### registerTextSelectedListener

registerTextSelectedListener(listener: Callback<TextSelectedParam>): void

Registers a listener for text selection.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| listener | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#callback)<[TextSelectedParam](#textselectedparam)> | Yes | Listener for text selection, which returns the selected text of the **TextSelectedParam** type. |

**Example:**

```
import { pdfViewManager } from '@kit.PDFKit';

let pdfController = new pdfViewManager.PdfController();
pdfController.registerTextSelectedListener((pageText: pdfViewManager.TextSelectedParam) => {});
```

#### registerAnnotationSelectedListener

registerAnnotationSelectedListener(listener: Callback<SelectedAnnotation>): void

Registers a listener for page annotation selection.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| listener | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#callback)<[SelectedAnnotation](#selectedannotation)> | Yes | Listener for page annotation selection, which returns the selected annotation of the **SelectedAnnotation** type. |

**Example:**

```
import { pdfViewManager } from '@kit.PDFKit';

let pdfController = new pdfViewManager.PdfController();
pdfController.registerAnnotationSelectedListener((pdfAnnotation: pdfViewManager.SelectedAnnotation) => {});
```

#### registerImageSelectedListener

registerImageSelectedListener(listener: Callback<ImageSelectedParam>): void

Registers a listener for page image selection.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| listener | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#callback)<[ImageSelectedParam](#imageselectedparam)> | Yes | Listener for page image selection, which returns the selected image of the **ImageSelectedParam** type. |

**Example:**

```
import { pdfViewManager } from '@kit.PDFKit';

let pdfController = new pdfViewManager.PdfController();
pdfController.registerImageSelectedListener((image: pdfViewManager.ImageSelectedParam) => {});
```

#### registerActionClickListener

registerActionClickListener(listener: Callback<RedirectInfo>): void

Registers a listener for the click action. For example, when the listener obtains an address, it can start the browser and redirect to that address.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| listener | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#callback)<[RedirectInfo](#redirectinfo)> | Yes | Listener for the click action, which returns data of the **RedirectInfo** type. |

**Example:**

```
import { pdfViewManager } from '@kit.PDFKit';

let pdfController = new pdfViewManager.PdfController();
pdfController.registerActionClickListener((redirectInfo: pdfViewManager.RedirectInfo) => {});
```

#### registerAnnotationChangedListener

registerAnnotationChangedListener(listener: Callback<AnnotationChangedParam>): void

Registers a listener for annotation changes.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| listener | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#callback)<[AnnotationChangedParam](#annotationchangedparam)> | Yes | Listener for annotation changes, which returns data of the **AnnotationChangedParam** type. |

**Example:**

```
import { pdfViewManager } from '@kit.PDFKit';

let pdfController = new pdfViewManager.PdfController();
pdfController.registerAnnotationChangedListener((annotationChange: pdfViewManager.AnnotationChangedParam) => {});
```

#### registerPageCountChangedListener

registerPageCountChangedListener(listener: Callback<number>): void

Registers a listener for total page count changes. This API must be called before **loadDocument**. Otherwise, the page count change events during **loadDocument** calling cannot be captured.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| listener | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#callback)<number> | Yes | Listener for total page count changes, which returns the total page count of the number type. |

**Example:**

```
import { pdfViewManager } from '@kit.PDFKit';

let pdfController = new pdfViewManager.PdfController();
pdfController.registerPageCountChangedListener((pageCount: number) => {});
```

#### searchKey

searchKey(text: string, listener: Callback<number>): void

Searches for text and returns the total number of matches. Calling this API will clear the text highlight set by [setHighlightText](#sethighlighttext).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| text | string | Yes | Text to search for. |
| listener | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#callback)<number> | Yes | Listener for text searching, which returns the total number of matches. |

**Example:**

```
import { pdfViewManager, pdfService } from '@kit.PDFKit';

let context = this.getUIContext().getHostContext() as Context;
let dir = context.filesDir;
let filePath = dir + `/input.pdf`;
let pdfController = new pdfViewManager.PdfController();
let loadResult: pdfService.ParseResult = await pdfController.loadDocument(filePath);
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  pdfController.searchKey('a', (index: number) => {});
}
```

#### clearSearch

clearSearch(): void

Cancels the highlight of the matched text. This operation is equivalent to searching for empty strings.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Example:**

```
import { pdfViewManager, pdfService } from '@kit.PDFKit';

let context = this.getUIContext().getHostContext() as Context;
let dir = context.filesDir;
let filePath = dir + `/input.pdf`;
let pdfController = new pdfViewManager.PdfController();
let loadResult: pdfService.ParseResult = await pdfController.loadDocument(filePath);
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  pdfController.clearSearch();
}
```

#### getSearchIndex

getSearchIndex(): number

Obtains the index of the search result that matches the keyword. The default index after the search API is executed is **0**.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Returns:**

| Type | Description |
| --- | --- |
| number | Index of the matching search result, which is greater than or equal to **0**. |

**Example:**

```
import { pdfViewManager, pdfService } from '@kit.PDFKit';

let context = this.getUIContext().getHostContext() as Context;
let dir = context.filesDir;
let filePath = dir + `/input.pdf`;
let pdfController = new pdfViewManager.PdfController();
let loadResult: pdfService.ParseResult = await pdfController.loadDocument(filePath);
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  let res = pdfController.getSearchIndex();
}
```

#### setSearchIndex

setSearchIndex(index: number): void

Sets the index of the matching search result. The page will jump to the corresponding search result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| index | number | Yes | Search result index, starting from 0. |

**Example:**

```
import { pdfViewManager, pdfService } from '@kit.PDFKit';

let context = this.getUIContext().getHostContext() as Context;
let dir = context.filesDir;
let filePath = dir + `/input.pdf`;
let pdfController = new pdfViewManager.PdfController();
let loadResult: pdfService.ParseResult = await pdfController.loadDocument(filePath);
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  pdfController.setSearchIndex(1);
}
```

#### setDisplayDirection

setDisplayDirection(displayDirection: DisplayDirection): void

Sets the page turning direction of the document in non-continuous PDF mode.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 6.0.0(20)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| displayDirection | [DisplayDirection](#displaydirection) | Yes | Page turning direction, which is vertical by default. |

**Example:**

```
import { pdfViewManager, pdfService } from '@kit.PDFKit';

let context = this.getUIContext().getHostContext() as Context;
let dir = context.filesDir;
let filePath = dir + `/input.pdf`;
let pdfController = new pdfViewManager.PdfController();
let loadResult: pdfService.ParseResult = await pdfController.loadDocument(filePath);
if (pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
  pdfController.setDisplayDirection(pdfViewManager.DisplayDirection.VERTICAL);
}
```

#### setNestedScroll

setNestedScroll(value: PdfNestedScrollOptions): void

Sets nested scrolling options. You can set the up, down, left, and right directions to implement scrolling linkage with the parent component.

If **PdfNestedScrollMode** in **PdfNestedScrollOptions** is set to **SELF_FIRST**, the parent component will scroll only if the user releases and re-triggers the scroll gesture after reaching the edge.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 6.0.2(22)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | [PdfNestedScrollOptions](#pdfnestedscrolloptions) | Yes | Nested scrolling options for the scrolling of scrollable components. The value can be **scrollUp**, **scrollDown**, **scrollLeft**, or **scrollRight**. The default value is [PdfNestedScrollMode](#pdfnestedscrollmode)**.SELF_ONLY**. |

**Example:**

```
import { pdfViewManager, pdfService } from '@kit.PDFKit';
import { common } from '@kit.AbilityKit';

@Entry
@Component
struct PdfPage {
  private pdfController: pdfViewManager.PdfController = new pdfViewManager.PdfController();

  async aboutToAppear() {
    let context = this.getUIContext().getHostContext() as common.UIAbilityContext;
    let dir = context.filesDir;
    let filePath = dir + `/input.pdf`;

    let loadResult: pdfService.ParseResult = await this.pdfController.loadDocument(filePath);

    if (loadResult !== undefined && pdfService.ParseResult.PARSE_SUCCESS === loadResult) {
      this.pdfController.setNestedScroll({
        scrollUp: pdfViewManager.PdfNestedScrollMode.SELF_ONLY,
        scrollDown: pdfViewManager.PdfNestedScrollMode.SELF_ONLY,
        scrollLeft: pdfViewManager.PdfNestedScrollMode.SELF_ONLY,
        scrollRight: pdfViewManager.PdfNestedScrollMode.SELF_ONLY
      });
    }
  }

  build() {
    Column() {
      // Component.
    }
  }
}
```

#### setRenderMode

setRenderMode(renderMode: PresetRenderMode): void

Custom rendering style.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 26.0.0

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| renderMode | [PresetRenderMode](#presetrendermode) | Yes | Rendering style. The default value is **DEFAULT**. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-pdf).

| ID | Error Message |
| --- | --- |
| [1011302004](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-pdf#section1011302004-rendering-busy) | The rendering thread is busy. |
| [1011302005](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-pdf#section1011302005-invalid-rendering-mode) | Unknown rendering mode. |

**Example:**

```
import { pdfService, pdfViewManager, PdfView } from '@kit.PDFKit'
import { fileIo } from '@kit.CoreFileKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct Index {
  private controller: pdfViewManager.PdfController = new pdfViewManager.PdfController();

  aboutToAppear(): void {
    let context = this.getUIContext().getHostContext() as Context;
    let dir: string = context.resourceDir
    // Ensure that the input.pdf document exists in the src/main/resources/resfile project directory.
    let filePath: string = dir + '/input.pdf';
    try {
      let res = fileIo.accessSync(filePath);
      if (!res) {
        let content: Uint8Array = context.resourceManager.getRawFileContentSync('resfile/input.pdf');
        let fdSand =
          fileIo.openSync(filePath, fileIo.OpenMode.WRITE_ONLY | fileIo.OpenMode.CREATE | fileIo.OpenMode.TRUNC);
        fileIo.writeSync(fdSand.fd, content.buffer);
        fileIo.closeSync(fdSand.fd);
      }
    } catch (e) {
      let error: BusinessError = e as BusinessError;
      hilog.error(0x0000, 'IndexPage', `Code: ${error.code}, message: ${error.message} `);
    }
    (async () => {
      let loadResult1: pdfService.ParseResult = await this.controller.loadDocument(filePath);
      this.controller.setRenderMode(pdfViewManager.PresetRenderMode.DARKMODE);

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

#### loadDocumentFromMemory

loadDocumentFromMemory(data: ArrayBuffer, password?: string, initPageIndex?: number, onProgress?: Callback<number>): Promise<pdfService.ParseResult>

Loads a PDF file from the memory binary data stream and displays a specified page. This API uses a promise to return the result. Both **loadDocumentFromMemory** and **loadDocument** are document loading APIs and cannot be called consecutively. Therefore, before calling either of them for the second time, you must call **releaseDocument** to release the currently loaded document. This ensures that resources are correctly released and prevents potential conflicts or exceptions.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 26.0.0

Do not tamper with the internal data stream of the **ArrayBuffer** passed to the API before the end of the lifecycle is reached and the release is complete. Otherwise, unexpected behaviors such as display exceptions or crashes may occur.

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| data | ArrayBuffer | Yes | Binary data of the PDF file. The size of the binary data cannot exceed 1 GB. It is recommended that the **data** parameter be stored using the private variable. Do not use decorators such as **@State** or **@Link**. Otherwise, the API cannot obtain the input binary data. |
| password | string | No | Password. The value contains a maximum of 512 bytes and supports only ASCII characters (up to 127). The default value is an empty string. |
| initPageIndex | number | No | Index of the initial page of the document to be opened. The default value **0** indicates the initial page. |
| onProgress | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#callback)<number> | No | Callback for the document loading progress. If this parameter is passed, data of the number type is returned, indicating the document loading progress. If this parameter is not passed, the document loading progress is not returned. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<pdfService.[ParseResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#parseresult)> | Promise used to return the result of parsing the binary data stream. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-pdf) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed. |
| [1011302001](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-pdf#section1011302001-incorrect-page-number) | Invalid page number. |
| [1011302002](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-pdf#section1011302002-loaded-document-not-released) | The loaded document has not been freed. |
| [1011302003](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-pdf#section1011302003-empty-or-out-of-range-binary-stream-loaded) | The input ArrayBuffer is empty or exceeds the maximum limit. |
| [1011302006](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-pdf#section1011302006-loading-busy) | Another document is being loaded. |

**Example:**

```
import { pdfViewManager, pdfService} from '@kit.PDFKit';
import { fileIo } from '@kit.CoreFileKit';
import { common } from '@kit.AbilityKit';

@Entry
@Component
struct PdfPage {
private pdfController: pdfViewManager.PdfController = new pdfViewManager.PdfController();
private pdfBuffer: ArrayBuffer | null | undefined = null;

    async aboutToAppear() {
        try {
            let context = this.getUIContext().getHostContext() as common.UIAbilityContext;
            let filePath = context.resourceDir;
            let tempFilePath = filePath + `/input.pdf`;
            // Construct the ArrayBuffer of the PDF file.
            let file = fileIo.openSync(tempFilePath, fileIo.OpenMode.READ_ONLY);
            let stat = fileIo.statSync(file.fd);
            this.pdfBuffer = new ArrayBuffer(stat.size);
            fileIo.readSync(file.fd, this.pdfBuffer);
            fileIo.closeSync(file.fd);

            let loadResult: pdfService.ParseResult = await this.pdfController.loadDocumentFromMemory(this.pdfBuffer);
        } catch (e) {
            // Handle the error.
        }
    }
    aboutToDisappear(): void {
        // Release the pdfBuffer.
        this.pdfBuffer = undefined;
    }
    build() {
        Column() {
            // Component.
        }
    }
}
```

#### getPageIndexFromViewPoint

getPageIndexFromViewPoint(viewPoint: Point): number

Converts a specified point in the view coordinate system to the corresponding PDF page index (starting from 0). The coordinate unit is px, and the origin is the upper left corner of the **PdfView** component. The page index is returned synchronously.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 26.0.0

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| viewPoint | Point | Yes | Position point in the view coordinate system. The value must be in pixels. The default value is **{ x: 0, y: 0 }**. |

**Returns:**

| Type | Description |
| --- | --- |
| number | Page index. If the value is greater than or equal to **0**, it is a valid page index. If the value is **-1**, the point does not fall on any valid page. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed. |

**Example:**

```
import { pdfService, pdfViewManager, PdfView } from '@kit.PDFKit';

@Entry
@Component
struct Index {
@State message: string = 'Hello World';
private context = this.getUIContext().getHostContext() as Context;
private controller: pdfViewManager.PdfController = new pdfViewManager.PdfController();
private filePath = this.context.resourceDir + '/input.pdf';

    aboutToAppear(): void {
        this.controller.loadDocument(this.filePath);
    }

    aboutToDisappear(): void {
        this.controller.releaseDocument();
    }

    build() {
        RelativeContainer() {
            Column() {
                Row() {
                    PdfView({
                        // Bind the controller to the PdfView component.
                        controller: this.controller,
                        pageFit: pdfService.PageFit.FIT_WIDTH,
                        showScroll: true
                    }).onTouch((event: TouchEvent) => {
                        if (event.type === TouchType.Down) {
                            try {
                                let viewPoint: pdfViewManager.Point = {
                                    x: vp2px(event.touches[0].x),
                                    y: vp2px(event.touches[0].y)
                                };
                                // Use res.
                                let res = this.controller.getPageIndexFromViewPoint(viewPoint);
                            } catch (error) {
                                console.error(`Failed to getPageIndexFromViewPoint: ${error}`);
                            };
                        }
                    })
                        .width('100%')
                        .height('100%')
                }
            .width('100%')
                    .height('100%')
            }
        }
    .width('100%')
            .height('100%')
    }
}
```

#### viewRectToPDFRect

viewRectToPDFRect(pageIndex: number, viewRect: ViewRect): pdfService.PdfRect

Converts a rectangle in the view coordinate system to a rectangle in the specified PDF page coordinate system and returns the converted rectangle. The origin of the view coordinate system is in the upper left corner of the **PdfView** component. The Y axis points downward, and the unit is px. The origin of the PDF coordinate system is in the lower left corner of the PDF page. The Y axis points upward, and the unit is point.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 26.0.0

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| pageIndex | number | Yes | Index of the target PDF page (starting from 0). The default value is **0**. |
| viewRect | ViewRect | Yes | Rectangular area in the view coordinate system, including the **left**, **top**, **right**, and **bottom** attributes. The unit is px. |

**Returns:**

| Type | Description |
| --- | --- |
| pdfService.[PdfRect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#pdfrect) | Converted rectangle in the PDF page coordinate system. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-pdf) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed. |
| [1011302001](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-pdf#section1011302001-incorrect-page-number) | Invalid page number. |

**Example:**

```
import { pdfService, pdfViewManager, PdfView } from '@kit.PDFKit';

@Entry
@Component
struct Index {
private context = this.getUIContext().getHostContext() as Context;
private controller: pdfViewManager.PdfController = new pdfViewManager.PdfController();
private filePath = this.context.resourceDir + '/input.pdf';

    aboutToAppear(): void {
        this.controller.loadDocument(this.filePath);
    }

    aboutToDisappear(): void {
        this.controller.releaseDocument();
    }

    build() {
        RelativeContainer() {
            Column() {
                Row() {
                    PdfView({
                        // Bind the controller to the PdfView component.
                        controller: this.controller,
                        pageFit: pdfService.PageFit.FIT_WIDTH,
                        showScroll: true
                    })
                        .width('100%')
                        .height('100%')

                    Button('pdfRectToViewRect').onClick(() => {
                        try {
                            let viewRect: pdfViewManager.ViewRect = {
                                left: 100,
                                top: 100,
                                right: 100,
                                bottom: 100
                            };
                            // Convert the coordinates to internal PDF coordinates.
                            let res: pdfService.PdfRect = this.controller.viewRectToPDFRect(0, viewRect);
                            // Use res.
                        } catch (error) {
                            console.error(`Failed to viewRectToPDFRect: ${error}`);
                        }
                    })
                }
            .width('100%')
                    .height('100%')
            }
        }
    .width('100%')
            .height('100%')
    }
}
```

#### pdfPointToViewPoint

pdfPointToViewPoint(pageIndex: number, pdfPoint: pdfService.PdfPoint): Point

Converts a point in the PDF page coordinate system to a point in the view coordinate system. The origin of the view coordinate system is in the upper left corner of the **PdfView** component. The Y axis points downward, and the unit is px. The origin of the PDF page coordinate system is in the lower left corner of the PDF page. The Y axis points upward, and the unit is point.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 26.0.0

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| pageIndex | number | Yes | Index of the source PDF page (starting from 0). The default value is **0**. |
| pdfPoint | pdfService.[PdfPoint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#pdfpoint) | Yes | Point in the coordinate system of the PDF page, in points. The default value is **{ x: 0, y: 0 }**. |

**Returns:**

| Type | Description |
| --- | --- |
| [Point](#point) | Converted point in the view coordinate system, including the **x** and **y** attributes. The unit is px. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-pdf) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed. |
| [1011302001](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-pdf#section1011302001-incorrect-page-number) | Invalid page number. |

**Example:**

```
import { pdfService, pdfViewManager, PdfView } from '@kit.PDFKit';

@Entry
@Component
struct Index {
  private context = this.getUIContext().getHostContext() as Context;
  private controller: pdfViewManager.PdfController = new pdfViewManager.PdfController();
  private filePath = this.context.resourceDir + '/input.pdf';

  aboutToAppear(): void {
    this.controller.loadDocument(this.filePath);
  }

  aboutToDisappear(): void {
    this.controller.releaseDocument();
  }

  build() {
    RelativeContainer() {
      Column() {
        Row() {
          PdfView({
            // Bind the controller to the PdfView component.
            controller: this.controller,
            pageFit: pdfService.PageFit.FIT_WIDTH,
            showScroll: true
          })
            .width('100%')
            .height('100%')

          Button('pdfRectToViewRect').onClick(() => {
            try {
              let pdfpoint: pdfService.PdfPoint = {
                x: 100,
                y: 100
              }
              // Use res.
              let res: pdfViewManager.Point = this.controller.pdfPointToViewPoint(0, pdfpoint);
            } catch (error) {
              console.error(`Failed to pdfPointToViewPoint: ${error}`);
            }
            ;
          })
        }
        .width('100%')
        .height('100%')
      }
    }
    .width('100%')
    .height('100%')
  }
}
```

#### viewPointToPDFPoint

viewPointToPDFPoint(pageIndex: number, viewPoint: Point): pdfService.PdfPoint

Converts a specified point in the view coordinate system to a point in the specified PDF page coordinate system. The origin of the view coordinate system is in the upper left corner of the **PdfView** component. The Y axis points downward, and the unit is px. The origin of the PDF page coordinate system is in the lower left corner of the PDF page. The Y axis points upward, and the unit is point.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 26.0.0

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| pageIndex | number | Yes | Index of the target PDF page (starting from 0). The default value is **0**. |
| viewPoint | Point | Yes | Position point in the view coordinate system, in pixels. |

**Returns:**

| Type | Description |
| --- | --- |
| pdfService.[PdfPoint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#pdfpoint) | Converted point in the PDF coordinate system, including the **x** and **y** attributes. The unit is point. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-pdf) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed. |
| [1011302001](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-pdf#section1011302001-incorrect-page-number) | Invalid page number. |

**Example:**

```
import { pdfService, pdfViewManager, PdfView } from '@kit.PDFKit';

@Entry
@Component
struct Index {
  @State message: string = 'Hello World';
  private context = this.getUIContext().getHostContext() as Context;
  private controller: pdfViewManager.PdfController = new pdfViewManager.PdfController();
  private filePath = this.context.resourceDir + '/input.pdf';

  aboutToAppear(): void {
    this.controller.loadDocument(this.filePath);
  }

  aboutToDisappear(): void {
    this.controller.releaseDocument();
  }

  build() {
    RelativeContainer() {
      Column() {
          Row() {
          PdfView({
            // Bind the controller to the PdfView component.
            controller: this.controller,
            pageFit: pdfService.PageFit.FIT_WIDTH,
            showScroll: true
          }).onTouch((event: TouchEvent) => {
            if (event.type === TouchType.Down) {
              try {
                let viewPoint :pdfViewManager.Point ={
                  x:vp2px(event.touches[0].x) ,
                  y:vp2px(event.touches[0].y)
                }
                // Use res.
                let res:pdfService.PdfPoint=  this.controller.viewPointToPDFPoint(0,viewPoint);
              } catch (error) {
                console.error(`Failed to viewPointToPDFPoint: ${error}`);
              };
            }
          })
            .width('100%')
            .height('100%')
        }
        .width('100%')
        .height('100%')
      }
    }
    .width('100%')
    .height('100%')
  }
}
```

#### pdfRectToViewRect

pdfRectToViewRect(pageIndex: number, pdfRect: pdfService.PdfRect): ViewRect

Converts a rectangle in the PDF page coordinate system to a rectangle in the view coordinate system and returns the converted rectangle. The origin of the view coordinate system is in the upper left corner of the **PdfView** component. The Y axis points downward, and the unit is px. The origin of the PDF coordinate system is in the lower left corner of the PDF page. The Y axis points upward, and the unit is point.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 26.0.0

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| pageIndex | number | Yes | Index of the source PDF page (starting from 0). The default value is **0**. |
| pdfRect | pdfService.[PdfRect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#pdfrect) | Yes | Rectangular area in the PDF coordinate system, in points. |

**Returns:**

| Type | Description |
| --- | --- |
| [ViewRect](#viewrect) | Converted rectangle in the view coordinate system, in pixels. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-pdf) and [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified; 2. Incorrect parameter types; 3. Parameter verification failed. |
| [1011302001](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-pdf#section1011302001-incorrect-page-number) | Invalid page number. |

**Example:**

```
import { pdfService, pdfViewManager, PdfView } from '@kit.PDFKit';

@Entry
@Component
struct Index {
  private context = this.getUIContext().getHostContext() as Context;
  private controller: pdfViewManager.PdfController = new pdfViewManager.PdfController();
  private filePath = this.context.resourceDir + '/input.pdf';

  aboutToAppear(): void {
    this.controller.loadDocument(this.filePath);
  }

  aboutToDisappear(): void {
    this.controller.releaseDocument();
  }

  build() {
    RelativeContainer() {
      Column() {
          Row() {
          PdfView({
            // Bind the controller to the PdfView component.
            controller: this.controller,
            pageFit: pdfService.PageFit.FIT_WIDTH,
            showScroll: true
          })
            .width('100%')
            .height('100%')

            Button('pdfRectToViewRect').onClick(() => {
              try {
                let pdfRect: pdfService.PdfRect ={
                  left:100,
                  top: 100,
                  right:200,
                  bottom:200
                }
                // Use res.
                let res:pdfViewManager.ViewRect=  this.controller.pdfRectToViewRect(0,pdfRect);
              } catch (error) {
                console.error(`Failed to pdfRectToViewRect: ${error}`);
              };
            })
        }
        .width('100%')
        .height('100%')
      }
    }
    .width('100%')
    .height('100%')
  }
}
```

#### RedirectInfo

PDF page redirection information class.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

#### Attributes

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| content | string | No | No | Redirection information. |
| actionType | [RedirectType](#redirecttype) | No | No | Redirection type. |

#### constructor

constructor(content: string, actionType: RedirectType)

Creates a PDF page redirection information object.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| content | string | Yes | Redirection information. |
| actionType | [RedirectType](#redirecttype) | Yes | Redirection type. |

**Example:**

```
import { pdfViewManager } from '@kit.PDFKit';

let redirectInfo = new pdfViewManager.RedirectInfo('https://www.test.com', pdfViewManager.RedirectType.URI);
```

#### SelectedAnnotation

Selected annotations in the PDF file.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| annotationIndex | number | Yes | No | Annotation index. |
| pageIndex | number | Yes | No | Page index. |
| annotationType | [SupportedAnnotationType](#supportedannotationtype) | Yes | No | Annotation type. |
| color | number | Yes | No | Annotation color (ARGB). The value ranges from 0x00000000 to 0xFFFFFFFF. |
| rect | Array<pdfService.[PdfRect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#pdfrect)> | Yes | Yes | Rectangular area of an annotation. |
| points | Array<pdfService.[PdfPoint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#pdfpoint)> | Yes | Yes | Annotation coordinates. |

#### PageRects

Class for rectangular areas on the page.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

#### Attributes

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| pageIndex | number | No | No | Page index. |
| rectArray | Array<pdfService.[PdfRect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#pdfrect)> | No | No | Array of the **PdfRect** type. |

#### constructor

constructor(pageIndex: number, rectArray: Array<pdfService.PdfRect>)

Creates a rectangular area object on a page.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| pageIndex | number | Yes | Page index. |
| rectArray | Array<pdfService.[PdfRect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#pdfrect)> | Yes | Array of the **PdfRect** type. |

#### SelectedRects

Class for rectangular areas of the selected text on the PDF page, which is inherited from [PageRects](#pagerects).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

#### Attributes

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| isRotated | number | No | No | Indicates whether rotation is supported. The options are **0** (no) and **1** (yes). |

#### constructor

constructor(pageIndex: number, rectArray: Array<pdfService.PdfRect>, isRotated: number)

Creates a rectangular area object of the selected text on a PDF page.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| pageIndex | number | Yes | Page index. |
| rectArray | Array<pdfService.[PdfRect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#pdfrect)> | Yes | Array of the **PdfRect** type. |
| isRotated | number | Yes | Indicates whether rotation is supported. The options are **0** (no) and **1** (yes). |

**Example:**

```
import { pdfService, pdfViewManager } from '@kit.PDFKit';

let rectArray: Array<pdfService.PdfRect> = new Array<pdfService.PdfRect>();
const rect1: pdfService.PdfRect = { left: 5, top: 5, right: 250, bottom: 250};
rectArray.push(rect1);
let selectedRects: pdfViewManager.SelectedRects = new pdfViewManager.SelectedRects(0, rectArray, 0);
```

#### ScrollParam

Callback parameter of [registerScrollListener](#registerscrolllistener).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| offsetX | number | No | No | Offset along the X axis. The value ranges from 0 to 1, indicating 0% to 100%. |
| offsetY | number | No | No | Offset along the Y axis. The value ranges from 0 to 1, indicating 0% to 100%. |
| pdfWidth | number | No | No | Total width of the PDF page after scaling, in px. |
| pdfHeight | number | No | No | Total height of the PDF page after scaling, in px. |
| viewWidth | number | No | No | Controller width, in px. |
| viewHeight | number | No | No | Controller height, in px. |

#### TextSelectedParam

Callback parameter of [registerTextSelectedListener](#registertextselectedlistener).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| text | string | No | No | Selected text. |
| pdfRect | Array<[SelectedRects](#selectedrects)> | No | No | Rectangular area of the selected text on a PDF page. |

#### ImageSelectedParam

Callback parameter of [registerImageSelectedListener](#registerimageselectedlistener).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| imageType | pdfService.[ImageFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#imageformat) | No | No | Type of the selected image. |
| buffer | ArrayBuffer | No | Yes | Image buffer. If the buffer is empty, the selection is canceled. |
| pdfRect | pdfService.[PdfRect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#pdfrect) | No | Yes | Rectangular area of the selected image on a PDF page. |
| pageIndex | number | No | Yes | Page index. |

#### AnnotationChangedParam

Callback parameter of [registerAnnotationChangedListener](#registerannotationchangedlistener).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| color | number | No | No | Color (ARGB). The value ranges from 0x00000000 to 0xFFFFFFFF. |
| annotationType | [SupportedAnnotationType](#supportedannotationtype) | No | No | Annotation type. |
| pageIndexArray | Array<number> | No | No | Index list of annotations on a page. |
| controlType | [AnnotationEditType](#annotationedittype) | No | No | Annotation operation type. The options are **0** (adding), **1** (modifying), and **2** (deleting). |

#### HighlightRect

Highlighted rectangle information class, which includes the page index, position of the highlighted rectangle, and color of the highlighted rectangle.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 26.0.1

#### Attributes

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| pageIndex | number | No | No | Index of the page where the highlighted rectangle is located. |
| pdfRect | pdfService.[PdfRect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#pdfrect) | No | No | Position of the highlighted rectangle on the index page. |
| color | number | No | No | Color of the highlighted rectangle, in ARGB format. |

#### constructor

constructor(pageIndex: number, pdfRect: pdfService.PdfRect, color: number)

Creates an object of the highlighted rectangle information class.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 26.0.1

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| pageIndex | number | Yes | Page index. |
| pdfRect | pdfService.[PdfRect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#pdfrect) | Yes | Position of the highlighted rectangle on the index page. |
| color | number | Yes | Color of the highlighted rectangle, in ARGB format. |

#### SupportedAnnotationType

Annotation types supported on the PDF page.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| UNKNOWN | 0 | Unknown. |
| FREE_TEXT | 3 | Free font. |
| LINE | 4 | Line. |
| SQUARE | 5 | Square, including rectangle. |
| OVAL | 6 | Oval, including circle. |
| POLYGON | 7 | Polygon. |
| HIGHLIGHT | 9 | Highlight. |
| UNDERLINE | 10 | Underline. |
| STRIKETHROUGH | 12 | Strikethrough. |
| INK | 15 | Ink. **Since:** 26.0.1 |

#### AnnotationEditType

Annotation operation types supported on a PDF page.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| ADD | 0 | Add. |
| MODIFY | 1 | Modify. |
| DELETE | 2 | Delete. |

#### RedirectType

**ActionType** for redirection.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| URI | 6 | URI. |
| LAUNCH | 4 | Local file path. |

#### DisplayDirection

Page turning direction in non-continuous mode.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 6.0.0(20)

| Name | Value | Description |
| --- | --- | --- |
| VERTICAL | 0 | Vertical page turning. |
| HORIZONTAL | 1 | Horizontal page turning. |

#### PdfNestedScrollOptions

Sets the nested scrolling rules for the up, down, left, and right directions.

**Model restriction**: This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 6.0.2(22)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| scrollUp | [PdfNestedScrollMode](#pdfnestedscrollmode) | No | Yes | Nested scrolling rule for the scrollable component to scroll up. The default value is **PdfNestedScrollMode.SELF_ONLY**. |
| scrollDown | [PdfNestedScrollMode](#pdfnestedscrollmode) | No | Yes | Nested scrolling rule for the scrollable component to scroll down. The default value is **PdfNestedScrollMode.SELF_ONLY**. |
| scrollLeft | [PdfNestedScrollMode](#pdfnestedscrollmode) | No | Yes | Nested scrolling rule for the scrollable component to scroll left. The default value is **PdfNestedScrollMode.SELF_ONLY**. |
| scrollRight | [PdfNestedScrollMode](#pdfnestedscrollmode) | No | Yes | Nested scrolling rule for the scrollable component to scroll right. The default value is **PdfNestedScrollMode.SELF_ONLY**. |

#### PdfNestedScrollMode

Defines the nested scrolling mode of the component.

**Model restriction**: This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 6.0.2(22)

| Name | Value | Description |
| --- | --- | --- |
| SELF_ONLY | 0 | The scrolling is contained within the component, and no scroll chaining occurs, that is, the parent component does not scroll when the component scrolling reaches the boundary. |
| SELF_FIRST | 1 | The component scrolls first, and when it hits the boundary, the parent component scrolls. When the parent component hits the boundary, its edge effect is displayed. If no edge effect is specified for the parent component, the edge effect of the child component is displayed instead. |

#### PresetRenderMode

Presets a rendering mode.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 26.0.0

| Name | Value | Description |
| --- | --- | --- |
| DEFAULT | 0 | Standard rendering mode, which retains the original pixels without any processing. This mode is suitable for normal lighting conditions. |
| DARKMODE | 1 | Dark rendering mode, which enhances the contrast of pixels based on the standard mode to improve visibility on dark backgrounds. This mode is suitable for nighttime or low-light environments. |

#### Point

Point position information in the coordinate system.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 26.0.0

| Name | Type | Description |
| --- | --- | --- |
| x | number | X-coordinate value, indicating the vertical distance from the Y axis. The default value is **0**. |
| y | number | Y-coordinate value, indicating the vertical distance from the X axis. The default value is **0**. |

#### ViewRect

Rectangular area in the view coordinate system, in pixels. The origin (0,0) is located in the upper left corner of the **PdfView** component. The positive direction of the X axis is right, and the positive direction of the Y axis is down. The values of **left**, **top**, **right**, and **bottom** indicate the vertical distances from the four sides of the rectangle to the origin.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 26.0.0

| Name | Type | Description |
| --- | --- | --- |
| left | number | X coordinate of the left edge of the rectangle. The default value is **0**. |
| top | number | Y coordinate of the top edge of the rectangle. The default value is **0**. |
| right | number | X coordinate of the right edge of the rectangle. The default value is **0**. |
| bottom | number | Y coordinate of the bottom edge of the rectangle. The default value is **0**. |

#### PenType

Enumerates pen types.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 26.0.1

| Name | Value | Description |
| --- | --- | --- |
| DEFAULT | 0 | Default pen type. |

#### PenStyle

Pen style, which is used to configure the pen type, color, line width, and opacity.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.OfficeService.PDFService.Core

**Since:** 26.0.1

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | [PenType](#pentype) | No | Pen type. Default value: **DEFAULT**. |
| lineColor | number | No | Line color, in ARGB format. Default value: **0xFF000000** (black). |
| lineWidth | number | No | Line width. The unit is point (one inch equals 72 points). The value ranges from 1 to 12. The default value is **2**. The value is an integer. The decimal part is rounded down. If the value is less than **1**, the value **1** is used. If the value is greater than **12**, the value **12** is used. |
| opacity | number | No | Opacity. The value ranges from 0.0 to 1.0. The default value is **1.0**. **0.0**: completely transparent; **1.0**: completely opaque. If the value is less than **0.0**, the value **0.0** is used. If the value is greater than **1.0**, the value is **1.0** is used. |
