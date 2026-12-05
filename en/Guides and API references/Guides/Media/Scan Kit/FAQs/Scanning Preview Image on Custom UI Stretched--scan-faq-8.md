---
title: "Scanning Preview Image on Custom UI Stretched"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scan-faq-8
fileName: scan-faq-8
lang: en
section: "Guides and API references > Guides > Media > Scan Kit > FAQs"
updated: "2026-12-02 11:47:46"
---
# Scanning Preview Image on Custom UI Stretched

**Problem**

The width-height ratio of [XComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-xcomponent) does not match that of [ViewControl](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-customscan-api#viewcontrol). As a result, the preview page of the custom scanning UI is stretched.

**Solution**

Ensure that the width-height ratio of ViewControl is the same as that of XComponent. Currently, the supported resolution ratios are 16:9, 4:3, and 1:1.

For example, if **width** is set to **1080(px)** and **height** is set to **1920(px)** in XComponent, set **width** to **1080** and **height** to **1920** for ViewControl.

```
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { scanBarcode, customScan } from '@kit.ScanKit';

@Entry
@Component
struct CustomScanPage {
  // Set the preview stream height. The default unit is px.
  @State cameraHeight: number = 1920;
  // Set the preview stream width. The default unit is px.
  @State cameraWidth: number = 1080;
  private mXComponentController: XComponentController = new XComponentController();

  build() {
    Stack() {
      XComponent({
        id: 'componentId',
        type: XComponentType.SURFACE,
        controller: this.mXComponentController
      })
        .onLoad(() => {
          hilog.info(0x0001, '[Scan Sample]', 'onLoad is called');
          // Obtain the surface ID of the XComponent.
          let surfaceId: string = this.mXComponentController.getXComponentSurfaceId();
          hilog.info(0x0001, 'viewControl', `onLoad surfaceId: ${surfaceId}`);
          // Set parameters for ViewControl.
          let viewControl: customScan.ViewControl = {
            width: this.cameraWidth,
            height: this.cameraHeight,
            surfaceId: surfaceId
          };
          try {
            customScan.start(viewControl).then((scanResult: Array<scanBarcode.ScanResult>) => {
              hilog.info(0x0001, '[Scan Sample]',
                `Succeeded in getting ScanResult by promise, result length: ${scanResult.length}`);
            }).catch((err: BusinessError) => {
              hilog.error(0x0001, '[Scan Sample]',
                `Failed to get ScanResult by promise. Code: ${err.code}, message: ${err.message}`);
            });
          } catch (err) {
            hilog.error(0x0001, '[Scan Sample]',
              `Failed to start customScan. Code: ${err.code}, message: ${err.message}`);
          }
        })
        .height(`${this.cameraHeight}px`)
        .width(`${this.cameraWidth}px`)
        .position({ x: 0, y: 0 })
    }
    .alignContent(Alignment.Bottom)
    .height('100%')
    .width('100%')
    .position({ x: 0, y: 0 })
  }
}
```
