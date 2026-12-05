---
title: "Sending NearLink Advertising Packets"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/nearlink-send-advertising
fileName: nearlink-send-advertising
lang: en
section: "Guides and API references > Guides > System > Network > NearLink Kit"
updated: "2026-12-02 11:52:48"
---
# Sending NearLink Advertising Packets

#### Use Cases

A device can send NearLink advertising packets to get scanned by a central device with NearLink capabilities.

#### API Description

| API | Description |
| --- | --- |
| [startAdvertising](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-advertising#startadvertising)(advertisingParams: AdvertisingParams): Promise<number> | Starts NearLink advertising. This API uses a promise to return the result. |
| [stopAdvertising](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-advertising#stopadvertising)(advertisingId: number): Promise<void> | Stops NearLink advertising. This API uses a promise to return the result. |
| [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-advertising#on-advertisingstatechange)(type: 'advertisingStateChange', callback: Callback<AdvertisingStateChangeInfo>): void | Subscribes to the NearLink advertising status change event. This API uses a callback to return the result asynchronously. |
| [off](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-advertising#off-advertisingstatechange)(type: 'advertisingStateChange', callback?: Callback<AdvertisingStateChangeInfo>): void | Unsubscribes from the NearLink advertising status change event. This API uses a callback to return the result asynchronously. |

#### Development Procedure

1. Import required modules.
  ```
  import { advertising } from '@kit.NearLinkKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Subscribes to the NearLink advertising status change event.
  ```
  let onAdvertisingStateChangeCallback:(data: advertising.AdvertisingStateChangeInfo)
    => void = (data: advertising.AdvertisingStateChangeInfo) => {
    hilog.info(this.domainId, this.logTag, `advertisingId: ${data.advertisingId}`);
    hilog.info(this.domainId, this.logTag, `advertisingState: ${data.state}`);
    // ...
  };
  try {
    advertising.on('advertisingStateChange', onAdvertisingStateChangeCallback);
  } catch (err) {
    hilog.error(this.domainId, this.logTag,
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
3. Construct desired advertising parameters and data.
  ```
  let manufactureValueBuffer = new Uint8Array(4);
  manufactureValueBuffer[0] = 1;
  manufactureValueBuffer[1] = 2;
  manufactureValueBuffer[2] = 3;
  manufactureValueBuffer[3] = 4;
  let serviceValueBuffer = new Uint8Array(4);
  serviceValueBuffer[0] = 4;
  serviceValueBuffer[1] = 6;
  serviceValueBuffer[2] = 7;
  serviceValueBuffer[3] = 8;
  hilog.info(this.domainId, this.logTag, `manufactureValueBuffer = ${JSON.stringify(manufactureValueBuffer)}`);
  hilog.info(this.domainId, this.logTag, `serviceValueBuffer = ${JSON.stringify(serviceValueBuffer)}`);
  let setting: advertising.AdvertisingSettings = {
    interval: 160,
    power: advertising.TxPowerMode.ADV_TX_POWER_MEDIUM
  };
  let manufactureDataUnit: advertising.ManufacturerData = {
    manufacturerId: 4567,
    manufacturerData: manufactureValueBuffer.buffer
  };
  let serviceDataUnit: advertising.ServiceData = {
    serviceUuid: 'FFFFFFFF-1234-5678-ABCD-000000001234',
    serviceData: serviceValueBuffer.buffer
  };
  let advData: advertising.AdvertisingData = {
    serviceUuids: ['FFFFFFFF-1234-5678-ABCD-000000001234'],
    manufacturerData: [manufactureDataUnit],
    serviceData: [serviceDataUnit],
    includeDeviceName : true
  };
  let advertisingParams: advertising.AdvertisingParams = {
    advertisingSettings: setting,
    advertisingData: advData
  };
  ```
4. Start NearLink advertising. The returned **advertisingId** indicates the current advertising index.
  ```
  let advId: number = -1;
  try {
    advertising.startAdvertising(advertisingParams).then((advertisingId:number) => {
      advId = advertisingId;
      hilog.info(this.domainId, this.logTag, `advertising id: ${JSON.stringify(advId)}`);
    }).catch ((err: BusinessError) => {
      hilog.error(this.domainId, this.logTag, `errCode: ${err.code}, errMessage: ${err.message}`);
    });
  } catch (err) {
    hilog.error(this.domainId, this.logTag,
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
5. Stop NearLink advertising. The value of **advId** is that of **advertisingId** returned after advertising is started in step 4.
  ```
  try {
    advertising.stopAdvertising(advId).then(() => {
      hilog.info(this.domainId, this.logTag, `Stop advertising success`);
    }).catch((err: BusinessError) => {
      hilog.error(this.domainId, this.logTag, `errCode: ${err.code}, errMessage: ${err.message}`);
    });
  } catch (err) {
    hilog.error(this.domainId, this.logTag,
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```
6. Unsubscribes from the NearLink advertising status change event.
  ```
  try {
    advertising.off('advertisingStateChange');
  } catch (err) {
    hilog.error(this.domainId, this.logTag,
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```

#### Sample Code

For details about the NearLink advertising scenario, see the implementation method in **entry/src/main/ets/pages/MainPage.ets** in [NearLink sample code](https://gitcode.com/harmonyos_samples/nearlink-kit_-sample-code).
