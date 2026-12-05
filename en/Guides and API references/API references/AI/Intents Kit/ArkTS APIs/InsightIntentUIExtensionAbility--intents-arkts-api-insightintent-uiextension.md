---
title: "InsightIntentUIExtensionAbility"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/intents-arkts-api-insightintent-uiextension
fileName: intents-arkts-api-insightintent-uiextension
lang: en
section: "Guides and API references > API references > AI > Intents Kit > ArkTS APIs"
updated: "2026-12-02 11:53:36"
---
# InsightIntentUIExtensionAbility

**InsightIntentUIExtensionAbility** is used to display information during intent calls in AI Voice. It provides UI extension capabilities for intent calls. Your app can declare one or more **InsightIntentUI** objects to present intents on a windowed UI. **InsightIntentUIExtensionAbility** extends [UIExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensionability).

**Start version**: 5.0.0(12)

#### Module Import

```
import { InsightIntentUIExtensionAbility } from '@kit.IntentsKit';
```

#### InsightIntentUIExtensionAbility

**Model restriction**: This class can be used only in the stage model.

**System capability**: SystemCapability.AI.InsightIntent

**Start version**: 5.0.0(12)

#### Example

```
import { InsightIntentUIExtensionAbility } from '@kit.IntentsKit';
import { UIExtensionContentSession, Want } from '@kit.AbilityKit';

// In this example, TestUiExtAbility extends InsightIntentUIExtensionAbility.
export default class TestUiExtAbility extends InsightIntentUIExtensionAbility {
  onCreate() {
    console.info(TAG, `onCreate`);
  }
  onForeground() {
    console.info(TAG, `onForeground`);
  }
  onBackground() {
    console.info(TAG, `onBackground`);
  }
  onDestroy() {
    console.info(TAG, `onDestroy`);
  }
  onSessionCreate(want: Want, session: UIExtensionContentSession) {
      console.info(TAG, `onSessionCreate, want: ${JSON.stringify(want)}`);
      session.loadContent('pages/Index');
  }
  onSessionDestroy(session: UIExtensionContentSession) {
    console.info(TAG, `onSessionDestroy`);
  }
}
```
