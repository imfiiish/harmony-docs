---
title: "App Data Transmission Quality Feedback"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/networkboost-appreportqoe
fileName: networkboost-appreportqoe
lang: en
section: "Guides and API references > Guides > System > Network > Network Boost Kit > Network Quality"
updated: "2026-12-02 11:53:13"
---
# App Data Transmission Quality Feedback

#### Use Case

When the data transmission performance of your app changes, your app can send the transmission quality and service type data to the network service module of the device via the real-time feedback API. If the performance deteriorates, the module can refine resource scheduling to implement network acceleration.

For example, if frame freezing occurs during video streaming in your app, Network Boost Kit will receive this issue and report it to the network service module. The module will then optimize resource scheduling to accelerate the network.

#### API Description

For details about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/networkboost-netquality#netqualityreportqoe).

| API | Description |
| --- | --- |
| reportQoe(appQoe: AppQoe): void | Sends transmission quality data to the device. |

#### Development Procedure

1. Import the Network Boost Kit module.
  ```
  import { netQuality } from '@kit.NetworkBoostKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Call the **reportQoe** API to notify the device of your app's data transmission quality.
  ```
  try{
    let serviceType: netQuality.ServiceType = 'shortVideo';
    let qoeType: netQuality.BadQoeCause = 'serverErr';
    let appQoE: netQuality.AppQoe = {
      serviceType,
      qoeType
    };
    netQuality.reportQoe(appQoE);
  } catch (err) {
    console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
  }
  ```
