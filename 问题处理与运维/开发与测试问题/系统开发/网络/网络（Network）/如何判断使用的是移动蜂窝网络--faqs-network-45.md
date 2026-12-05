---
title: "如何判断使用的是移动蜂窝网络"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-network-45
fileName: faqs-network-45
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 网络 > 网络（Network）"
updated: "2026-10-27 03:22:25"
---
# 如何判断使用的是移动蜂窝网络

使用@kit.NetworkKit中的connection.getNetCapabilities接口获取网络能力信息。如果返回结果中bearerTypes的值为 0，表示移动蜂窝网络，否则表示其他网络。需要权限：ohos.permission.GET_NETWORK_INFO。

参考代码如下：

```
import { connection } from '@kit.NetworkKit';

// Check if the network is connected
connection.hasDefaultNet((error, data) => {
  console.log('data: ' + data);
})
// Obtain network capability information
connection.getDefaultNet().then((netHandle) => {
  connection.getNetCapabilities(netHandle, (error, data) => {
    console.log(JSON.stringify(error));
    console.log(JSON.stringify(data));
  })
})
```

**参考链接**

[connection.getNetCapabilities](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-net-connection#connectiongetnetcapabilities)

[NetBearType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-net-connection#netbeartype)
