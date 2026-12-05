---
title: "Activating a Transportation Card"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/wallet-transport-operation
fileName: wallet-transport-operation
lang: en
section: "Guides and API references > Guides > Application Services > Wallet Kit > Transportation Card"
updated: "2026-12-02 11:48:57"
---
# Activating a Transportation Card

The transportation card activation process consists of four steps: obtaining the card activation entry, checking whether a card can be added, generating and paying an order, and activating the card. For details about the relevant APIs, please refer to [Wallet Kit APIs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-wallettransitcard).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/V8ZyAqO6QAqOUXmLaYGvKg/en-us_image_0000002800110680.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=D3074D70A9DED0939978F2A4024BC3830A1AE05717192F7F32C26755AEA8942D)

- After your app is started, it calls the [getCardMetadataInDevice](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-wallettransitcard#getcardmetadataindevice) API to obtain the information about transportation cards that can be accessed by the app on a specified device. The result is returned in an array. If the returned array is empty, your app does not have any accessible transportation cards on this device and does not need to display the card activation entry. If the returned array is not empty, your app displays a proper page based on the actual transportation card information. If the transportation card information includes the card number and balance, the card has been activated, and your app can directly display the transportation card information. Otherwise, your app can display the card activation entry.
- When a user requests to activate a transportation card, your app calls the [canAddTransitCard](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-wallettransitcard#canaddtransitcard) API to pass the issuer ID and device ID. HUAWEI Wallet checks whether the card activation conditions are met on this device. If the conditions are not met, HUAWEI Wallet returns an error code (see [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-error-code) for details) and displays the error message to the user. If the conditions are met, HUAWEI Wallet returns the card activation credential data (**addCardOpaqueData**).
- After obtaining **addCardOpaqueData**, your app submits it together with the card activation and first top-up information to your server to generate an order for card activation and first top-up. Please note that **addCardOpaqueData** needs to be associated with the order for storage. Your server submits the order to the payment service provider. After the user completes the payment, your server receives a payment completion notification from the payment service provider. Then your server delivers the order data of card activation and first top-up, including **addCardOpaqueData**, to the SP TSM server of the card issuing company.
- After confirming that the order is paid, your app calls the [addTransitCard](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-wallettransitcard#addtransitcard) API to pass **addCardOpaqueData** and **serverOrderId** to activate the card. The user will be redirected to the HUAWEI Wallet page to complete card activation. After the card is activated successfully, your app page will be displayed containing the basic card data, including the card number and balance information. If a failure occurs during card activation, HUAWEI Wallet automatically retries. If the retry fails, HUAWEI Wallet automatically initiates a rollback to apply for a refund.

#### Development Procedure

1. Obtain the list of transportation cards that can be activated on a device.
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
2. Obtain **addCardOpaqueData** for card activation.
  Select a transportation card and call the [canAddTransitCard](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-wallettransitcard#canaddtransitcard) API to obtain **addCardOpaqueData** for card activation.
  ```
  import { common } from '@kit.AbilityKit';
  import { walletTransitCard } from '@kit.WalletKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  @Entry
  @Component
  struct Index {
    private transitCardClient: walletTransitCard.TransitCardClient = new walletTransitCard.TransitCardClient(this.getUIContext().getHostContext() as common.UIAbilityContext, 'callerId');
  
    async canAddTransitCard() {
      // the issuerId returned by the getCardMetadataInDevice interface
      const issuerId = 'issuerId';
      // the specifiedDeviceId returned by the getCardMetadataInDevice interface
      const specifiedDeviceId = 'specifiedDeviceId';
      this.transitCardClient.canAddTransitCard(issuerId, specifiedDeviceId).then((result) => {
        console.info(`Succeeded in canning AddTransitCard`);
        // save the result as the input parameter addCardOpaqueData of addTransitCard.
      }).catch((err: BusinessError) => {
        console.error(`Failed to can AddTransitCard, code:${err.code}, message:${err.message}`);
      })
    }
  
    build() {
      // your application UI
    }
  }
  ```
3. Activate the transportation card.
  Use **addCardOpaqueData** obtained in step 2 to call the [addTransitCard](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/wallet-wallettransitcard#addtransitcard) API to activate the transportation card.
  ```
  import { common } from '@kit.AbilityKit';
  import { walletTransitCard } from '@kit.WalletKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  @Entry
  @Component
  struct Index {
    private transitCardClient: walletTransitCard.TransitCardClient = new walletTransitCard.TransitCardClient(this.getUIContext().getHostContext() as common.UIAbilityContext, 'callerId');
  
    async addTransitCard() {
      // order ID generated after payment in a developer's app, which is implemented by the developer
      let serverOrderId = 'serverOrderId';
      // the addCardOpaqueData returned by step 2
      let addCardOpaqueData = 'addCardOpaqueData';
      this.transitCardClient.addTransitCard(addCardOpaqueData, serverOrderId).then((result) => {
        console.info(`Succeeded in adding TransitCard`);
      }).catch((err: BusinessError) => {
        console.error(`Failed to add TransitCard, code:${err.code}, message:${err.message}`);
      })
    }
  
    build() {
      // your application UI
    }
  }
  ```
