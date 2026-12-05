---
title: "三方应用如何获取蓝牙mac地址"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-connectivity-1
fileName: faqs-connectivity-1
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 网络 > 短距通信（Connectivity）"
updated: "2026-10-27 03:22:18"
---
# 三方应用如何获取蓝牙mac地址

调用connection.startBluetoothDiscovery()接口，使用蓝牙扫描功能，在扫描结果中即可获取蓝牙MAC地址。需要权限：ohos.permission.ACCESS_BLUETOOTH。参考代码如下：

```
import { connection } from '@kit.ConnectivityKit';
import { BusinessError } from '@kit.BasicServicesKit';

function onReceiveEvent(data: Array<string>) { // data is a collection of Bluetooth device addresses
  console.info('bluetooth device find = '+ JSON.stringify(data));
}

try {
  connection.on('bluetoothDeviceFind', onReceiveEvent);
  connection.startBluetoothDiscovery();
} catch (err) {
  console.error('errCode: ' + (err as BusinessError).code + ', errMessage: ' + (err as BusinessError).message);
}
```

**参考链接**

[发现蓝牙设备](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-bluetooth-connection#connectiononbluetoothdevicefind)
