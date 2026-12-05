---
title: "Does the Socket API library support domain name binding?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-network-23
fileName: faqs-network-23
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Network Management > Network"
updated: "2026-05-15 01:46:53"
---
# Does the Socket API library support domain name binding?

Socket supports only IP address access, but not domain name access. A domain name can be resolved to the corresponding IP address through DNS.

The code snippet is as follows:

```
import { connection } from '@kit.NetworkKit';
import { BusinessError } from "@kit.BasicServicesKit"

connection.getAddressesByName("xxxx", (error: BusinessError, data: connection.NetAddress[]) => {
  console.log(JSON.stringify(error));
  console.log(JSON.stringify(data));
})
```

**Reference**

[connection.getAddressesByName](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-net-connection#connectiongetaddressesbyname)
