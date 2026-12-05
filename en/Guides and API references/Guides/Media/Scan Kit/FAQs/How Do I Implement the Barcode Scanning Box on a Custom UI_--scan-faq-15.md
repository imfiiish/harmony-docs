---
title: "How Do I Implement the Barcode Scanning Box on a Custom UI?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scan-faq-15
fileName: scan-faq-15
lang: en
section: "Guides and API references > Guides > Media > Scan Kit > FAQs"
updated: "2026-12-02 11:47:50"
---
# How Do I Implement the Barcode Scanning Box on a Custom UI?

**Problem**

The code scanning box is not displayed on the scanning UI.

**Solution**

1. Use ArkTS to draw the scanning box in the real-time scanning UI.
2. Determine whether the barcode image is within the scanning box based on the obtained barcode image location information. Ensure that the location information of the scanning box and barcode image uses the same unit, for example, px or vp.
3. If the barcode is not within the scanning box, call the [customScan.rescan()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-customscan-api#customscanrescan) API in the callback of [customScan.start()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-customscan-api#customscanstart-1) to scan again.

Sample code (for reference only):

```
import { customScan, scanBarcode } from '@kit.ScanKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

// For example, if width is set to 1080(px) and height is set to 1920(px) in XComponent, set width to 1080 and height to 1920 for ViewControl.
let width = 1080;
let height = 1920;
// When the custom scanning box is at the center of the screen, with the size 800 px x 800 px, the coordinates of barcode scanning box relative to XComponent are as follows: left: 140 px; top: 560 px; right: 940 px; bottom: 1360 px.
let scanBoxWidth = 800;
let scanBoxHeight = 800;
let scanBox: scanBarcode.ScanCodeRect = {
  left: (width - scanBoxWidth) / 2,
  top: (height - scanBoxHeight) / 2,
  right: (width + scanBoxWidth) / 2,
  bottom: (height + scanBoxHeight) / 2
};

// Set parameters for ViewControl.
let viewControl: customScan.ViewControl = {
  width: width,
  height: height,
  surfaceId: '123' // Mock data, which needs to be obtained from the component.
};
try {
  customScan.start(viewControl, (err: BusinessError, data: Array<scanBarcode.ScanResult>) => {
    if (err) {
      // Scanning failed.
      return;
    }
    if (data && data.length > 0) {
      for (let i = 0; i < data.length; i++) {
        // For example, scanCodeRect is { left: 150, top: 400, right: 450, bottom: 700 }, in pixels.
        const scanCodeRect: scanBarcode.ScanCodeRect | undefined = data[i].scanCodeRect;
        if (scanCodeRect) {
          // Determine whether the barcode image is within the scanning box.
          if (scanCodeRect.left >= scanBox.left && scanCodeRect.top >= scanBox.top &&
            scanCodeRect.right <= scanBox.right &&
            scanCodeRect.bottom <= scanBox.bottom) {
            // If scanning is successful and the barcode is within the scanning box, process the scanning result based on service needs.
            // ...
          } else {
            // If the barcode is not in the scanning box, scan again.
            try {
              customScan.rescan();
              break;
            } catch (err) {
              hilog.error(0x0001, '[Scan Sample]', `Failed to rescan. Code: ${err.code}, message: ${err.message}`);
            }
          }
        }
      }
    }
  });
} catch (err) {
  hilog.error(0x0001, '[Scan Sample]', `Failed to start customScan. Code: ${err.code}, message: ${err.message}`);
}
```
