---
title: "已连接对端设备查询"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/watch_query_connected_devices
fileName: watch_query_connected_devices
lang: cn
section: "指南与API参考 > 指南 > 系统 > 硬件 > Wear Engine Kit（穿戴服务） > 穿戴侧应用开发"
updated: "2026-11-30 07:14:28"
---
# 已连接对端设备查询

Wear Engine提供查询用户在穿戴侧已连接的对端设备列表的接口。

建议开发者在使用Wear Engine其他API接口前先实现该接口功能，从已连接的对端设备列表中选定设备。

1. 调用[getDeviceClient](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wearengine_api#wearenginegetdeviceclient)方法，获取[DeviceClient](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wearengine_api#deviceclient)对象。
2. 调用[getConnectedDevices](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wearengine_api#getconnecteddevices)方法，查询用户已连接的对端设备列表。
3. 从已连接设备列表中选定需要通信的对端设备。
4. 查询对端设备的操作系统类型。
  ```
  // 步骤1：获取DeviceClient对象
  // this.getUIContext().getHostContext() 表示应用上下文Context对象
  let deviceClient: wearEngine.DeviceClient =
    wearEngine.getDeviceClient(this.getUIContext().getHostContext());
  
  // 步骤2：调用getConnectedDevices方法，查询用户是否有已连接的对端设备
  deviceClient.getConnectedDevices().then(devices => {
    // 处理返回的设备列表
    this.deviceList = devices;
    this.printContent += `Succeeded in getting deviceList, deviceList number is ${devices.length}` + '\n';
    console.info(`Succeeded in getting deviceList, deviceList number is ${devices.length}`);
    // 步骤3：从已连接设备列表中选定需要通信的设备
    if (devices.length > 0) {
      this.targetDevice = devices[0];
      this.printContent += 'Succeeded in getting target device.' + '\n';
      console.info('Succeeded in getting target device.');
      // 步骤4：查询对端设备的操作系统类型
      let osCategory: wearEngine.OsCategory | undefined = this.targetDevice.osCategory;
      this.printContent += `The osCategory of target device is ${osCategory}` + '\n';
      console.info(`The osCategory of target device is ${osCategory}`);
    } else {
      this.printContent += 'Failed to get target device. deviceList is empty.' + '\n';
      console.error('Failed to get target device. deviceList is empty.');
    }
  }).catch((error: BusinessError) => {
    // 处理调用失败时捕获到的异常
    this.printContent += `Failed to get deviceList. Code is ${error.code}, message is ${error.message}` + '\n';
    console.error(`Failed to get deviceList. Code is ${error.code}, message is ${error.message}`);
  })
  ```
