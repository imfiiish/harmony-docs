---
title: "Closing the Sharing Panel from the Sharing Details Page"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/share-sec-panel-back
fileName: share-sec-panel-back
lang: en
section: "Guides and API references > Guides > Application Services > Share Kit > System Share > Shared Content Processing by a Target App"
updated: "2026-12-02 11:49:36"
---
# Closing the Sharing Panel from the Sharing Details Page

When returning to the sharing panel from the sharing details page, you can set **resultCode** to a specific [ShareAbilityResultCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-system-share#shareabilityresultcode) value to instruct the sharing panel to perform a proper operation. The options are as follows:

- **ERROR**: Returns to the sharing panel and displays an error message.
- **BACK**: Returns to the sharing panel properly.
- **CLOSE**: Closes the sharing panel.

#### Development Procedure

1. Import required modules.
  ```
  import { ShareExtensionAbility, UIExtensionContentSession, Want } from '@kit.AbilityKit';
  import { systemShare } from '@kit.ShareKit';
  ```
2. Configure the target app to call the **terminateSelfWithResult** API to set **resultCode** to **systemShare.ShareAbilityResultCode.CLOSE** to close the sharing panel.
  ```
  export default class TestShareAbility extends ShareExtensionAbility {
    onSessionCreate(want: Want, session: UIExtensionContentSession) {
      session.terminateSelfWithResult({
        resultCode: systemShare.ShareAbilityResultCode.CLOSE
      });
    }
  }
  ```
