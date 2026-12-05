---
title: "How do I find out if a cellular network is used?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-network-45
fileName: faqs-network-45
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Network Management > Network"
updated: "2026-05-15 01:46:58"
---
# How do I find out if a cellular network is used?

You can use the **connection.getNetCapabilities** API provided by the **@kit.NetworkKit** module to obtain the network capability information. If the value of **bearerTypes** is **0**, the network is a cellular network. Before using the API, you must declare the **ohos.permission.GET_NETWORK_INFO** permission.

The code snippet is as follows:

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

**Reference**

[connection.getNetCapabilities](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-connection#connectiongetnetcapabilities)

[NetBearType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-connection#netbeartype)
