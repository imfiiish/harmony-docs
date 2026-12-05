---
title: "How does a third-party application obtain the Bluetooth MAC address?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-connectivity-1
fileName: faqs-connectivity-1
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Network Management > Connectivity"
updated: "2026-05-15 01:46:47"
---
# How does a third-party application obtain the Bluetooth MAC address?

Call **connection.startBluetoothDiscovery()** to start Bluetooth scanning. You can then obtain the Bluetooth MAC address in the scanning result. Before using this API, you must have the **ohos.permission.ACCESS_BLUETOOTH** permission. Refer to the code snippet below.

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

**Reference**

[Bluetooth Device Discovery](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth-connection#connectiononbluetoothdevicefind)
