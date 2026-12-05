---
title: "If the network is unavailable, an error is reported when getConnectionPropertiesSync is used to obtain the network status. What should I do?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-network-66
fileName: faqs-network-66
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Network Management > Network"
updated: "2026-05-15 01:47:01"
---
# If the network is unavailable, an error is reported when getConnectionPropertiesSync is used to obtain the network status. What should I do?

If the network is unavailable, the connection information of the network corresponding to the specified nethandle cannot be parsed when **getConnectionPropertiesSync** is called, and an error is reported. You can use the **try-catch** method to obtain the error information. The code snippet is as follows:

```
import { connection } from '@kit.NetworkKit'
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct GetErrInfo {
  getErrInfo() {
    try {
      let netHandle = connection.getDefaultNetSync();
      let connectionproperties = connection.getConnectionPropertiesSync(netHandle);
    } catch (err) {
      let error: BusinessError = err as BusinessError;
      console.log('error: ' + JSON.stringify(error));
    }
  }

  build() {
    Row() {
      Column() {
        Button('Obtain Network Type')
          .onClick(() => {
            this.getErrInfo();

          })
      }
      .width('100%')
    }
    .height('100%')
  }
}
```
