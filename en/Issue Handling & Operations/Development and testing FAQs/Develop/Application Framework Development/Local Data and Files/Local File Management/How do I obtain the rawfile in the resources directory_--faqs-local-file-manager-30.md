---
title: "How do I obtain the rawfile in the resources directory?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-file-manager-30
fileName: faqs-local-file-manager-30
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local File Management"
updated: "2026-05-15 01:46:56"
---
# How do I obtain the rawfile in the resources directory?

You can obtain the rawfile content in the **resources/rawfile** directory through the [getRawFileContent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resource-manager#getrawfilecontent9) API in the [@ohos.resourceManager (Resource Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resource-manager) module. The sample code is as follows:

```
import { fileIo } from '@kit.CoreFileKit';

@Component
export struct GetRawfile {
  @State message: string = 'Hello World';

  aboutToAppear(): void {
    this.getUIContext().getHostContext()?.resourceManager.getRawFileContent('test.txt', (_err, value) => {
      if (_err) {
        console.error('Failed to get raw file:', _err);
        return;
      }
      let fileBuffer: ArrayBufferLike = value.buffer;
      let context = this.getUIContext()
        .getHostContext(); // Obtain the application sandbox path for storing temporary files, and perform null checking
      let filePath = context!.filesDir + '/test.txt';
      console.info('testTag-filePath:' + filePath);
      let file = fileIo.openSync(filePath, fileIo.OpenMode.READ_WRITE | fileIo.OpenMode.CREATE);
      let writeLen = fileIo.writeSync(file.fd, fileBuffer);
      console.info('testTag-write data to file succeed and size is:' + writeLen);
      fileIo.closeSync(file);
    });
  }

  build() {
    RelativeContainer() {
      Text(this.message)
        .id('RawfileHelloWorld')
        .fontSize(50)
        .fontWeight(FontWeight.Bold)
        .alignRules({
          center: { anchor: '__container__', align: VerticalAlign.Center },
          middle: { anchor: '__container__', align: HorizontalAlign.Center }
        })
    }
    .height('100%')
    .width('100%')
  }
}
```
