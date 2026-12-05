---
title: "Cross-Device Pasteboard"
source: https://developer.huawei.com/consumer/en/doc/doccenter-advanced-features/bpta-distributed-pasteboard-cast
fileName: bpta-distributed-pasteboard-cast
lang: en
section: "Best practices > Advanced feature development > Technological Innovation > Hopping > Multi-Device Collaboration"
updated: "2026-11-23 13:48:16"
---
# Cross-Device Pasteboard

Pasteboards are classified into local pasteboards and cross-device pasteboards. Local pasteboards allow users to copy and paste content within a device, and cross-device pasteboards allow users to copy and paste content across devices.

In multi-device scenarios, cross-device pasteboard enables the user to copy a piece of text in the app of device A and paste it to the app of device B, achieving efficient content sharing among multiple devices.

During development of a browser app or a rich-text editing app such as memo, notes, and email, cross-device pasteboard is accessible, improving user experience.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/AY2jr4IVSc67BVoX3rkeJg/en-us_image_0000002795406050.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=58E801659CA88CFFBE28126AB51EBEF306A034C66A432497A9D5F8D1559210E4)

#### Working Principles

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/q_tLFlMNTGOOE1QC-A3kQg/en-us_image_0000002824004183.png?HW-CC-KV=V1&HW-CC-Date=20261205T130726Z&HW-CC-Expire=31536000000&HW-CC-Sign=CF07D5FA1239992A5DE03079395C4914F8DE6D14E9B3BC39520A866B8C3EE124)

1. A user copies data on device A.

2. The system pasteboard service processes and synchronizes relevant data. You are unaware of this process.

3. The user pastes data from device A on device B.

#### Constraints

| Device Version | Constraints |
| --- | --- |
| HarmonyOS NEXT Developer Preview0 or later | The cross-device pasteboard feature must be enabled on both devices.The same HUAWEI ID is logged on both devices.Wi-Fi and Bluetooth must be enabled on both devices.Both devices need to be unlocked and the screens need to be turned on during the process. |

#### API Description

Before developing a specific feature, read [reference documents](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-pasteboard) to obtain the detailed API description.

| API | Description |
| --- | --- |
| getSystemPasteboard(): SystemPasteboard | Obtains a system pasteboard object. |
| createData(mimeType: string, value: ValueType): PasteData | Creates a pasteboard content object of the custom type. |
| setData(data: PasteData): Promise<void> | Writes data to the system pasteboard. This API uses a promise to return the result. |
| getData(callback: AsyncCallback<PasteData>): void | Obtains data from the system pasteboard. This API uses an asynchronous callback to return the result. To use a custom component to access the pasteboard in the background, the app must have the **ohos.permission.READ_PASTEBOARD** permission. |
| getRecordCount(): number | Obtains the number of data records in the pasteboard. |
| getPrimaryMimeType(): string | Obtains the data type of the first record in the pasteboard. |
| getPrimaryText(): string | Obtains the plain text of the first record. |

#### Development Example

Data copied for the across-device operation is valid within two minutes.

- On device A, data is copied and written to the pasteboard service.
  ```
  import pasteboard from '@ohos.pasteboard';
  import { BusinessError } from '@ohos.base';
  export async function setPasteDataTest(): Promise<void> {
      let text: string = 'hello world';
      let pasteData: pasteboard.PasteData = pasteboard.createData(pasteboard.MIMETYPE_TEXT_PLAIN, text);
      let systemPasteBoard: pasteboard.SystemPasteboard = pasteboard.getSystemPasteboard();
      await systemPasteBoard.setData(pasteData).catch((err: BusinessError) => {
          console.error(`Failed to set pastedata. Code: ${err.code}, message: ${err.message}`);
      });
  }
  ```
- On device B, data is pasted and read from the pasteboard.
  ```
  import pasteboard from '@ohos.pasteboard';
  import { BusinessError } from '@ohos.base';
  // On device B, data is pasted and read from the pasteboard.
  export async function getPasteDataTest(): Promise<void> {
      let systemPasteBoard: pasteboard.SystemPasteboard = pasteboard.getSystemPasteboard();
      systemPasteBoard.getData((err: BusinessError, data: pasteboard.PasteData) => {
          if (err) {
              console.error(`Failed to get pastedata. Code: ${err.code}, message: ${err.message}`);
              return;
          }
          // Process the data, such as obtaining the data type and number of records in the pasteboard.
          let recordCount: number = data.getRecordCount(); // Obtain the number of records in the pasteboard.
          let types: string = data.getPrimaryMimeType(); // Obtain the type of the data in the pasteboard.
          let primaryText: string = data.getPrimaryText(); // Obtain the content of the data in the pasteboard.
      });
  }
  ```
