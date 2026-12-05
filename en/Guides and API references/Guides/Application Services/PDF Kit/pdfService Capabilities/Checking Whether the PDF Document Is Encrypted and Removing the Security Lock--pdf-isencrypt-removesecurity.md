---
title: "Checking Whether the PDF Document Is Encrypted and Removing the Security Lock"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/pdf-isencrypt-removesecurity
fileName: pdf-isencrypt-removesecurity
lang: en
section: "Guides and API references > Guides > Application Services > PDF Kit > pdfService Capabilities"
updated: "2026-12-02 11:49:13"
---
# Checking Whether the PDF Document Is Encrypted and Removing the Security Lock

PDF Kit can check whether a PDF document is encrypted and remove the PDF security lock.

#### API Description

| API Name | Description |
| --- | --- |
| [isEncrypted](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#isencrypted)(path: string): boolean | Checks whether the current document is encrypted. |
| [removeSecurity](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#removesecurity)(): boolean | Removes document security lock. |

#### Sample Code

1. Call the **isEncrypted** method to check whether the PDF document is encrypted.
2. If the PDF document is encrypted, call the **removeSecurity** method to remove the security lock of the PDF document.

```
import { pdfService } from '@kit.PDFKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
// ...

@Entry
@Component
struct SecurityPage {
  private context = this.getUIContext().getHostContext() as Context;
  private loadResult: pdfService.ParseResult = pdfService.ParseResult.PARSE_ERROR_FORMAT;
  private password: string = '123456';

  aboutToAppear(): void {
    let filePath = this.context.resourceDir + '/input.pdf';
    (async () => {
      let doc = new pdfService.PdfDocument();
      this.loadResult = await doc.loadDocument(filePath);
      doc.releaseDocument();
    })()
  }

  build() {
    Stack({ alignContent: Alignment.TopStart }) {
      Column({ space: 10 }) {
        // ...
        Row({ space: 10 }) {
          Button('isEncryptedAndRemoveSecurity')
            .onClick(() => {
              if (this.loadResult === pdfService.ParseResult.PARSE_SUCCESS) {
                let inputPath = this.context.resourceDir + '/input.pdf';
                let tmpPath = this.context.filesDir + '/tmp.pdf';
                let tmp1Path = this.context.filesDir + '/tmp1.pdf';
                let doc = new pdfService.PdfDocument();
                // Load the original PDF document.
                doc.loadDocument(inputPath);
                // Set a password to encrypt the document.
                doc.setPdfPassword(this.password);
                // Save the encrypted document to tmp.pdf.
                doc.saveDocument(tmpPath);
                // Check whether tmp.pdf is encrypted.
                let isTmpEncrypted = doc.isEncrypted(tmpPath);
                hilog.info(0x0000, 'testTag', 'isTmpEncrypted: %{public}s', isTmpEncrypted.toString());
                doc.releaseDocument();
                // Load the encrypted tmp.pdf.
                doc.loadDocument(tmpPath, this.password);
                // Remove the password.
                doc.removeSecurity();
                // Save the document without a password to tmp1.pdf.
                doc.saveDocument(tmp1Path);
                // Check whether the password has been removed from tmp1.pdf.
                let isTmp1Encrypted = doc.isEncrypted(tmp1Path);
                hilog.info(0x0000, 'testTag', 'isTmp1Encrypted: %{public}s', isTmp1Encrypted.toString());
              }
            })
        }
      }
      .alignItems(HorizontalAlign.Start)
      .padding(10)
    }
    .width('100%').height('100%')
  }
}
```
