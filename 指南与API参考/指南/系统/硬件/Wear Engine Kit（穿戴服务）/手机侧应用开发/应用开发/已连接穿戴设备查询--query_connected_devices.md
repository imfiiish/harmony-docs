---
title: "已连接穿戴设备查询"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/query_connected_devices
fileName: query_connected_devices
lang: cn
section: "指南与API参考 > 指南 > 系统 > 硬件 > Wear Engine Kit（穿戴服务） > 手机侧应用开发 > 应用开发"
updated: "2026-11-30 07:15:02"
---
# 已连接穿戴设备查询

该接口的调用前，需要在开发者联盟申请设备基础信息权限（具体请参考[申请接入Wear Engine服务](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wearengine_apply)）。

Wear Engine提供查询用户已连接的穿戴设备列表（即支持Wear Engine能力且与手机侧运动健康App处于连接状态的穿戴设备）的接口。

建议开发者在使用Wear Engine其他API接口前先实现该接口功能。

1. 应用调用[wearEngine](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wearengine_api)中的[getDeviceClient](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wearengine_api#wearenginegetdeviceclient)方法，获取[DeviceClient](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wearengine_api#deviceclient)对象。
2. 调用[getConnectedDevices](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wearengine_api#getconnecteddevices)方法，查询用户已连接的穿戴设备列表。
  ```
  let deviceList: wearEngine.Device[] = [];
  deviceClient.getConnectedDevices().then(devices => {
    // 存储已连接的设备列表
    deviceList = devices;
    // ...
    console.info(`Succeeded in getting deviceList, devices number is ${deviceList.length}`);
  }).catch((error: BusinessError) => {
    // 处理调用失败时捕获到的异常
    // ...
    console.error(`Failed to get deviceList. Code is ${error.code}, message is ${error.message}`);
  });
  ```
