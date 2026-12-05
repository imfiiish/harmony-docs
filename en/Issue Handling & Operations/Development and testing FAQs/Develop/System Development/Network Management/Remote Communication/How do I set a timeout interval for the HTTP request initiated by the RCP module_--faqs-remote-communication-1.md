---
title: "How do I set a timeout interval for the HTTP request initiated by the RCP module?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-remote-communication-1
fileName: faqs-remote-communication-1
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Network Management > Remote Communication"
updated: "2026-05-15 01:46:47"
---
# How do I set a timeout interval for the HTTP request initiated by the RCP module?

If you want to specify a timeout interval for the HTTP request initiated by the RCP module, set the related parameters in **SessionConfiguration** before creating a session.

The sample code is as follows:

```
import { rcp } from '@kit.RemoteCommunicationKit';

const sessionConfig: rcp.SessionConfiguration = {
  // Used to specify the configuration of HTTP requests associated with the session
  requestConfiguration: {
    transfer: {
      // Timeout parameter setting
      timeout: {
        // The connection has timed out. The default value is 60,000
        connectMs: 5000,
        // Transmission timeout, with the default value being 60,000
        transferMs: 10000,
      },
    }
  }
};
const session = rcp.createSession(sessionConfig);

@Entry
@Component
export struct SetTimeout {
  build() {
    Row() {
      Column() {
        Button($r('app.string.timeout_parameter_setting'))
          .onClick(() => {
            if (session) {
              console.log('Created session successful!')
              console.log('Connection timeout parameter settings:',
                sessionConfig.requestConfiguration?.transfer?.timeout?.connectMs);
              console.log('Transmission timeout parameters settings:',
                sessionConfig.requestConfiguration?.transfer?.timeout?.transferMs);
            } else {
              console.log('Created session failure!');
            }
          })
      }
      .width('100%')
    }
    .height('100%')
  }
}
```
