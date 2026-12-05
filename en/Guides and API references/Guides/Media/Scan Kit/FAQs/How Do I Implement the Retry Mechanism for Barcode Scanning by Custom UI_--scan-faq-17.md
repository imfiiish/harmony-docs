---
title: "How Do I Implement the Retry Mechanism for Barcode Scanning by Custom UI?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scan-faq-17
fileName: scan-faq-17
lang: en
section: "Guides and API references > Guides > Media > Scan Kit > FAQs"
updated: "2026-12-02 11:47:50"
---
# How Do I Implement the Retry Mechanism for Barcode Scanning by Custom UI?

**Problem**

After [customScan.init()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-customscan-api#customscaninit) is successfully called and [customScan.start()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-customscan-api#customscanstart) is called to start camera streams, the internal error 1000500001 is reported.

**Solution**

You can implement the retry mechanism for starting camera streams.

In the mechanism, you will stop and then release camera streams by calling [customScan.stop()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-customscan-api#customscanstop) and [customScan.release()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-customscan-api#customscanrelease) respectively, and then restart camera streams by calling [customScan.init()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-customscan-api#customscaninit) and [customScan.start()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-customscan-api#customscanstart).

Sample code (for reference only):

```
import { BusinessError } from '@kit.BasicServicesKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { customScan, scanBarcode, scanCore } from '@kit.ScanKit';

const MAX_RETRY_SCAN_TIMES: number = 3; // Maximum number of barcode scanning retries. Change the value to suit application needs.
const DELAY_RETRY_SCAN_TIME: number = 100; // Retry delay. Change the value to suit application needs.
const TAG: string = 'Scan Kit Sample RetryDemo';

export class ScanService {
  private retryScanTimes: number = 0; // Number of retry attempts. Reset the number of retry attempts before starting the camera preview stream.
  private retryTimerId: number = -1;

  // Callback for the customScan.start API; invoke this function to determine whether to retry based on the error information.
  private retryOnCondition(error: BusinessError, options: scanBarcode.ScanOptions,
    viewControl: customScan.ViewControl): boolean {
    if (error) {
      hilog.error(0x0001, TAG,
        `An error is returned during customScanCallback. Code: ${error.code}, message: ${error.message}`);
      // Restart the camera stream if an internal error 1000500001 occurs and the number of retries has not exceeded the maximum retry count.
      if (this.retryScanTimes < MAX_RETRY_SCAN_TIMES && error.code === scanCore.ScanErrorCode.INTERNAL_ERROR) {
        this.retryScanTimes++;
        this.clearRetryTimer();
        this.retryTimerId = setTimeout(async () => {
          try {
            hilog.info(0x0001, TAG,
              `Retry preview stream by customScanCallback. Times: ${this.retryScanTimes}.`);
            await this.stopPreviewStream();
            this.startPreviewStream(options, viewControl);
            hilog.info(0x0001, TAG, 'Retry preview stream end.');
          } catch (error) {
            hilog.error(0x0001, TAG, `Retry failed. Code: ${error.code}, message: ${error.message}`);
          } finally {
            this.clearRetryTimer();
          }
        }, DELAY_RETRY_SCAN_TIME);
        return true; // Retry.
      }
    }
    return false; // No retry.
  }

  // Stop and release camera preview streams.
  public async stopPreviewStream(): Promise<void> {
    hilog.info(0x0001, TAG, 'Stop Preview Stream start.');
    await this.stopCustomScan();
    await this.releaseCustomScan();
    hilog.info(0x0001, TAG, 'Stop Preview Stream end.');
  }

  // Initialize and start barcode scanning by custom UI.
  public startPreviewStream(options: scanBarcode.ScanOptions, viewControl: customScan.ViewControl) {
    hilog.info(0x0001, TAG, 'Start Preview Stream.');
    this.initCustomScan(options);
    this.startCustomScan(options, viewControl);
    hilog.info(0x0001, TAG, 'Start Preview Stream end.');
  }

  // Initialize barcode scanning by custom UI.
  private initCustomScan(options: scanBarcode.ScanOptions) {
    try {
      hilog.info(0x0001, TAG, 'Init customScan start.');
      customScan.init(options);
      hilog.info(0x0001, TAG, 'Init customScan end.');
    } catch (error) {
      hilog.error(0x0001, TAG,
        `Failed to init customScan. Code: ${error.code}, message: ${error.message}.`);
    }
  }

  // Start barcode scanning by custom UI.
  private startCustomScan(options: scanBarcode.ScanOptions, viewControl: customScan.ViewControl): void {
    try {
      hilog.info(0x0001, TAG,
        `Start customScan start. width: ${viewControl.width}, height: ${viewControl.height}`);
      customScan.start(viewControl, (error: BusinessError, data: Array<scanBarcode.ScanResult>) => {
        if (this.retryOnCondition(error, options, viewControl)) {
          return;
        }
        hilog.info(0x0001, TAG,
          `Succeeded in getting ScanResult by callback, result length: ${data.length}`);
        // Obtain the scanning result from data and process the service.
        // ...
      });
      hilog.info(0x0001, TAG, 'Start customScan end.');
    } catch (error) {
      hilog.error(0x0001, TAG,
        `Failed to start customScan. Code: ${error.code}, message: ${error.message}.`);
    }
  }

  // Stop camera streams.
  private async stopCustomScan(): Promise<void> {
    try {
      hilog.info(0x0001, TAG, 'Stop customScan start.');
      await customScan.stop();
      hilog.info(0x0001, TAG, 'Stop customScan end.');
    } catch (error) {
      hilog.error(0x0001, TAG,
        `Failed to stop customScan. Code: ${error.code}, message: ${error.message}.`);
    }
  }

  // Release the camera preview stream.
  private async releaseCustomScan(): Promise<void> {
    try {
      hilog.info(0x0001, TAG, 'Release customScan start.');
      await customScan.release();
      hilog.info(0x0001, TAG, 'Release customScan end.');
    } catch (error) {
      hilog.error(0x0001, TAG,
        `Failed to release customScan. Code: ${error.code}, message: ${error.message}.`);
    }
  }

  private clearRetryTimer(): void {
    if (this.retryTimerId !== -1) {
      clearTimeout(this.retryTimerId);
      this.retryTimerId = -1;
    }
  }
}
```
