---
title: "Metadata Binding Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/metadatabinding-guidelines
fileName: metadatabinding-guidelines
lang: en
section: "Guides and API references > Guides > System > Hardware > Multimodal Awareness Kit"
updated: "2026-12-02 11:52:49"
---
# Metadata Binding Development

#### Overview

Metadata binding allows the system to map the content browsed by the current user to the [App Linking link](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/applinking-introduction) provided by a third-party application and save the association.

For detailed API introduction, refer to [@ohos.multimodalAwareness.metadataBinding (Metadata Binding)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-awareness-metadatabinding).

#### Overview

A third-party application can use metadata binding to map an App Linking link to the system application or service that calls the API. For example, when a user browses a product in an e-commerce application and saves a screenshot of the product image, the system records the mapping between the image and the App Linking link provided by the e-commerce application. When the user browses the image again and actively triggers the Celia screen recognition capability, the system reminds the user whether to return to the e-commerce application to view the product details. The reminder style is configured by Celia.

#### Demonstration Example

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/QnCjKf29Qb6raj5SlXtenQ/en-us_image_0000002800269854.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130442Z&HW-CC-Expire=31536000000&HW-CC-Sign=AE0284BEC052C999B79B9AFDA0BD42672F15128C771840D09F1E3C0B89F37C62)

#### Available APIs

- The initial APIs of this module are supported since API version 18. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- This module supports metadata binding.

| Name | Description |
| --- | --- |
| [submitMetadata](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-awareness-metadatabinding#metadatabindingsubmitmetadata)(metadata: string): void; | Passes the HarmonyOS App Linking link to be encoded from a third-party app to the multimodal awareness service, which determines the appropriate time to deliver the content to the system app that calls the encoding API. |
| [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-awareness-metadatabinding#metadatabindingonoperationsubmitmetadata)(type: 'operationSubmitMetadata', bundleName: string, callback: Callback<number>): void; | Subscribes to system events to obtain encoded content. The app registers a callback, and the encoded content is returned when the event occurs. |
| [off](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-awareness-metadatabinding#metadatabindingoffoperationsubmitmetadata)(type: 'operationSubmitMetadata', bundleName: string, callback?: Callback<number>): void; | Unsubscribes from system events for obtaining encoded content. This API cancels the registered callback. |

#### Constraints

- Encoding fails if a HarmonyOS App Linking URL exceeds 128 bytes, and a screenshot is taken to save the original image.

#### How to Develop

1. Import the related modules.
  ```
  import { metadataBinding } from '@kit.MultimodalAwarenessKit';
  import { BusinessError, Callback } from '@kit.BasicServicesKit';
  ```
2. Define the metadata binding service callback and the bundle name. The function receives the encoded content returned.
  ```
  let callback : Callback<number> = (event: number) => {};
  let bundleName: string = 'com.example.app';
  ```
3. Subscribe to the metadata binding service.
  ```
  try {
    metadataBinding.on('operationSubmitMetadata', bundleName, callback);
    console.info('on succeeded');
    // ...
  } catch (err) {
    let error = err as BusinessError;
    console.error('Register event error and err code is ' + error.code);
    // ...
  }
  ```
4. Provide the App Linking link.
  ```
  let metadata: string = 'sample metadata';
  try {
    metadataBinding.submitMetadata(metadata);
    // ...
  } catch (err) {
    let error = err as BusinessError;
    console.error('Submit metadata error and err code is ' + error.code);
    // ...
  }
  ```
5. Unsubscribe from the metadata binding service.
  ```
  try {
    metadataBinding.off('operationSubmitMetadata', bundleName, callback);
    console.info('off succeeded');
    // ...
  } catch (err) {
    let error = err as BusinessError;
    console.error('Unregister event error and err code is ' + error.code);
    // ...
  }
  ```
