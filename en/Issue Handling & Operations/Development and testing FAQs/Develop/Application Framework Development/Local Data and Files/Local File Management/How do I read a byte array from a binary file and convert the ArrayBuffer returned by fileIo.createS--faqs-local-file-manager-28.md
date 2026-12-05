---
title: "How do I read a byte array from a binary file and convert the ArrayBuffer returned by fileIo.createStreamSync to number[]?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-file-manager-28
fileName: faqs-local-file-manager-28
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local File Management"
updated: "2026-05-15 01:46:56"
---
# How do I read a byte array from a binary file and convert the ArrayBuffer returned by fileIo.createStreamSync to number[]?

```
@Component
export struct ArrayBufferConversionArray {
  @State fileLength: number = 10;
  private tempData: number[] = [];

  aboutToAppear(): void {
    // Convert ArrayBuffer to a number array
    let arrayBuffer: ArrayBuffer = new ArrayBuffer(this.fileLength);
    let dataView: DataView = new DataView(arrayBuffer);
    for (let index = 0; index < this.fileLength; index++) {
      this.tempData[index] = dataView.getInt8(index);
    }
    console.info(this.tempData.toString());
  }

  build() {
    RelativeContainer() {
      Text(this.tempData.toString())
        .id('ArrayBufferHelloWorld')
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
