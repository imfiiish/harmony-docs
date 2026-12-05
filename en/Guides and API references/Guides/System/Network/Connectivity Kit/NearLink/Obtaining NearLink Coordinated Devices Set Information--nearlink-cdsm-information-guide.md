---
title: "Obtaining NearLink Coordinated Devices Set Information"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/nearlink-cdsm-information-guide
fileName: nearlink-cdsm-information-guide
lang: en
section: "Guides and API references > Guides > System > Network > Connectivity Kit > NearLink"
updated: "2026-12-02 11:53:18"
---
# Obtaining NearLink Coordinated Devices Set Information

#### When to Use

A Coordinated Devices Set (CDS) is a whole in which multiple member devices collaboratively provide a specific service. For example, a pair of NearLink earbuds consists of a left earbud and a right earbud. When a paired peripheral device belongs to a CDS, the [getPairedDevices()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nearlink-manager#managergetpaireddevices) API can obtain only the first paired member device in the set, and cannot directly obtain information about other member devices. As a set user, you can use the Coordinated Devices Set Management (CDSM) capability to obtain the complete information of all member devices in the CDS by actively querying or subscribing to notifications.

Before development, complete the permission declaration and runtime request as described in [Getting Started](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/nearlink-preparations-guide), ensure that NearLink is enabled on the device (see [Getting Started > Querying the NearLink Switch State](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/nearlink-preparations-guide#querying-the-nearlink-switch-state)), ensure that the paired device belongs to a CDS, and obtain the address of the member device in the set through [getPairedDevices()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nearlink-manager#managergetpaireddevices).

#### Available APIs

The following describes how to obtain CDS information, actively query information, and subscribe to information changes. For the complete API description and sample code, see [@ohos.nearlink.cdsm (CDSM Capability)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nearlink-cdsm).

| Name | Description |
| --- | --- |
| createCdsmClient(address: string): CdsmClient | Creates a CDS client instance. |
| getCdsmInfo(): CdsmInfo | Actively queries the information of all member devices in the CDS. |
| onCdsmInfoChange(callback: Callback<CdsmInfo>): void | Subscribes to the CDS information change event of a remote device. This API uses an asynchronous callback. |
| offCdsmInfoChange(callback?: Callback<CdsmInfo>): void | Unsubscribes from the CDS information change event of a remote device. This API uses an asynchronous callback. |

#### How to Develop

1. Import the required modules.
  ```
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { cdsm } from '@kit.ConnectivityKit';
  ```
2. Define the CDSM client variable and the device address variable for use in subsequent steps. Here, deviceAddress is the device address obtained through [getPairedDevices()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nearlink-manager#managergetpaireddevices), and the device is a member device of the CDS.
  ```
  let cdsmClient: cdsm.CdsmClient;
  let deviceAddress: string;
  ```
3. Create a CDS client instance.
  ```
  try {
    cdsmClient = cdsm.createCdsmClient(deviceAddress);
    // ...
  } catch (err) {
    hilog.error(0x0000, 'testTag',
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
    // ...
  }
  ```
4. Actively query the information of all member devices in the CDS.
  ```
  try {
    let cdsmInfo: cdsm.CdsmInfo = cdsmClient.getCdsmInfo();
    // ...
  } catch (err) {
    hilog.error(0x0000, 'testTag',
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
    // ...
  }
  ```
5. Subscribe to information changes of the member devices in the CDS by registering a callback.
  ```
  try {
    cdsmClient.onCdsmInfoChange((data: cdsm.CdsmInfo) => {
      hilog.info(0x0000, 'testTag', `CDSM info changed: ${JSON.stringify(data)}`);
      // ...
    });
  } catch (err) {
    hilog.error(0x0000, 'testTag',
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
    // ...
  }
  ```
6. Unsubscribe from information changes of the member devices in the CDS.
  ```
  try {
    cdsmClient.offCdsmInfoChange();
  } catch (err) {
    hilog.error(0x0000, 'testTag',
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
