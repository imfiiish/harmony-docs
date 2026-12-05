---
title: "Sharing Content Between a Phone and a PC/2-in-1 Device or Tablet"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/knock-share-pc-phones-mutually
fileName: knock-share-pc-phones-mutually
lang: en
section: "Guides and API references > Guides > Application Services > Share Kit > Tap to Transfer > Tap to Transfer Between a Phone and a PC/2-in-1 Device"
updated: "2026-12-02 11:49:36"
---
# Sharing Content Between a Phone and a PC/2-in-1 Device or Tablet

A phone and a PC/2-in-1 device can share content with each other. For details, please refer to [Sharing Content](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/knock-share-between-phones-content).

Starting from version 6.1.0(23), a phone and a tablet can share content with each other. For details, please refer to [Sharing Content](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/knock-share-between-phones-content).

#### Obtaining the Tap Coordinates

Starting from version 26.0.0, when a tap event is triggered between a phone and a PC/2-in-1 device or tablet, the PC/2-in-1 device or tablet can retrieve the tap coordinates from the event callback. These coordinates are relative to the top-left corner of the screen as the origin. You can implement distinct service gic based on the specific location of the tap, for example, inserting an image at a designated position within a document, or selecting a specific image inside a window.

```
import { uniformTypeDescriptor as utd } from '@kit.ArkData';
import { harmonyShare, systemShare } from '@kit.ShareKit';
import { fileUri } from '@kit.CoreFileKit';
import { common } from '@kit.AbilityKit';

@Component
export default struct Index {
  @State knockShareScreenX: number | undefined = undefined;
  @State knockShareScreenY: number | undefined = undefined;
  @State dataReceiveScreenX: number | undefined = undefined;
  @State dataReceiveScreenY: number | undefined = undefined;

  aboutToAppear(): void {
    this.knockShareListening();
  }

  private knockShareListening() {
    harmonyShare.on('knockShare', this.knockShareCallback);

    let capabilityRegistry: harmonyShare.RecvCapabilityRegistry = {
      windowId: 999, // This is only an example. Replace it with the correct window ID.
      capabilities: [{ // Set the data types and quantity supported by the receiver.
        utd: utd.UniformDataType.IMAGE,
        maxSupportedCount: 1
      }]
    }
    harmonyShare.on('dataReceive', capabilityRegistry, this.dataReceiveCallback);
  }

  private knockShareCallback = (sharableTarget: harmonyShare.SharableTarget) => {
    let uiContext: UIContext = this.getUIContext();
    let contextFaker: Context = uiContext.getHostContext() as Context;
    let filePath = contextFaker.filesDir + '/exampleKnock1.jpg'; // This is only an example. Replace it with the actual file path.
    let shareData: systemShare.SharedData = new systemShare.SharedData({
      utd: utd.UniformDataType.JPEG,
      uri: fileUri.getUriFromPath(filePath),
      thumbnailUri: fileUri.getUriFromPath(filePath)
    });
    let sharableTargetInfo = sharableTarget.getInfo(); // Obtain the screen information using the getInfo method.
    this.knockShareScreenX = sharableTargetInfo.coordinate?.screenX;
    this.knockShareScreenY = sharableTargetInfo.coordinate?.screenY;
    sharableTarget.share(shareData);
  }

  private dataReceiveCallback = (receivableTarget: harmonyShare.ReceivableTarget) => {
    let uiContext: UIContext = this.getUIContext();
    let context = uiContext.getHostContext() as common.UIAbilityContext;
    let sandboxUri = fileUri.getUriFromPath(context.filesDir);
    let receivableTargetInfo = receivableTarget.getInfo(); // Obtain the screen information using the getInfo method.
    this.dataReceiveScreenX = receivableTargetInfo.coordinate?.screenX;
    this.dataReceiveScreenY = receivableTargetInfo.coordinate?.screenY;
    receivableTarget.receive(sandboxUri, {
      onDataReceived: (sharedData: systemShare.SharedData) => {
        // do something.
      },
      onResult: (resultCode: harmonyShare.ShareResultCode) => {
        if (resultCode === harmonyShare.ShareResultCode.SHARE_SUCCESS) {
          // do something.
        }
      }
    });
  }

  build() {
  }
}
```
