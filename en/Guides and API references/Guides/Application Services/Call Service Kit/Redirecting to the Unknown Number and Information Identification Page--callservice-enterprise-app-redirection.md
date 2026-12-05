---
title: "Redirecting to the Unknown Number and Information Identification Page"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/callservice-enterprise-app-redirection
fileName: callservice-enterprise-app-redirection
lang: en
section: "Guides and API references > Guides > Application Services > Call Service Kit"
updated: "2026-12-02 11:48:22"
---
# Redirecting to the Unknown Number and Information Identification Page

In 6.1.0(23) and later versions, you can directly redirect users from your app to the section for unknown number and information identification under Phone > More > Settings.

By utilizing [deep linking](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/deep-linking-startup), an app can seamlessly open the unknown number and information identification page.

The following uses **openLink** as an example to describe how to implement app redirection. Pass the URL of the target app to the **link** field of the **openLink** API, set **appLinkingOnly** in **options** to **false**, and set the redirection URL to **callsetting://number_identity**.

For details about other redirection ways, see [Implementing Application Redirection (Required for the Caller Application)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/deep-linking-startup#implementing-application-redirection-required-for-the-caller-application).

Sample code:

```
import { common, OpenLinkOptions } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

@Entry
@Component
struct Index {
  build() {
    Button('start link', { type: ButtonType.Capsule, stateEffect: true })
      .width('87%')
      .height('5%')
      .margin({ bottom: '12vp' })
      .onClick(() => {
        let context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
        let link: string = 'callsetting://number_identity';
        let openLinkOptions: OpenLinkOptions = {
          appLinkingOnly: false
        };
       try {
          context.openLink(link, openLinkOptions)
            .then(() => {
                hilog.info(0, 'TAG','Successed in opening link.');
            }).catch((err: BusinessError) => {
              hilog.error(0, 'TAG',`Failed to open link. Code is ${err.code}, message is ${err.message}`);
            });
        } catch (paramError) {
           hilog.error(0, 'TAG',`Failed to start link. Code is ${paramError.code}, message is ${paramError.message}`);
        }
      })
  }
}
```
