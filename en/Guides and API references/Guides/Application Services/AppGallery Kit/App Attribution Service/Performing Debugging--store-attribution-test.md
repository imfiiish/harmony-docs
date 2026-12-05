---
title: "Performing Debugging"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-attribution-test
fileName: store-attribution-test
lang: en
section: "Guides and API references > Guides > Application Services > AppGallery Kit > App Attribution Service"
updated: "2026-12-02 11:49:12"
---
# Performing Debugging

The app attribution service provides the debugging capability. You can perform debugging by calling the debugging API to ensure a smooth interworking process and verify the basic capabilities of attribution postback, thereby improving efficiency.

#### Use Cases

The debugging capability supports the following scenarios:

- Verify the correctness of an API call.
  The debugging API can be called to verify the API request and service logic, for example, to verify parameters and signatures. Error codes are provided for you to locate any problems.
- Trigger attribution result postback.
  After configuring attribution data, you can call the debugging API to trigger attribution result postback in real time, thereby verifying the complete attribution process.

#### API Description

The app attribution service provides the following debugging-related APIs. For details, please refer to the [API reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-attributiontestmanager).

| API | Description |
| --- | --- |
| validateSource(adSourceInfo: AdSourceInfo, publicKey: string): Promise<void> | Verifies the attribution sources; used by media apps and distribution platforms to verify the validity of the input parameter **adSourceInfo**. |
| setPostback(postbackInfo: PostbackInfo): Promise<void> | Sets the attribution result, allowing you to: - Verify the validity of **triggerData**. - Configure the postback data used for debugging. |
| flushPostbacks(adTechId: string): Promise<void> | Triggers attribution postback in a proactive and real-time manner, allowing you to verify the logic for receiving and processing postback data. |

#### Development Procedure

#### Verifying Attribution Sources

1. Import required modules.
  ```
  import { BusinessError, deviceInfo } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { SignUtil } from '../common/utils/SignUtil';
  import { util } from '@kit.ArkTS';
  // ...
  import { attributionTestManager } from '@kit.AppGalleryKit';
  ```
2. Construct input parameters: [AdSourceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-attributiontestmanager#adsourceinfo) and **publickey**.
  ```
  // Public key and the corresponding private key provided during role registration on the cloud platform of the app attribution service.
  let privateKey: string = '';
  let publicKey: string = '';
  // You can enter a virtual adTechId. The value must contain eight characters.
  let adTechId: string = '2A3B4C5D';
  // ID of the ad task created by the ad platform.
  // Starting from API version 12, the value of campaignId cannot exceed six characters.
  // Starting from API version 22, the value of campaignId cannot exceed nine characters.
  let campaignId: string = '';
  let osApiVersion: number = deviceInfo.sdkApiVersion;
  if (osApiVersion >= 22) {
      campaignId = '123456789';
  } else {
      campaignId = '123456';
  }
  // ID of the developer's app released on AppGallery, without letter C.
  let destinationId: string = '12345678';
  // ID of the attribution monitoring platform.
  let mmpIds: string[] = ['abcd1234', 'abcd5678'];
  // Business information relevant to the distribution platform.
  let serviceTag: string = 'testServiceTag';
  // Random string without hyphens (-), used for signature calculations.
  let nonce: string = util.generateRandomUUID().replace(/-/g, '');
  // Timestamp.
  let timestamp: number = Date.now()
  let adSourceInfo: attributionTestManager.AdSourceInfo = {
      adTechId: adTechId,
      campaignId: campaignId,
      destinationId: destinationId,
      // Impression.
      sourceType: attributionTestManager.SourceType.IMPRESSION,
      mmpIds: mmpIds,
      serviceTag: serviceTag,
      nonce: nonce,
      timestamp: timestamp,
      // Signature.
      signature: await SignUtil.getSign(this.getUIContext(),
          SignUtil.genSignContent(adTechId, campaignId, destinationId, mmpIds, serviceTag, nonce, timestamp),
          privateKey)
  };
  ```
3. Call the [attributionTestManager.validateSource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-attributiontestmanager#attributiontestmanagervalidatesource) method to verify attribution sources.
  ```
  try {
      // ...
      await attributionTestManager.validateSource(adSourceInfo, publicKey);
      hilog.info(0, TAG, 'validateSource success.');
      // ...
  } catch (error) {
      hilog.error(0, TAG, `validateSource error. code is ${error.code}, message is ${error.message}`);
      // ...
  }
  ```

#### Configuring Attribution Result Postback

1. Import required modules.
  ```
  import { BusinessError, deviceInfo } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  // ...
  import { attributionTestManager } from '@kit.AppGalleryKit';
  ```
2. Construct an input parameter [PostbackInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-attributiontestmanager#postbackinfo).
  ```
  // ID of the ad task created by the ad platform.
  // Starting from API version 12, the value of campaignId cannot exceed six characters.
  // Starting from API version 22, the value of campaignId cannot exceed nine characters.
  let campaignId: string = '';
  let osApiVersion: number = deviceInfo.sdkApiVersion;
  if (osApiVersion >= 22) {
      campaignId = '123456789';
  } else {
      campaignId = '123456';
  }
  let postbackInfo: attributionTestManager.PostbackInfo = {
      // Attribution role ID of a distribution platform, which is allocated by the app attribution service during role registration on the cloud platform of the app attribution service.
      adTechId: '2A3B4C5D',
      campaignId: campaignId,
      // ID of the developer's app released on AppGallery, without letter C.
      destinationId: '12345678',
      // Media app ID.
      sourceId: '12345678',
      // Business information relevant to the distribution platform.
      serviceTag: 'testServiceTag',
      triggerData: 123,
      businessScene: 5,
      // Server URL for postback.
      postbackUrl: 'xxx.com'
  };
  ```
3. Call the [attributionTestManager.setPostback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-attributiontestmanager#attributiontestmanagersetpostback) method to set the attribution result data to be posted back.
  ```
  try {
      // ...
      await attributionTestManager.setPostback(postbackInfo);
      hilog.info(0, TAG, 'setPostback success.');
      // ...
  } catch (error) {
      hilog.error(0, TAG, `setPostback error. code is ${error.code}, message is ${error.message}`);
      // ...
  }
  ```

#### Triggering Attribution Result Postback

1. Import required modules.
  ```
  import { BusinessError, deviceInfo } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  // ...
  import { attributionTestManager } from '@kit.AppGalleryKit';
  ```
2. Construct the **adTechId** parameter.
  ```
  let adTechId: string = '2A3B4C5D';
  ```
3. Call the [attributionTestManager.flushPostbacks](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-attributiontestmanager#attributiontestmanagerflushpostbacks) method to trigger the postback of attribution results.
  ```
  try {
      // ...
      await attributionTestManager.flushPostbacks(adTechId);
      hilog.info(0, TAG, 'flushPostbacks success.');
      // ...
  } catch (error) {
      hilog.error(0, TAG, `flushPostbacks error. code is ${error.code}, message is ${error.message}`);
      // ...
  }
  ```
