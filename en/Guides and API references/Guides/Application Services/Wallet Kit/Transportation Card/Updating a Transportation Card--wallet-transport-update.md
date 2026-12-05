---
title: "Updating a Transportation Card"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/wallet-transport-update
fileName: wallet-transport-update
lang: en
section: "Guides and API references > Guides > Application Services > Wallet Kit > Transportation Card"
updated: "2026-12-02 11:49:14"
---
# Updating a Transportation Card

Transportation card data such as the validity period can be updated. The update involves three steps: card display, update order generation, and update initiation. For details about the relevant APIs, please refer to [Wallet Kit APIs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-wallettransitcard).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/dTHSlc3EQBOgi26gBbpxrg/en-us_image_0000002828670505.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=31E4975D6986CB56DE94A9A35543E926B8C62867D8D5FE77C11C304FF1057023)

- After your app is started, it calls the [getCardMetadataInDevice](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-wallettransitcard#getcardmetadataindevice) API to obtain the information about transportation cards that can be accessed by the app on a specified device. The result is returned in an array. If the returned array is empty, your app does not have any accessible transportation cards on this device and does not need to display the card activation entry. If the returned array is not empty, your app displays a proper page based on the actual transportation card information. If the transportation card information includes the card number and balance, the card has been activated, and your app can directly display the transportation card information. Otherwise, your app can display the card activation entry.
- When a user requests to update a transportation card, your app sends an update order generation request to your server.
- Your app calls the [updateTransitCard](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-wallettransitcard#updatetransitcard) API to update the transportation card. If the update fails due to an exception, your app will receive an error code. For details, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-error-code).

#### Development Procedure

1. Obtain the list of activated transportation cards on a device.
  During **TransitCardClient** initialization, the second input parameter **callerId** of the construction method is the ID of the API caller. You can contact the Wallet Kit operations personnel to obtain the caller ID when applying for the transportation card service.
  ```
  import { common } from '@kit.AbilityKit';
  import { walletTransitCard } from '@kit.WalletKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  @Entry
  @Component
  struct Index {
    private transitCardClient: walletTransitCard.TransitCardClient = new walletTransitCard.TransitCardClient(this.getUIContext().getHostContext() as common.UIAbilityContext, 'callerId');
  
    async getCardMetadataInDevice() {
      this.transitCardClient.getCardMetadataInDevice(walletTransitCard.DeviceType.DEVICE_PHONE).then((result) => {
        console.info(`Succeeded in getting cardMetadataInDevice`);
      }).catch((err: BusinessError) => {
        console.error(`Failed to get CardMetadataInDevice, code:${err.code}, message:${err.message}`);
      })
    }
  
    build() {
      // your application UI
    }
  }
  ```
2. Update the transportation card.
  ```
  import { common } from '@kit.AbilityKit';
  import { walletTransitCard } from '@kit.WalletKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  @Entry
  @Component
  struct Index {
    private transitCardClient: walletTransitCard.TransitCardClient = new walletTransitCard.TransitCardClient(this.getUIContext().getHostContext() as common.UIAbilityContext, 'callerId');
  
    async updateTransitCard() {
      // number of the enabled traffic card returned by the step 1
      const logicalCardNumber = 'logicalCardNumber';
      // the specifiedDeviceId returned by the step 1
      const specifiedDeviceId = 'specifiedDeviceId';
      // order ID generated after payment in a developer's app, which is implemented by the developer
      const serverOrderId = 'serverOrderId';
      this.transitCardClient.updateTransitCard(logicalCardNumber, specifiedDeviceId, serverOrderId).then(() => {
        console.info(`Succeeded in updating TransitCard`);
      }).catch((err: BusinessError) => {
        console.error(`Failed to update TransitCard, code:${err.code}, message:${err.message}`);
      })
    }
  
    build() {
      // your application UI
    }
  }
  ```
