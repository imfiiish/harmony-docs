---
title: "目标设备选择"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/we-device-selection
fileName: we-device-selection
lang: cn
section: "指南与API参考 > 指南 > 系统 > 硬件 > Wear Engine Kit（穿戴服务） > 手机侧应用开发 > 应用开发"
updated: "2026-11-30 07:15:11"
---
# 目标设备选择

当获取到的已连接设备列表中包含多个设备时，需要根据业务需求正确挑选目标设备。

#### 选择某种类型的设备

获取到的设备[Device](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wearengine_api#device)类中，包含有[DeviceCategory](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wearengine_api#devicecategory)字段，表明了当前设备的类型，可根据设备的类型挑选目标设备。

1. 参见[已连接穿戴设备查询](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/query_connected_devices)章节，获取已连接设备列表。
2. 从已连接设备列表中根据设备类型选定需要通信的设备。

```
let targetDevice: wearEngine.Device | undefined;
// 以挑选类型为手表的设备为例
let deviceCategory: wearEngine.DeviceCategory = wearEngine.DeviceCategory.WATCH;
// ...
for (let index = 0; index < deviceList.length; index++) {
  // 挑选类型为手表的设备
  if (deviceList[index].category === deviceCategory) {
    targetDevice = deviceList[index];
    break;
  }
  if (index === deviceList.length - 1) {
    // 若不存在目标设备则抛出错误
    throw new Error('Cannot find target device');
  }
}
// targetDevice为undefined则抛出错误
if (!targetDevice) {
  throw new Error('The value of targetDevice is undefined');
} else {
  console.info('Get targetDevice success.');
}
```

#### 选择支持某种能力集的设备

获取到的设备中包含了查询能力集的方法，可参考[穿戴设备信息查询](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/query_device_info)章节。

#### 根据设备支持的WearEngine能力集挑选目标设备

1. 参见[已连接穿戴设备查询](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/query_connected_devices)章节，获取已连接设备列表。
2. 从已连接设备列表中根据WearEngine能力集选定需要通信的设备。

```
// 声明目标设备
let targetDevice: wearEngine.Device | undefined;
// 以查询设备是否支持状态监控能力为例
let wearengineCapability: wearEngine.WearEngineCapability = wearEngine.WearEngineCapability.MONITOR;
// ...
for (let index = 0; index < deviceList.length; index++) {
  // 挑选支持的WearEngine能力集的设备
  try {
    if (await deviceList[index].isWearEngineCapabilitySupported(wearengineCapability)) {
      targetDevice = deviceList[index];
      break;
    }
  } catch (error) {
    // 检查设备能力支持失败，记录错误并继续检查下一个设备
    console.error(
      `Failed to check capability for device at index ${index}. Code is ${error.code}, message is ${error.message}`);
    continue;
  }
  if (index === deviceList.length - 1) {
    // 若不存在目标设备则抛出错误
    throw new Error('Cannot find target device');
  }
}
// targetDevice为undefined则抛出错误
if (!targetDevice) {
  throw new Error('The value of targetDevice is undefined.');
} else {
  console.info('Get targetDevice success.');
}
```

#### 根据设备支持的Device能力集挑选目标设备

1. 参见[已连接穿戴设备查询](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/query_connected_devices)章节，获取已连接设备列表。
2. 从已连接设备列表中根据Device能力集选定需要通信的设备。

```
// 声明目标设备
let targetDevice: wearEngine.Device | undefined;
// 以查询设备是否支持应用安装能力为例
let deviceCapability: wearEngine.DeviceCapability = wearEngine.DeviceCapability.APP_INSTALLATION;
// ...
for (let index = 0; index < deviceList.length; index++) {
  // 挑选支持的Device能力集的设备
  try {
    if (await deviceList[index].isDeviceCapabilitySupported(deviceCapability)) {
      targetDevice = deviceList[index];
      break;
    }
  } catch (error) {
    // 检查设备能力支持失败，记录错误并继续检查下一个设备
    console.error(
      `Failed to check capability for device at index ${index}. Code is ${error.code}, message is ${error.message}`);
    continue;
  }
  if (index === deviceList.length - 1) {
    // 若不存在目标设备则抛出错误
    throw new Error('Cannot find target device');
  }
}
// targetDevice为undefined则抛出错误
if (!targetDevice) {
  throw new Error('The value of targetDevice is undefined.');
} else {
  console.info('Get targetDevice success.');
}
```
