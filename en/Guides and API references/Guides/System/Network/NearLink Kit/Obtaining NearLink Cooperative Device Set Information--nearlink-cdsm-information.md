---
title: "Obtaining NearLink Cooperative Device Set Information"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/nearlink-cdsm-information
fileName: nearlink-cdsm-information
lang: en
section: "Guides and API references > Guides > System > Network > NearLink Kit"
updated: "2026-12-02 11:52:50"
---
# Obtaining NearLink Cooperative Device Set Information

#### Use Cases

NearLink cooperative device set information can be obtained since 6.1.1(24).

A cooperative device set is a whole that consists of multiple member devices collaborating to provide specific services. For example, a pair of NearLink earphones consists of a left earphone and a right earphone. When paired peripherals belong to a cooperative device set, the [getPairedDevices](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-manager#getpaireddevices) API can only be used to obtain information about the first paired member device in the set, and information about other member devices cannot be directly obtained. As a user of the set, you can obtain complete information about all member devices in the cooperative device set by actively querying or subscribing to notifications.

#### API Description

Describes how to obtain the information about the cooperative device set, and actively query and subscribe to information changes.

| API | Description |
| --- | --- |
| [createCdsmClient](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-cdsm#createcdsmclient)(address: string): [CdsmClient](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-cdsm#cdsmclient) | Creates a client instance for a cooperative device set. |
| [getCdsmInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-cdsm#getcdsminfo)(): [CdsmInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-cdsm#cdsminfo) | Actively queries information about all member devices in a cooperative device set. |
| [onCdsmInfoChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-cdsm#oncdsminfochange)(callback: Callback<CdsmInfo>): void | Subscribes to the event of changes in the cooperative device set of a remote device. This API uses a callback to return the result asynchronously. |
| [offCdsmInfoChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-cdsm#offcdsminfochange)(callback?: Callback<CdsmInfo>): void | Unsubscribes from the event of changes in the cooperative device set of a remote device. This API uses a callback to return the result asynchronously. |

#### Development Procedure

1. Import required modules.
  ```
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { cdsm, manager, remoteDevice } from '@kit.NearLinkKit';
  ```
2. Create a client instance for the cooperative device set. The **addr** parameter is the device address obtained through [getPairedDevices](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-manager#getpaireddevices) from a device that is a member of the cooperative device set.
  ```
  @State deviceAddress: string = '00:11:22:33:AA:FF';
  cdsmClient: cdsm.CdsmClient | null = null;
  // ...
  try {
    this.cdsmClient = cdsm.createCdsmClient(this.deviceAddress);
    hilog.info(this.domainId, this.logTag, `Create CDSM client: ${JSON.stringify(this.cdsmClient)}`);
    // ...
  } catch (err) {
    hilog.error(this.domainId, this.logTag,
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
3. Actively queries information about all member devices in a cooperative device set.
  ```
  try {
    if (this.cdsmClient) {
      let cdsmInformation: cdsm.CdsmInfo = this.cdsmClient.getCdsmInfo();
      hilog.info(this.domainId, this.logTag, `CDSM info: ${JSON.stringify(cdsmInformation)}`);
      // ...
    }
  } catch (err) {
    hilog.error(this.domainId, this.logTag,
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
4. Subscribe to information changes of member devices in a cooperative device set through registration.
  ```
  let cdsmCallback: (data: cdsm.CdsmInfo) => void = (data: cdsm.CdsmInfo) => {
    hilog.info(this.domainId, this.logTag, `CDSM info changed: ${JSON.stringify(data)}`);
    // ...
  };
  try {
    if (this.cdsmClient) {
      this.cdsmClient.onCdsmInfoChange(cdsmCallback);
      // ...
    }
  } catch (err) {
    hilog.error(this.domainId, this.logTag,
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
5. Unsubscribe from information change events of member devices in the cooperative device set.
  ```
  try {
    if (this.cdsmClient) {
      this.cdsmClient.offCdsmInfoChange();
      // ...
    }
  } catch (err) {
    hilog.error(this.domainId, this.logTag,
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
