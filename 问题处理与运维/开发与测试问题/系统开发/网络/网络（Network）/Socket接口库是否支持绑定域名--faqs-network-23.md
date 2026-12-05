---
title: "Socket接口库是否支持绑定域名"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-network-23
fileName: faqs-network-23
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 系统开发 > 网络 > 网络（Network）"
updated: "2026-10-27 03:22:21"
---
# Socket接口库是否支持绑定域名

Socket不支持域名访问，只能使用IP地址。域名需要通过DNS解析为对应的IP地址。

参考代码如下：

```
import { connection } from '@kit.NetworkKit'
import { BusinessError } from "@kit.BasicServicesKit"

connection.getAddressesByName("xxxx", (error: BusinessError, data: connection.NetAddress[]) => {
  console.log(JSON.stringify(error));
  console.log(JSON.stringify(data));
})
```

**参考链接**

[connection.getAddressesByName](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-net-connection#connectiongetaddressesbyname)
