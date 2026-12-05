---
title: "@ohos.app.ability.InsightIntentEntryExecutor (Base Class for @InsightIntentEntry Intent Execution)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-insightintententryexecutor
fileName: js-apis-app-ability-insightintententryexecutor
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Stage Model"
updated: "2026-12-02 11:58:51"
---
# @ohos.app.ability.InsightIntentEntryExecutor (Base Class for @InsightIntentEntry Intent Execution)

The module provides the base class for implementing the execution of intents decorated with [@InsightIntentEntry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-insightintentdecorator#insightintententry). It must be used together with the @InsightIntentEntry decorator.

You are required to implement the [onExecute()](#onexecute) callback for intent execution in the child class that inherits from this base class and use the @InsightIntentEntry decorator to decorate the child class.

The initial APIs of this module are supported since API version 20. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The APIs of this module can be used only in the stage model.

#### Modules to Import

```
import { InsightIntentEntryExecutor } from '@kit.AbilityKit';
```

#### InsightIntentEntryExecutor<T>

#### Properties

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Atomic service API**: This API can be used in atomic services since API version 20.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| executeMode | [insightIntent.ExecuteMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-insightintent#executemode) | No | No | Intent execution mode, that is, execution mode supported when the bound ability is started. |
| context | [InsightIntentContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-insightintentcontext) | No | No | Context for intent execution. |
| windowStage | [window.WindowStage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-windowstage) | No | Yes | WindowStage instance, which is the same as the WindowStage instance in the [onWindowStageCreate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#onwindowstagecreate) API and can be used to load the page for intent execution. It is valid only when **executeMode** is set to **UI_ABILITY_FOREGROUND** (the UIAbility needs to be displayed in the foreground during intent execution). |
| uiExtensionSession | [UIExtensionContentSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensioncontentsession) | No | Yes | UIExtensionContentSession instance, which is the same as the UIExtensionContentSession instance in the [onSessionCreate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensionability#onsessioncreate) API and can be used to load the page for intent execution. It takes effect only when **executeMode** is set to **UI_EXTENSION_ABILITY** (the UIExtensionAbility needs to be started during intent execution). |

#### onExecute

onExecute(): Promise<insightIntent.IntentResult<T>>

When the AI entry triggers intent execution, the system starts the ability bound to this class and triggers this callback. You can implement the required intent operations in this callback. This API uses a promise to return the result.

The following table describes the relationship between the callback and the intent execution mode.

| Intent Execution Mode | API Calling Timing and Sequence |
| --- | --- |
| [UI_ABILITY_FOREGROUND](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-insightintent#executemode) Foreground mode of the UIAbility | - If the UIAbility is cold started, the UIAbility lifecycle callbacks are triggered in the following sequence during intent execution: [onCreate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#oncreate), [onWindowStageCreate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#onwindowstagecreate), onExecute, and [onForeground](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#onforeground). - If the UIAbility is hot started in the background, the UIAbility lifecycle callbacks are triggered in the following sequence during intent execution: [onNewWant](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#onnewwant), onExecute, and [onForeground](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#onforeground). - If the UIAbility is hot started in the foreground, the UIAbility lifecycle callbacks are triggered in the following sequence during intent execution: onExecute. |
| [UI_ABILITY_BACKGROUND](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-insightintent#executemode) Background mode of the UIAbility | - If the UIAbility is cold started, the UIAbility lifecycle callbacks are triggered in the following sequence during intent execution: [onCreate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#oncreate), onExecute, and [onBackground](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability#onbackground). - If the UIAbility is hot started, the UIAbility lifecycle callbacks are triggered in the following sequence during intent execution: onExecute. |
| [UI_EXTENSION_ABILITY](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-insightintent#executemode) UIExtension mode | The UIExtensionAbility lifecycle callbacks are triggered in the following sequence during intent execution: [onCreate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensionability#oncreate), [onSessionCreate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensionability#onsessioncreate), onExecute, and [onForeground](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensionability#onforeground). |

**System capability**: SystemCapability.Ability.AbilityRuntime.AbilityCore

**Atomic service API**: This API can be used in atomic services since API version 20.

**Return value**

| Type | Description |
| --- | --- |
| Promise<insightIntent.IntentResult<T>> | Promise used to return an [insightIntent.IntentResult<T>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-insightintent#intentresultt20) object, indicating the intent execution result. |

**Example**

```
import { insightIntent, InsightIntentEntry, InsightIntentEntryExecutor } from '@kit.AbilityKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

const LOG_TAG: string = 'testTag-EntryIntent';

// Use the @InsightIntentEntry decorator to define an intent.
@InsightIntentEntry({
  intentName: 'PlayMusic',
  domain: 'MusicDomain',
  intentVersion: '1.0.1',
  displayName: 'Play Music',
  displayDescription: 'Intent to play music',
  icon: $r('app.media.app_icon'), // $r indicates a local icon, which must be defined in the resource catalog.
  llmDescription: 'Supports passing song names to play music',
  keywords: ['music playback', 'play music', 'PlayMusic'],
  abilityName: 'EntryAbility',
  executeMode: [insightIntent.ExecuteMode.UI_ABILITY_FOREGROUND],
  parameters: {
    'schema': 'http://json-schema.org/draft-07/schema#',
    'type': 'object',
    'title': 'Song Schema',
    'description': 'A schema for describing songs and their artists',
    'properties': {
      'songName': {
        'type': 'string',
        'description': 'The name of the song',
        'minLength': 1
      }
    },
    'required': ['songName']
  }
})
export default class PlayMusicDemo extends InsightIntentEntryExecutor<string> {
  songName: string = '';

  onExecute(): Promise<insightIntent.IntentResult<string>> {
    hilog.info(0x0000, LOG_TAG, 'PlayMusicDemo executeMode %{public}s', JSON.stringify(this.executeMode));
    hilog.info(0x0000, LOG_TAG, '%{public}s', JSON.stringify(this));
    let storage = new LocalStorage();
    storage.setOrCreate('songName', this.songName);
    // Start the PlayMusicPage page based on the executeMode parameter.
    if (this.executeMode == insightIntent.ExecuteMode.UI_ABILITY_FOREGROUND) {
      this.windowStage?.loadContent('pages/PlayMusicPage', storage);
    } else if (this.executeMode == insightIntent.ExecuteMode.UI_EXTENSION_ABILITY) {
      this.uiExtensionSession?.loadContent('pages/PlayMusicPage', storage);
    }
    // Define the intent execution result.
    let result: insightIntent.IntentResult<string> = {
      code: 123,
      result: 'result'
    }
    hilog.info(0x0000, LOG_TAG, 'PlayMusicDemo return %{public}s', JSON.stringify(result));
    // Return the intent execution result in Promise mode.
    return Promise.reject(result);
  }
}
```
