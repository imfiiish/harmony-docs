---
title: "发送星闪广播"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/nearlink-send-advertising
fileName: nearlink-send-advertising
lang: cn
section: "指南与API参考 > 指南 > 系统 > 网络 > NearLink Kit（星闪服务）"
updated: "2026-11-30 07:14:12"
---
# 发送星闪广播

#### 场景介绍

发送星闪广播，广播数据可以被支持星闪能力的中心设备扫描到。

#### 接口说明

| 接口名 | 描述 |
| --- | --- |
| [startAdvertising](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/nearlink-advertising#startadvertising)(advertisingParams: AdvertisingParams): Promise<number> | 启动星闪广播。使用Promise异步回调。 |
| [stopAdvertising](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/nearlink-advertising#stopadvertising)(advertisingId: number): Promise<void> | 停止星闪广播。使用Promise异步回调。 |
| [on](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/nearlink-advertising#on-advertisingstatechange)(type: 'advertisingStateChange', callback: Callback<AdvertisingStateChangeInfo>): void | 订阅星闪广播状态变化事件。使用callback异步回调。 |
| [off](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/nearlink-advertising#off-advertisingstatechange)(type: 'advertisingStateChange', callback?: Callback<AdvertisingStateChangeInfo>): void | 取消订阅星闪广播状态变化事件。使用callback异步回调。 |

#### 开发步骤

1. 导入相关模块。
  ```
  import { advertising } from '@kit.NearLinkKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. 订阅星闪广播状态变化事件。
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
3. 构造用户需要的广播参数及数据。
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
4. 开启星闪广播，返回advertisingId表示当前广播索引。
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
5. 停止星闪广播，其中advId是步骤4开启广播后返回的advertisingId。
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
6. 取消订阅星闪广播状态变化事件。
  ```
  try {
    advertising.off('advertisingStateChange');
  } catch (err) {
    hilog.error(this.domainId, this.logTag,
      `errCode: ${(err as BusinessError).code}, errMessage: ${(err as BusinessError).message}`);
  }
  ```

#### 示例代码

星闪广播场景可参考[星闪示例代码](https://gitcode.com/harmonyos_samples/nearlink-kit_-sample-code)，entry/src/main/ets/pages/MainPage.ets中的实现方法。
