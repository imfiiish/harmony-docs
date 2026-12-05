---
title: "Definition Rules for Custom Intents"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/intents-skill-all-rec-specification
fileName: intents-skill-all-rec-specification
lang: en
section: "Guides and API references > Guides > AI > Intents Kit > Skill Call Solution > Integration Solution > Integration in Task Execution Scenarios via a Decorator"
updated: "2026-12-02 11:46:47"
---
# Definition Rules for Custom Intents

Intents Kit allows you to define custom intents. To integrate these intents, you can add natural language decorators to your code. You are advised to follow the guidelines below for the information within a decorator, as this will help the foundation model better understand, identify, and call an intent.

1. **Intent name**
  The intent name should follow a verb+noun structure and are typically written in UpperCamelCase, with each word starting with a capital letter. The intent name must accurately convey the core feature of an intent. It cannot be too long (maximum length: 64 characters) or ambiguous.
  - Format: Use a verb+noun structure and apply UpperCamelCase formatting, such as CancelAlarm, CheckWeather, or CreateReminder.
  - Logic: An intent name should clearly describe the intended action, allowing users to infer the functionality at a glance. Avoid ambiguous terms that may lead to confusion. For example, SwitchRoute could imply either switching a navigation route or a network route. To improve clarity, use a more specific name like SwitchNavigationRoute.
2. **Intent description**
  - Accuracy and comprehensiveness: Ensure that the intent description fully captures the scope of functionality, avoiding omissions of key capabilities. For example, the description of the SendEmail intent should clearly state its ability to send emails, including support for both text content and attachments.
  - Boundary clarity (functional decoupling): Each intent must have a clearly defined functional scope to avoid overlap with other intents or ambiguity. For example, you should clearly specify in the intent description that ShareFile does not support sharing via email.
  - Independence: Each intent should perform a single, well-defined task. If a feature can be decomposed, it should be split into multiple intents, each responsible for its own specific role. This helps maintain a clean structure and functional separation, making it easier for the foundation model to interpret and utilize intents accurately.
  Note: The intent description may include usage examples to illustrate how users can interact with the intent. Providing examples helps the foundation model better understand, identify, and call an intent.
3. **Parameter name**
  Parameter names should be concise and semantically clear, using lowerCamelCase. At the same time, ensure that the parameter name intuitively reflects its function.
  - Semantic clarity: A parameter's function should be immediately apparent simply by looking at its name.
4. **Parameter definition**
  The definition of a parameter includes its functionality, type (**type**), and whether it is mandatory (**required**).
  - Function description: The meaning of each parameter and its impact on the intent's function must be described in detail. Each parameter should be responsible for only one purpose, avoiding a single parameter with multiple purposes. For example, the modifyAttribute parameter cannot mean both modifying the attribute name and modifying the attribute value simultaneously.
  - type: parameter type, for example, string, int, or array.
  - required: whether a parameter is mandatory for identifying and calling an intent.

Let's use a movie ticket purchase as an example. Use a link-based decorator to declare an intent that launches the movie ticket purchase page via a deep link. This will include three custom parameters: cinema, movie name, and showtime.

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
