---
title: "Debugging Intents"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/insight-intent-debug
fileName: insight-intent-debug
lang: en
section: "Guides and API references > Guides > Application Framework > Ability Kit > Ark Intelligent Development Framework Development Guide > InsightIntent Framework Development"
updated: "2026-12-02 11:50:37"
---
# Debugging Intents

#### Overview

The InsightIntent framework provides an intent debugging tool for debugging intents after they access the framework. This tool can be used to query and execute intents.

#### Constraints

Intent debugging is supported only on mobile phones, and the corresponding API version must be 20 or later.

#### Function Access

1. Enable the intent debugging capability.
  1. Tap Settings on your device.
  2. Choose System from the menu.
  3. Choose Developer options.
  4. Choose InsightIntent debugging and turn on the function switch.
2. View intents. On the **InsightIntent debugging** page, tap **View all InsightIntents on device**.
  You can view all registered intents on the current page.
3. Debug intents.
  1. Set intent parameters.
  2. Tap **Execute InsightIntent**.
    If the intent implemented is correct, the execution is successful. The execution results of different types of intents are as follows:
  | Decorator | Execution Mode | Intent Call Result |
  | --- | --- | --- |
  | [@InsightIntentLink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-insightintentdecorator#insightintentlink) | UI_ABILITY_FOREGROUND | The page is redirected. A semi-modal window appears in the lower part to display the intent call return result. |
  | [@InsightIntentPage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-insightintentdecorator#insightintentpage) | UI_ABILITY_FOREGROUND | The page is redirected. A semi-modal window appears in the lower part to display the intent call return result. |
  | [@InsightIntentEntry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-insightintentdecorator#insightintententry) | UI_ABILITY_FOREGROUND | The page is redirected. A semi-modal window appears in the lower part to display the intent call return result. |
  | [@InsightIntentEntry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-insightintentdecorator#insightintententry) | UI_ABILITY_BACKGROUND | A semi-modal window appears in the lower part to display the intent call return result. |
  | [@InsightIntentEntry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-insightintentdecorator#insightintententry) | UI_EXTENSION_ABILITY | A semi-modal window appears in the lower part to display the embedded [UIExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensionability#uiextensionability) page. |
  | [@InsightIntentFunctionMethod](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-insightintentdecorator#insightintentfunctionmethod) | UI_ABILITY_BACKGROUND | A semi-modal window appears in the lower part to display the intent call return result. |
  | [@InsightIntentForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-insightintentdecorator#insightintentform) | - | An embedded widget page. You can tap the widget to go to the application. |
