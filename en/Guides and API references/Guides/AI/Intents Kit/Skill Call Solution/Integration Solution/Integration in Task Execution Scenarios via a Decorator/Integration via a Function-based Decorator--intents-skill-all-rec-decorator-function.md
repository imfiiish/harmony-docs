---
title: "Integration via a Function-based Decorator"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/intents-skill-all-rec-decorator-function
fileName: intents-skill-all-rec-decorator-function
lang: en
section: "Guides and API references > Guides > AI > Intents Kit > Skill Call Solution > Integration Solution > Integration in Task Execution Scenarios via a Decorator"
updated: "2026-12-02 11:46:47"
---
# Integration via a Function-based Decorator

You can use the **@InsightIntentFunction** and **@InsightIntentFunctionMethod** decorators to declare intents based on functions, quickly integrating existing functions into Intents Kit. The following uses the intent of buying movie tickets as an example:

1. Where to add a decorator: Add the **@InsightIntentFunctionMethod** decorator to an already implemented function (which must be static) and add the **@InsightIntentFunction** decorator to the class to which the function belongs to declare the intent.
  ```
  import { InsightIntentFunction, InsightIntentFunctionMethod } from "@ohos.app.ability.InsightIntentDecorator";
  
  class ResultDef {
    code: number = 0;
    msg: string = '';
  }
  
  @InsightIntentFunction()
  export class PurchaseMovie {
  
    @InsightIntentFunctionMethod ({
      intentName: 'PurchaseMovieTickets',
      domain: 'PurchaseTickets',
      intentVersion: '1.0.1',
      displayName: 'Buy movie ticket',
      llmDescription: 'This tool is for online movie ticket purchasing, allowing users to select a specific cinema, movie, and showtime. Use this tool only when a user has explicitly stated their intent to buy tickets and has provided all the necessary information (cinema, film, and time). Do not call this tool if the information is incomplete or if the user is only inquiring about movie information, showtime, or ticket price.',
      parameters: {
        "type": "object",
        "properties": {
          "cinema": {
            "type": "string",
            "description": "Cinema name. Only cinemas cooperating with your app are supported."
          },
          "film": {
            "type": "string",
            "description": "Movie name. The movie must be a currently showing or upcoming movie that is on the cinema's showtime list.
          },
          "time": {
            "type": "string",
            "description": "Showtime. The showtime must be in the future and fall within the cinema's valid schedule for that day. The time format should be 'YYYY-MM-DD HH:MM' (for example, '2025-07-01 19:30')."
          }
        },
        "required": ["cinema", "film", "time"]
      }
    })
    static executePurchaseMovieIntent(param: object): ResultDef {
      return {
        code: 0,
        msg: `function intent execute success, ${param?.['param1']} ${param?.['param2']}`
      }
    }
  }
  ```
2. Decorator parameter description: The **@InsightIntentFunction** decorator has no parameters, while the parameters of the **@InsightIntentFunctionMethod** decorator are listed in the table below.
  | Parameter | Type | Mandatory | Description |
  | --- | --- | --- | --- |
  | intentName | string | Yes | Intent name. The value contains a maximum of 64 characters. |
  | domain | string | Yes | Vertical domain to which an intent belongs. |
  | intentVersion | string | Yes | Version number of an intent, which is used for compatibility management. |
  | displayName | string | Yes | Display name of an intent, which appears on the UI. The value contains a maximum of 64 characters. |
  | llmDescription | string | No | Intent description, which describes the capabilities that can be implemented by an intent. The description helps the foundation model understand and call the intent. |
  | parameters | Record<string, object> | No | Intent parameter definition, which describes the parameter type and meaning. |
  To make the foundation model understand and call an intent, the parameter definitions must comply with the rules specified in [Definition Rules for Custom Intents](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/intents-skill-all-rec-specification).
3. How to add a decorator: You can manually add a decorator or use the IDE to generate a decorator with just one click. The latter is recommended. To use this method, you need to install the relevant plugin. The detailed procedure is as follows:
  1. Click the CodeGenie icon in the sidebar on the right of DevEco Studio or press **Alt+U** (on Windows)/**Option+U** (on macOS) to open the CodeGenie plugin. If DevEco Studio that you are using is not the latest version, you need to download the CodeGenie plugin from the download center of HUAWEI Developers.
  2. Select the code block you want to integrate into Intents Kit.
  3. Right-click the selected code block and choose **CodeGenie** > **Insight Intent** > **Function Insight Intent**.
  4. In the input box of the CodeGenie pane, describe the intent definition, function, parameters, and other necessary information.
  5. Press **Enter** or click the send button to generate the decorator.
  6. In the code file pane on the left, place the cursor in the position where you want to insert the decorator, and in the CodeGenie pane on the right, click the **Insert** button. Then the decorator is inserted in the specified position.
4. Decorator usage constraints and instructions:
  - The integration via a function-based decorator is limited to global functions that have no external dependencies and can be called directly.
  - Function parameters can be declared as intent parameters, and the supported parameter types are limited to basic types.
  - The function with the decorator should not be obfuscated; otherwise, it cannot be called.
  - Decorators can only be added to exported classes.
