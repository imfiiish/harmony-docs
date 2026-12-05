---
title: "Integration via a Link-based Decorator"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/intents-skill-all-rec-decorator-link
fileName: intents-skill-all-rec-decorator-link
lang: en
section: "Guides and API references > Guides > AI > Intents Kit > Skill Call Solution > Integration Solution > Integration in Task Execution Scenarios via a Decorator"
updated: "2026-12-02 11:46:45"
---
# Integration via a Link-based Decorator

You can use the **@InsightIntentLink** decorator to declare intents based on links, quickly integrating the existing link redirection feature into Intents Kit. The following uses the intent of buying movie tickets as an example:

1. Where to add the decorator: You are advised to add the decorator to the class that processes the link. Below is the sample code:
  ```
  import { InsightIntentLink, LinkParamCategory } from "@ohos.app.ability.InsightIntentDecorator";
  import { url } from "@kit.ArkTS";
  
  @InsightIntentLink({
    intentName: 'PurchaseMovieTickets',
    domain: 'PurchaseTickets',
    intentVersion: '1.0.1',
    displayName: 'Buy movie ticket',
    llmDescription: 'This tool is for online movie ticket purchasing, allowing users to select a specific cinema, movie, and showtime. Use this tool only when a user has explicitly stated their intent to buy tickets and has provided all the necessary information (cinema, film, and time). Do not call this tool if the information is incomplete or if the user is only inquiring about movie information, showtime, or ticket price.',
    uri: 'decorator://ability.entry/main',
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
    },
    paramMappings:[
      {
        paramName: 'cinema',
        paramMappingName: 'location',
        paramCategory: LinkParamCategory.LINK
      },
      {
        paramName: 'film',
        paramMappingName: 'title',
        paramCategory: LinkParamCategory.LINK
      },
      {
        paramName: 'time',
        paramMappingName: 'time',
        paramCategory: LinkParamCategory.LINK
      }
    ]
  })
  export class PurchaseMovieTicketsLinkIntent {
     private purchaseMovieTickets(uri: string): void {
       // Obtain the passed link information from want.
       // Here, assume that the passed URL is decorator://ability.entry/main?location=XXX cinema&title=XXX&time=2025.06.01.
       let urlObject = url.URL.parseURL(uri);
       let location = urlObject.params.get('location');
       if (location === "XXX cinema") {
         // ...
       }
     }
   }
  ```
2. Decorator parameter description: The following table describes the parameters of the **@InsightIntentLink** decorator.
  | **Parameter** | **Type** | **Mandatory** | **Description** |
  | --- | --- | --- | --- |
  | intentName | string | Yes | Intent name. The value contains a maximum of 64 characters. |
  | domain | string | Yes | Vertical domain to which an intent belongs. |
  | intentVersion | string | Yes | Version number of an intent, which is used for compatibility management. |
  | displayName | string | Yes | Display name of an intent, which appears on the UI. The value contains a maximum of 64 characters. |
  | llmDescription | string | No | Intent description, which describes the capabilities that can be implemented by an intent. The description helps the foundation model understand and call the intent. This parameter is mandatory when a custom intent is used. |
  | uri | string | Yes | Link URI. |
  | parameters | Record<string, object > | No | Intent parameter definition, which describes the parameter type and meaning. |
  | paramMappings | LinkIntentParamMapping[] | No | Parameter mapping of a link, which defines the mapping between an intent's input parameters and parameters appended to the URI of a link. If parameter mapping is required or **wantParams** needs to be added, this parameter is mandatory. |
  | result | Record<string, object > | No | Returned result of intent execution. |
  The following table describes the parameters in the **LinkIntentParamMapping** structure.
  | **Parameter** | **Type** | **Mandatory** | **Description** |
  | --- | --- | --- | --- |
  | paramName | string | Yes | Name of an intent parameter after mapping. |
  | paramMappingName | string | No | Name of a link parameter before mapping. When an intent is triggered, its parameters can be mapped to link parameters to ensure compatibility with existing link-based calls. |
  | paramCategory | LinkParamCategory | No | Link parameter type. For a parameter with the **link** type, it is included in the link URL by default. If **wantParams** is required, set the type to **want**. |
  To make the foundation model understand and call an intent, the parameter definitions must comply with the rules specified in [Definition Rules for Custom Intents](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/intents-skill-all-rec-specification).
3. How to add a decorator: You can manually add a decorator or use the IDE to generate a decorator with just one click. The latter is recommended. To use this method, you need to install the relevant plugin. The detailed procedure is as follows:
  1. Click the CodeGenie icon in the sidebar on the right of DevEco Studio or press **Alt+U** (on Windows)/**Option+U** (on macOS) to open the CodeGenie plugin. If DevEco Studio that you are using is not the latest version, you need to download the CodeGenie plugin from the download center of HUAWEI Developers.
  2. Select the code block you want to integrate into Intents Kit.
  3. Right-click the selected code block and choose **CodeGenie** > **Insight Intent** > **Link Insight Intent**.
  4. In the input box of the CodeGenie pane, describe the intent definition, function, parameters, and other necessary information.
  5. Press **Enter** or click the send button to generate the decorator.
  6. In the code file pane on the left, place the cursor in the position where you want to insert the decorator, and in the CodeGenie pane on the right, click the **Insert** button. Then the decorator is inserted in the specified position.
4. Decorator usage constraints and instructions:
  - The link-based decorator includes all configurations related to integrating an intent via a link. Because of this, there is no requirement for the class, variables, or members where the decorator is used. However, the decorator must be added to the referenced .ets file for compilation.
  - You can set wantParameter as needed. When a link redirection is executed, wantParameter will be included in parameter of want.
  - The decorator-based integration only supports parameter name mapping, without any value processing such as conversion or merging.
