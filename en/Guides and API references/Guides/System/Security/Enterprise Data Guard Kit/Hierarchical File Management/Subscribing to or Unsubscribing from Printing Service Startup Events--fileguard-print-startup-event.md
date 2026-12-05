---
title: "Subscribing to or Unsubscribing from Printing Service Startup Events"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/fileguard-print-startup-event
fileName: fileguard-print-startup-event
lang: en
section: "Guides and API references > Guides > System > Security > Enterprise Data Guard Kit > Hierarchical File Management"
updated: "2026-12-02 11:53:22"
---
# Subscribing to or Unsubscribing from Printing Service Startup Events

Since version 6.1.1(24), you can call APIs for subscribing to or unsubscribing from printing service startup events, so you can capture the service start time and register a watermark callback immediately to enable watermark printing.

#### Use Cases

An app needs to call the watermark registration function provided by the printing service to implement watermark printing. The printing service is not a persistent process. The app can monitor the onPrintStartup callback to detect when the service starts. Once the callback is triggered, the app can [register a watermark callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-print#printregisterwatermarkcallback24) with the printing service to enable watermark printing. In addition, calling the [onPrintStartup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#onprintstartup) callback also represents enabling watermark printing; while calling the [offPrintStartup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#offprintstartup) callback means disabling watermark printing.

#### API Description

For details about these APIs, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard).

| API | Description |
| --- | --- |
| [onPrintStartup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#onprintstartup)(callback: Callback<void>): void | Subscribes to printing service startup events. |
| [offPrintStartup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#offprintstartup)(callback?: Callback<void>): void | Unsubscribes from printing service startup events. |

#### Development Procedure

1. Import required modules.
  ```
  import { fileGuard } from '@kit.EnterpriseDataGuardKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { print } from '@kit.BasicServicesKit';
  import { fileIo } from '@kit.CoreFileKit';
  import { pdfService } from '@kit.PDFKit';
  ```
2. Initialize the **guard** object of [FileGuard](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#fileguard) and call the [onPrintStartup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#onprintstartup) API to subscribe to printing service startup events.
  ```
  const TAG: string = 'FileGuard_PrintStartUp';
  const DOMAIN: number = 0x0000;
  
  /**
   * Subscribe to printing service startup events.
   * Called when the printing service is started to register the watermark callback.
   */
  function testOnPrintStartup() {
    try {
      hilog.info(DOMAIN, TAG, `onPrintStartup start.`);
      let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
      guard.onPrintStartup(() => {
        hilog.info(DOMAIN, TAG, `Succeeded in listening print-startup.`);
        registerWatermark();
      });
    } catch (err) {
      hilog.error(DOMAIN, TAG, `Failed to listen print-startup. Code: ${err.code}, message: ${err.message}.`);
    }
  }
  
  function registerWatermark() {
    try {
      print.registerWatermarkCallback(watermarkCallback);
      hilog.info(DOMAIN, TAG, `Succeeded in registering Watermark.`);
    } catch (err) {
      hilog.error(DOMAIN, TAG, `Failed to register Watermark. Code: ${err.code}, message: ${err.message}.`);
    }
  }
  
  let watermarkCallback: print.WatermarkCallback = (jobId: string, fd: number) => {
    hilog.info(DOMAIN, TAG, `Watermark triggered. jobId=${jobId}, fd=${fd}`);
    const tempDir: string = AppStorage.get('tempDir') as string;
    const tempPath: string = `${tempDir}/watermark_${jobId}.pdf`;
    const outPath: string = `${tempDir}/watermark_${jobId}_out.pdf`;
    hilog.info(DOMAIN, TAG, `Watermark tempDir: ${tempDir}, tempPath: ${tempPath}, outPath: ${outPath}.`);
  
    try {
      // Copy file to sandbox: fd passed by print service is only valid for this operation.
      // PDF library requires file path to load document, cannot operate fd directly.
      const destFd = fileIo.openSync(tempPath, fileIo.OpenMode.CREATE | fileIo.OpenMode.READ_WRITE);
      fileIo.copyFileSync(fd, destFd.fd);
      // Release file handle: close immediately after copy to avoid handle leak
      fileIo.closeSync(destFd);
  
      const pdfDoc = new pdfService.PdfDocument();
      if (pdfDoc.loadDocument(tempPath) !== pdfService.ParseResult.PARSE_SUCCESS) {
        throw new Error('PDF parse failed');
      }
  
      const watermarkInfo = new pdfService.TextWatermarkInfo();
      watermarkInfo.watermarkType = pdfService.WatermarkType.WATERMARK_TEXT;
      watermarkInfo.content = 'WATERMARK';
      watermarkInfo.textSize = 48;
      watermarkInfo.opacity = 0.3;
      watermarkInfo.rotation = -45;
      watermarkInfo.isOnTop = true;
      watermarkInfo.verticalAlignment = pdfService.WatermarkAlignment.WATERMARK_ALIGNMENT_VCENTER;
      watermarkInfo.horizontalAlignment = pdfService.WatermarkAlignment.WATERMARK_ALIGNMENT_VCENTER;
  
      pdfDoc.addWatermark(watermarkInfo, 0, pdfDoc.getPageCount() - 1, true, true);
      pdfDoc.saveDocument(outPath);
  
      // Read processed file and write back to fd: open as read-only, copy content to original fd.
      // fd no longer needed after this, print service will read the processed file content.
      const srcFd = fileIo.openSync(outPath, fileIo.OpenMode.READ_ONLY);
      fileIo.copyFileSync(srcFd.fd, fd);
      // Release file handle: close source file handle after read completes
      fileIo.closeSync(srcFd);
  
      // Cleanup temp files: print service has finished reading, delete to free storage
      fileIo.unlinkSync(tempPath);
      fileIo.unlinkSync(outPath);
  
      print.notifyWatermarkComplete(jobId, print.WatermarkHandleResult.WATERMARK_HANDLE_SUCCESS);
      hilog.info(DOMAIN, TAG, `Watermark success. jobId=${jobId}`);
    } catch (err) {
      hilog.error(DOMAIN, TAG, `Watermark failed. jobId=${jobId},  Code: ${err.code}, message: ${err.message}.`);
      print.notifyWatermarkComplete(jobId, print.WatermarkHandleResult.WATERMARK_HANDLE_FAILURE);
    } finally {
      // Important: close fd after callback to avoid handle leak.
      fileIo.close(fd);
    }
  }
  ```
3. Initialize the **guard** object of [FileGuard](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#fileguard) and call the [offPrintStartup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#offprintstartup) API to unsubscribe from printing service startup events.
  ```
  const TAG: string = 'FileGuard_PrintStartUp';
  const DOMAIN: number = 0x0000;
  
  // ...
  /**
   * Unsubscribe from printing service startup events.
   */
  function testOffPrintStartup() {
    try {
      hilog.info(DOMAIN, TAG, `offPrintStartup start.`);
      let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
      guard.offPrintStartup(() => {
        unregisterWatermark();
      });
    } catch (e) {
      hilog.error(DOMAIN, TAG, `Failed to cancel listen print-startup.`);
    }
  }
  
  function unregisterWatermark() {
    try {
      print.unregisterWatermarkCallback();
      hilog.info(DOMAIN, TAG, `Succeeded in unregistering Watermark.`);
    } catch (err) {
      hilog.error(DOMAIN, TAG, `Failed to unregister Watermark. Code: ${err.code}, message: ${err.message}.`);
    }
  }
  ```
